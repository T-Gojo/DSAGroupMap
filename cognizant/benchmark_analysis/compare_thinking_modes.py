#!/usr/bin/env python3
"""
Compare benchmark results with thinking enabled vs disabled
Run a subset of tests with both modes for comparison
"""

import requests
import time
import json
from typing import List, Dict, Tuple
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen3:0.6b"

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


def call_ollama(prompt: str, think: bool, timeout: int = 60) -> Tuple[str, float, bool]:
    """Call Ollama API with the given prompt"""
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "think": think,
        "options": {
            "temperature": 0.0,
        }
    }
    
    start_time = time.time()
    
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=timeout)
        response.raise_for_status()
        
        end_time = time.time()
        response_time = end_time - start_time
        
        result = response.json()
        response_text = result.get("response", "").strip()
        
        return response_text, response_time, True
    
    except Exception as e:
        end_time = time.time()
        response_time = end_time - start_time
        return f"ERROR: {str(e)}", response_time, False


def extract_yes_no(response: str) -> str:
    """Extract YES or NO from the response"""
    response_upper = response.upper().strip()
    
    if "YES" in response_upper and "NO" not in response_upper:
        return "YES"
    elif "NO" in response_upper and "YES" not in response_upper:
        return "NO"
    elif response_upper.startswith("YES"):
        return "YES"
    elif response_upper.startswith("NO"):
        return "NO"
    else:
        return response_upper[:10]


def test_both_modes(test_case: Dict, test_number: int) -> Dict:
    """Test a single case with both thinking modes"""
    test_input = test_case["input"]
    expected = test_case["expected"]
    full_prompt = CLASSIFIER_PROMPT.format(user_input=test_input)
    
    # Test with thinking enabled
    response_think, time_think, success_think = call_ollama(full_prompt, think=True)
    extracted_think = extract_yes_no(response_think) if success_think else "ERROR"
    correct_think = extracted_think == expected
    
    # Test with thinking disabled
    response_no_think, time_no_think, success_no_think = call_ollama(full_prompt, think=False)
    extracted_no_think = extract_yes_no(response_no_think) if success_no_think else "ERROR"
    correct_no_think = extracted_no_think == expected
    
    return {
        "test_number": test_number,
        "input": test_input,
        "input_length": len(test_input),
        "expected": expected,
        "thinking_enabled": {
            "response": response_think,
            "extracted": extracted_think,
            "correct": correct_think,
            "time": time_think,
        },
        "thinking_disabled": {
            "response": response_no_think,
            "extracted": extracted_no_think,
            "correct": correct_no_think,
            "time": time_no_think,
        },
        "speed_improvement": time_think / time_no_think if time_no_think > 0 else 0,
        "both_correct": correct_think and correct_no_think,
        "both_wrong": not correct_think and not correct_no_think,
        "only_thinking_correct": correct_think and not correct_no_think,
        "only_no_thinking_correct": not correct_think and correct_no_think,
    }


def main():
    """Main execution function"""
    print("Loading test cases...")
    with open('test_cases_500.json', 'r') as f:
        all_test_cases = json.load(f)
    
    # Select a diverse subset of 50 test cases
    # 25 questions, 25 acknowledgements
    questions = [tc for tc in all_test_cases if tc['expected'] == 'YES']
    acknowledgements = [tc for tc in all_test_cases if tc['expected'] == 'NO']
    
    # Get diverse lengths
    short_q = [q for q in questions if len(q['input']) < 50][:8]
    medium_q = [q for q in questions if 50 <= len(q['input']) < 200][:9]
    long_q = [q for q in questions if len(q['input']) >= 200][:8]
    
    short_a = [a for a in acknowledgements if len(a['input']) < 50][:15]
    medium_a = [a for a in acknowledgements if 50 <= len(a['input']) < 200][:10]
    
    test_cases = short_q + medium_q + long_q + short_a + medium_a
    
    print(f"Testing {len(test_cases)} cases with both thinking modes...")
    print(f"{'='*80}\n")
    
    results = []
    for idx, test_case in enumerate(test_cases, 1):
        print(f"Testing {idx}/{len(test_cases)}...", end='\r')
        result = test_both_modes(test_case, idx)
        results.append(result)
    
    print(f"\n{'='*80}")
    print("COMPARISON RESULTS")
    print(f"{'='*80}\n")
    
    # Calculate statistics
    think_correct = sum(1 for r in results if r['thinking_enabled']['correct'])
    no_think_correct = sum(1 for r in results if r['thinking_disabled']['correct'])
    
    think_avg_time = sum(r['thinking_enabled']['time'] for r in results) / len(results)
    no_think_avg_time = sum(r['thinking_disabled']['time'] for r in results) / len(results)
    
    both_correct = sum(1 for r in results if r['both_correct'])
    both_wrong = sum(1 for r in results if r['both_wrong'])
    only_think = sum(1 for r in results if r['only_thinking_correct'])
    only_no_think = sum(1 for r in results if r['only_no_thinking_correct'])
    
    print(f"ACCURACY:")
    print(f"  Thinking Enabled:  {think_correct}/{len(results)} = {think_correct/len(results)*100:.1f}%")
    print(f"  Thinking Disabled: {no_think_correct}/{len(results)} = {no_think_correct/len(results)*100:.1f}%")
    print(f"  Accuracy Difference: {(think_correct - no_think_correct)/len(results)*100:+.1f}%\n")
    
    print(f"RESPONSE TIME:")
    print(f"  Thinking Enabled:  {think_avg_time:.3f}s average")
    print(f"  Thinking Disabled: {no_think_avg_time:.3f}s average")
    print(f"  Speed Improvement: {think_avg_time/no_think_avg_time:.2f}x faster without thinking\n")
    
    print(f"AGREEMENT:")
    print(f"  Both Correct: {both_correct} ({both_correct/len(results)*100:.1f}%)")
    print(f"  Both Wrong: {both_wrong} ({both_wrong/len(results)*100:.1f}%)")
    print(f"  Only Thinking Correct: {only_think} ({only_think/len(results)*100:.1f}%)")
    print(f"  Only No-Thinking Correct: {only_no_think} ({only_no_think/len(results)*100:.1f}%)\n")
    
    # Show cases where thinking made a difference
    print(f"CASES WHERE THINKING HELPED:")
    thinking_helped = [r for r in results if r['only_thinking_correct']]
    for r in thinking_helped[:10]:
        print(f"  '{r['input'][:60]}...'")
        print(f"    Expected: {r['expected']}")
        print(f"    With thinking: {r['thinking_enabled']['extracted']} ✓")
        print(f"    Without thinking: {r['thinking_disabled']['extracted']} ✗")
        print()
    
    # Save results
    output_file = f"comparison_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_tests": len(results),
                "thinking_enabled_accuracy": think_correct / len(results),
                "thinking_disabled_accuracy": no_think_correct / len(results),
                "thinking_enabled_avg_time": think_avg_time,
                "thinking_disabled_avg_time": no_think_avg_time,
                "speed_improvement": think_avg_time / no_think_avg_time,
                "both_correct": both_correct,
                "both_wrong": both_wrong,
                "only_thinking_correct": only_think,
                "only_no_thinking_correct": only_no_think,
            },
            "results": results
        }, f, indent=2)
    
    print(f"Results saved to: {output_file}")


if __name__ == "__main__":
    main()
