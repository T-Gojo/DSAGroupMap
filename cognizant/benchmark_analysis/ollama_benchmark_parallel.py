#!/usr/bin/env python3
"""
Parallel Ollama Model Benchmarking Script
Tests the Qwen3:0.6b model with 500 test cases in parallel
"""

import requests
import time
import json
from typing import List, Dict, Tuple
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock
import statistics

# Ollama API endpoint
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen3:0.6b"

# Thread-safe counter for progress
progress_lock = Lock()
completed_count = 0

# Classifier prompt template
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


def call_ollama(prompt: str, timeout: int = 60) -> Tuple[str, float, bool]:
    """
    Call Ollama API with the given prompt
    Returns: (response_text, response_time_seconds, success)
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "think": False,  # Disable thinking for faster responses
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


def process_test_case(test_case: Dict, test_number: int, total: int) -> Dict:
    """Process a single test case"""
    global completed_count
    
    test_input = test_case["input"]
    expected = test_case["expected"]
    
    # Create the full prompt
    full_prompt = CLASSIFIER_PROMPT.format(user_input=test_input)
    
    # Call the model
    response, response_time, success = call_ollama(full_prompt)
    
    # Extract YES/NO
    extracted = extract_yes_no(response) if success else "ERROR"
    
    # Check if correct
    is_correct = extracted == expected
    
    # Update progress
    with progress_lock:
        completed_count += 1
        if completed_count % 10 == 0 or completed_count == total:
            print(f"Progress: {completed_count}/{total} ({completed_count/total*100:.1f}%)")
    
    # Return result
    return {
        "test_number": test_number,
        "input": test_input,
        "input_length": len(test_input),
        "expected": expected,
        "raw_response": response,
        "extracted": extracted,
        "correct": is_correct,
        "response_time": response_time,
        "success": success
    }


def run_parallel_benchmark(test_cases: List[Dict], max_workers: int = 10) -> List[Dict]:
    """Run benchmark tests in parallel"""
    total = len(test_cases)
    
    print(f"{'='*80}")
    print(f"Parallel Ollama Model Benchmark - {MODEL_NAME}")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total test cases: {total}")
    print(f"Parallel workers: {max_workers}")
    print(f"{'='*80}\n")
    
    results = []
    start_time = time.time()
    
    # Use ThreadPoolExecutor for parallel execution
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Submit all tasks
        future_to_test = {
            executor.submit(process_test_case, test_case, idx + 1, total): idx
            for idx, test_case in enumerate(test_cases)
        }
        
        # Collect results as they complete
        for future in as_completed(future_to_test):
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                print(f"Error processing test case: {e}")
    
    end_time = time.time()
    total_time = end_time - start_time
    
    # Sort results by test number
    results.sort(key=lambda x: x["test_number"])
    
    print(f"\n{'='*80}")
    print(f"Benchmark completed in {total_time:.2f}s")
    print(f"{'='*80}\n")
    
    return results, total_time


def analyze_results(results: List[Dict], total_time: float):
    """Analyze and display benchmark results"""
    total_tests = len(results)
    successful_tests = [r for r in results if r["success"]]
    failed_tests = [r for r in results if not r["success"]]
    
    correct_count = sum(1 for r in successful_tests if r["correct"])
    accuracy = (correct_count / len(successful_tests)) * 100 if successful_tests else 0
    
    response_times = [r["response_time"] for r in successful_tests]
    if response_times:
        avg_time = statistics.mean(response_times)
        median_time = statistics.median(response_times)
        min_time = min(response_times)
        max_time = max(response_times)
        stdev_time = statistics.stdev(response_times) if len(response_times) > 1 else 0
    else:
        avg_time = median_time = min_time = max_time = stdev_time = 0
    
    # Analyze by input length
    short_inputs = [r for r in successful_tests if r["input_length"] < 50]
    medium_inputs = [r for r in successful_tests if 50 <= r["input_length"] < 200]
    long_inputs = [r for r in successful_tests if r["input_length"] >= 200]
    
    print(f"{'='*80}")
    print(f"BENCHMARK RESULTS")
    print(f"{'='*80}\n")
    
    print(f"Model: {MODEL_NAME}")
    print(f"Total Tests: {total_tests}")
    print(f"Successful: {len(successful_tests)}")
    print(f"Failed: {len(failed_tests)}")
    print(f"Correct: {correct_count}")
    print(f"Incorrect: {len(successful_tests) - correct_count}")
    print(f"Accuracy: {accuracy:.2f}%\n")
    
    print(f"PERFORMANCE METRICS:")
    print(f"  Total Time: {total_time:.2f}s")
    print(f"  Average Response Time: {avg_time:.3f}s")
    print(f"  Median Response Time: {median_time:.3f}s")
    print(f"  Min Response Time: {min_time:.3f}s")
    print(f"  Max Response Time: {max_time:.3f}s")
    print(f"  Std Dev: {stdev_time:.3f}s")
    print(f"  Throughput: {len(successful_tests)/total_time:.2f} requests/second\n")
    
    # Analysis by input length
    print(f"ACCURACY BY INPUT LENGTH:")
    if short_inputs:
        short_correct = sum(1 for r in short_inputs if r["correct"])
        print(f"  Short (<50 chars): {short_correct}/{len(short_inputs)} = {short_correct/len(short_inputs)*100:.1f}%")
    if medium_inputs:
        medium_correct = sum(1 for r in medium_inputs if r["correct"])
        print(f"  Medium (50-200 chars): {medium_correct}/{len(medium_inputs)} = {medium_correct/len(medium_inputs)*100:.1f}%")
    if long_inputs:
        long_correct = sum(1 for r in long_inputs if r["correct"])
        print(f"  Long (>200 chars): {long_correct}/{len(long_inputs)} = {long_correct/len(long_inputs)*100:.1f}%")
    
    # Show sample incorrect predictions
    incorrect = [r for r in successful_tests if not r["correct"]]
    if incorrect:
        print(f"\nSAMPLE INCORRECT PREDICTIONS (showing first 10):")
        for r in incorrect[:10]:
            print(f"  Test {r['test_number']}: '{r['input'][:60]}...'")
            print(f"    Expected: {r['expected']}, Got: {r['extracted']}")
    
    # Show failed requests
    if failed_tests:
        print(f"\nFAILED REQUESTS ({len(failed_tests)}):")
        for r in failed_tests[:5]:
            print(f"  Test {r['test_number']}: {r['raw_response'][:80]}")
    
    # Response time percentiles
    if response_times:
        response_times_sorted = sorted(response_times)
        p50 = response_times_sorted[len(response_times_sorted) // 2]
        p90 = response_times_sorted[int(len(response_times_sorted) * 0.9)]
        p95 = response_times_sorted[int(len(response_times_sorted) * 0.95)]
        p99 = response_times_sorted[int(len(response_times_sorted) * 0.99)]
        
        print(f"\nRESPONSE TIME PERCENTILES:")
        print(f"  P50: {p50:.3f}s")
        print(f"  P90: {p90:.3f}s")
        print(f"  P95: {p95:.3f}s")
        print(f"  P99: {p99:.3f}s")
    
    print(f"\n{'='*80}\n")
    
    # Save results to JSON
    output_file = f"benchmark_results_parallel_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump({
            "model": MODEL_NAME,
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_tests": total_tests,
                "successful": len(successful_tests),
                "failed": len(failed_tests),
                "correct": correct_count,
                "accuracy": accuracy,
                "total_time": total_time,
                "avg_response_time": avg_time,
                "median_response_time": median_time,
                "min_response_time": min_time,
                "max_response_time": max_time,
                "stdev_response_time": stdev_time,
                "throughput": len(successful_tests)/total_time if total_time > 0 else 0,
            },
            "results": results
        }, f, indent=2)
    
    print(f"Results saved to: {output_file}")


def main():
    """Main execution function"""
    try:
        # Check if Ollama is running
        print("Checking Ollama connection...")
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        response.raise_for_status()
        print("✓ Ollama is running\n")
        
        # Load test cases
        print("Loading test cases...")
        with open('test_cases_500.json', 'r') as f:
            test_cases = json.load(f)
        print(f"✓ Loaded {len(test_cases)} test cases\n")
        
        # Run parallel benchmark
        results, total_time = run_parallel_benchmark(test_cases, max_workers=10)
        
        # Analyze results
        analyze_results(results, total_time)
        
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to Ollama. Make sure Ollama is running.")
        print("Start Ollama with: ollama serve")
    except FileNotFoundError:
        print("ERROR: test_cases_500.json not found. Run generate_test_cases.py first.")
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
