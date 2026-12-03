#!/usr/bin/env python3
"""
Analyze which specific questions take the longest time for each model
"""

import requests
import time
import json
from typing import List, Dict, Tuple

OLLAMA_API_URL = "http://localhost:11434/api/generate"

MODELS = [
    "qwen3:0.6b",
    "deepseek-r1:1.5b",
    "qwen2.5-coder:1.5b",
    "qwen3:1.7b"
]

CLASSIFIER_PROMPT = """You are a classifier. Your task is to determine whether the input is a real question or a meaningful request that requires an answer.

Return "YES" if the input:
- Asks a question
- Requests information, explanation, clarification, or action
- Introduces a new topic that expects a response

Return "NO" if the input:
- Is only a reaction, acknowledgement, or filler
- Expresses agreement, hesitation, encouragement, or continuation
- Does not require an actual answer

Rules:
- Output only one word: YES or NO
- Do not explain your reasoning
- Do not add punctuation or extra text
- Always choose one option, even if uncertain

Input: {user_input}"""


def call_ollama(prompt: str, model: str, timeout: int = 60) -> Tuple[str, float, bool]:
    """Call Ollama API"""
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "think": False,
        "options": {"temperature": 0.0}
    }
    
    start_time = time.time()
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=timeout)
        response.raise_for_status()
        end_time = time.time()
        
        result = response.json()
        response_text = result.get("response", "").strip()
        return response_text, end_time - start_time, True
    except Exception as e:
        return f"ERROR: {str(e)}", time.time() - start_time, False


def analyze_model(model: str, test_cases: List[Dict]) -> List[Dict]:
    """Analyze timing for all test cases for one model"""
    print(f"\n{'='*80}")
    print(f"Analyzing: {model}")
    print(f"{'='*80}")
    
    results = []
    
    for idx, test_case in enumerate(test_cases, 1):
        full_prompt = CLASSIFIER_PROMPT.format(user_input=test_case["input"])
        response, response_time, success = call_ollama(full_prompt, model)
        
        results.append({
            "test_number": idx,
            "input": test_case["input"],
            "input_length": len(test_case["input"]),
            "expected": test_case["expected"],
            "response_time": response_time,
            "success": success
        })
        
        # Show progress for slow ones
        if response_time > 0.5:
            print(f"  Test {idx}: {response_time:.3f}s (SLOW!) - {test_case['input'][:60]}...")
        elif idx % 20 == 0:
            print(f"  Progress: {idx}/{len(test_cases)} tests completed")
    
    return results


