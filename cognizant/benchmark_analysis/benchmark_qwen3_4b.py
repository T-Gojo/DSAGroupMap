#!/usr/bin/env python3
"""
Benchmark script for qwen3:4b model (no-thinking mode)
"""

import requests
import time
import json
from typing import List, Dict, Tuple
from datetime import datetime
import statistics

OLLAMA_API_URL = "http://localhost:11434/api/chat"
MODEL_NAME = "qwen3:4b"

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
    """Call Ollama API using chat endpoint with system message to disable thinking"""
    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "You are a direct classifier. Answer ONLY with YES or NO. Do not think, do not explain, do not use tags. Output only the word YES or NO."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False,
        "options": {
            "temperature": 0.0,
            "num_predict": 50
        }
    }
    
    start_time = time.time()
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=timeout)
        response.raise_for_status()
        end_time = time.time()
        
        result = response.json()
        message = result.get("message", {})
        # qwen3:4b puts output in thinking field when in thinking mode
        response_text = message.get("content", "").strip()
        if not response_text:
            response_text = message.get("thinking", "").strip()
        return response_text, end_time - start_time, True
    except Exception as e:
        return f"ERROR: {str(e)}", time.time() - start_time, False


def extract_yes_no(response: str) -> str:
    """Extract YES or NO"""
    response_upper = response.upper().strip()
    if "YES" in response_upper and "NO" not in response_upper:
        return "YES"
    elif "NO" in response_upper and "YES" not in response_upper:
        return "NO"
    elif response_upper.startswith("YES"):
        return "YES"
    elif response_upper.startswith("NO"):
        return "NO"
    return response_upper[:10]


def run_benchmark(test_cases: List[Dict]) -> Tuple[List[Dict], Dict]:
    """Run benchmark"""
    print(f"{'='*80}")
    print(f"Benchmarking: {MODEL_NAME} (no-thinking mode)")
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Test cases: {len(test_cases)}")
    print(f"{'='*80}\n")
    
    results = []
    start_time = time.time()
    
    for idx, test_case in enumerate(test_cases, 1):
        print(f"Test {idx}/{len(test_cases)}: ", end="", flush=True)
        
        full_prompt = CLASSIFIER_PROMPT.format(user_input=test_case["input"])
        response, response_time, success = call_ollama(full_prompt, MODEL_NAME)
        
        extracted = extract_yes_no(response) if success else "ERROR"
        is_correct = extracted == test_case["expected"]
        
        result = {
            "test_number": idx,
            "input": test_case["input"],
            "input_length": len(test_case["input"]),
            "expected": test_case["expected"],
            "extracted": extracted,
            "correct": is_correct,
            "response_time": response_time,
            "success": success
        }
        results.append(result)
        
        status = "✓" if is_correct else "✗"
        print(f"{status} ({response_time:.3f}s)")
    
    total_time = time.time() - start_time
    
    # Calculate statistics
    successful = [r for r in results if r["success"]]
    correct = sum(1 for r in successful if r["correct"])
    accuracy = (correct / len(successful) * 100) if successful else 0
    
    times = [r["response_time"] for r in successful]
    
    stats = {
        "model": MODEL_NAME,
        "total_tests": len(results),
        "successful": len(successful),
        "failed": len(results) - len(successful),
        "correct": correct,
        "accuracy": accuracy,
        "total_time": total_time,
        "avg_time": statistics.mean(times) if times else 0,
        "median_time": statistics.median(times) if times else 0,
        "min_time": min(times) if times else 0,
        "max_time": max(times) if times else 0,
        "std_dev": statistics.stdev(times) if len(times) > 1 else 0,
        "throughput": len(successful) / total_time if total_time > 0 else 0
    }
    
    # Accuracy by length
    short = [r for r in successful if r["input_length"] < 50]
    medium = [r for r in successful if 50 <= r["input_length"] < 200]
    long = [r for r in successful if r["input_length"] >= 200]
    
    stats["short_accuracy"] = (sum(1 for r in short if r["correct"]) / len(short) * 100) if short else 0
    stats["medium_accuracy"] = (sum(1 for r in medium if r["correct"]) / len(medium) * 100) if medium else 0
    stats["long_accuracy"] = (sum(1 for r in long if r["correct"]) / len(long) * 100) if long else 0
    
    return results, stats


def print_results(stats: Dict, results: List[Dict]):
    """Print formatted results"""
    print(f"\n{'='*80}")
    print(f"BENCHMARK RESULTS - {MODEL_NAME}")
    print(f"{'='*80}\n")
    
    print(f"ACCURACY:")
    print(f"  Overall: {stats['accuracy']:.2f}% ({stats['correct']}/{stats['successful']})")
    print(f"  Short inputs (<50 chars): {stats['short_accuracy']:.2f}%")
    print(f"  Medium inputs (50-200 chars): {stats['medium_accuracy']:.2f}%")
    print(f"  Long inputs (>200 chars): {stats['long_accuracy']:.2f}%\n")
    
    print(f"LATENCY & TIMING:")
    print(f"  Average response time: {stats['avg_time']:.3f}s")
    print(f"  Median response time: {stats['median_time']:.3f}s")
    print(f"  Min response time: {stats['min_time']:.3f}s")
    print(f"  Max response time: {stats['max_time']:.3f}s")
    print(f"  Standard deviation: {stats['std_dev']:.3f}s")
    print(f"  Total time: {stats['total_time']:.2f}s\n")
    
    print(f"THROUGHPUT:")
    print(f"  Requests per second: {stats['throughput']:.2f} req/s\n")
    
    # Show slowest queries
    sorted_results = sorted([r for r in results if r["success"]], key=lambda x: x["response_time"], reverse=True)
    print(f"SLOWEST 5 QUERIES:")
    for i, r in enumerate(sorted_results[:5], 1):
        print(f"  {i}. {r['response_time']:.3f}s - '{r['input'][:60]}...'")
    
    print(f"\n{'='*80}\n")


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
        
        # Run benchmark
        results, stats = run_benchmark(test_cases)
        
        # Print results
        print_results(stats, results)
        
        # Save results
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_file = f"benchmark_results_qwen3_4b_{timestamp}.json"
        
        with open(output_file, 'w') as f:
            json.dump({
                "stats": stats,
                "results": results,
                "timestamp": datetime.now().isoformat()
            }, f, indent=2)
        
        print(f"✅ Results saved to: {output_file}")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