def generate_report(all_results: Dict[str, List[Dict]], test_cases: List[Dict]):
    """Generate markdown report of slow questions"""
    
    md = f"""# Slow Questions Analysis

**Total Test Cases:** {len(test_cases)}  
**Models Analyzed:** {len(all_results)}

---

## Summary: Slowest Questions by Model

"""
    
    for model, results in all_results.items():
        # Sort by response time
        sorted_results = sorted(results, key=lambda x: x["response_time"], reverse=True)
        top_10 = sorted_results[:10]
        
        md += f"\n### {model}\n\n"
        md += f"**Slowest 10 Questions:**\n\n"
        md += "| Rank | Time | Length | Input | Expected |\n"
        md += "|------|------|--------|-------|----------|\n"
        
        for rank, result in enumerate(top_10, 1):
            input_preview = result["input"][:80].replace("\n", " ").replace("|", "\\|")
            if len(result["input"]) > 80:
                input_preview += "..."
            md += f"| {rank} | {result['response_time']:.3f}s | {result['input_length']} | {input_preview} | {result['expected']} |\n"
        
        # Statistics
        times = [r["response_time"] for r in results if r["success"]]
        avg_time = sum(times) / len(times) if times else 0
        max_time = max(times) if times else 0
        min_time = min(times) if times else 0
        
        slow_count = sum(1 for t in times if t > 0.5)
        very_slow_count = sum(1 for t in times if t > 1.0)
        
        md += f"\n**Statistics:**\n"
        md += f"- Average: {avg_time:.3f}s\n"
        md += f"- Min: {min_time:.3f}s\n"
        md += f"- Max: {max_time:.3f}s\n"
        md += f"- Slow (>0.5s): {slow_count}/{len(times)} ({slow_count/len(times)*100:.1f}%)\n"
        md += f"- Very Slow (>1.0s): {very_slow_count}/{len(times)} ({very_slow_count/len(times)*100:.1f}%)\n"
    
    md += "\n---\n\n## Detailed Analysis: Questions Taking >0.5s\n\n"
    
    for model, results in all_results.items():
        slow_results = [r for r in results if r["response_time"] > 0.5]
        
        if slow_results:
            md += f"\n### {model} - {len(slow_results)} Slow Questions\n\n"
            
            for result in sorted(slow_results, key=lambda x: x["response_time"], reverse=True):
                md += f"**Test #{result['test_number']} - {result['response_time']:.3f}s**\n"
                md += f"- Length: {result['input_length']} characters\n"
                md += f"- Expected: {result['expected']}\n"
                md += f"- Input: `{result['input'][:200]}`\n"
                if len(result['input']) > 200:
                    md += f"  _(truncated, full length: {result['input_length']} chars)_\n"
                md += "\n"
        else:
            md += f"\n### {model} - No Slow Questions! ✅\n\n"
            md += "All questions processed in under 0.5s.\n\n"
    
    md += "\n---\n\n## Comparison: Which Questions Are Universally Slow?\n\n"
    
    # Find questions that are slow across multiple models
    slow_by_test = {}
    for model, results in all_results.items():
        for result in results:
            if result["response_time"] > 0.5:
                test_num = result["test_number"]
                if test_num not in slow_by_test:
                    slow_by_test[test_num] = {
                        "input": result["input"],
                        "length": result["input_length"],
                        "expected": result["expected"],
                        "models": []
                    }
                slow_by_test[test_num]["models"].append({
                    "model": model,
                    "time": result["response_time"]
                })
    
    # Sort by number of models affected
    universal_slow = sorted(
        slow_by_test.items(),
        key=lambda x: len(x[1]["models"]),
        reverse=True
    )
    
    if universal_slow:
        md += "Questions that are slow across multiple models:\n\n"
        
        for test_num, data in universal_slow[:20]:  # Top 20
            if len(data["models"]) > 1:  # Slow on multiple models
                md += f"**Test #{test_num}** - Slow on {len(data['models'])} models\n"
                md += f"- Length: {data['length']} characters\n"
                md += f"- Expected: {data['expected']}\n"
                md += f"- Input: `{data['input'][:150]}`\n"
                if len(data['input']) > 150:
                    md += f"  _(truncated)_\n"
                md += f"- Timings:\n"
                for model_data in sorted(data["models"], key=lambda x: x["time"], reverse=True):
                    md += f"  - {model_data['model']}: {model_data['time']:.3f}s\n"
                md += "\n"
    else:
        md += "No questions are consistently slow across models.\n\n"
    
    md += "\n---\n\n## Patterns in Slow Questions\n\n"
    
    # Analyze patterns
    for model, results in all_results.items():
        slow_results = [r for r in results if r["response_time"] > 0.5]
        
        if slow_results:
            md += f"### {model}\n\n"
            
            # Length analysis
            short_slow = [r for r in slow_results if r["input_length"] < 50]
            medium_slow = [r for r in slow_results if 50 <= r["input_length"] < 200]
            long_slow = [r for r in slow_results if r["input_length"] >= 200]
            
            md += f"**By Length:**\n"
            md += f"- Short (<50): {len(short_slow)}/{len(slow_results)}\n"
            md += f"- Medium (50-200): {len(medium_slow)}/{len(slow_results)}\n"
            md += f"- Long (>200): {len(long_slow)}/{len(slow_results)}\n\n"
            
            # Expected answer analysis
            yes_slow = [r for r in slow_results if r["expected"] == "YES"]
            no_slow = [r for r in slow_results if r["expected"] == "NO"]
            
            md += f"**By Expected Answer:**\n"
            md += f"- YES (questions): {len(yes_slow)}/{len(slow_results)}\n"
            md += f"- NO (acknowledgements): {len(no_slow)}/{len(slow_results)}\n\n"
    
    return md


def main():
    """Main execution"""
    try:
        print("Checking Ollama...")
        requests.get("http://localhost:11434/api/tags", timeout=5).raise_for_status()
        print("✓ Ollama is running\n")
        
        print("Loading test cases...")
        with open('test_cases_real_world.json', 'r') as f:
            test_cases = json.load(f)
        print(f"✓ Loaded {len(test_cases)} test cases\n")
        
        all_results = {}
        
        for model in MODELS:
            results = analyze_model(model, test_cases)
            all_results[model] = results
            
            # Save individual model results
            with open(f'timing_details_{model.replace(":", "_")}.json', 'w') as f:
                json.dump(results, f, indent=2)
        
        # Generate report
        print("\n\nGenerating report...")
        report = generate_report(all_results, test_cases)
        
        with open('SLOW_QUESTIONS_ANALYSIS.md', 'w') as f:
            f.write(report)
        
        print(f"\n✅ Report saved to: SLOW_QUESTIONS_ANALYSIS.md")
        print(f"✅ Individual timing files saved for each model")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
