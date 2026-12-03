#!/usr/bin/env python3
"""
Compare qwen3:0.6b vs qwen3:1.7b on the same test cases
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

# Models to compare
MODELS = ["qwen3:0.6b", "qwen3:1.7b"]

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


def call_ollama(prompt: str, model: str, timeout: int = 60) -> Tuple[str, float, bool]:
    """Call Ollama API with the given prompt and model"""
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "think": False,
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


def process_test_case(test_case: Dict, test_number: int, model: str, total: int) -> Dict:
    """Process a single test case with a specific model"""
    global completed_count
    
    test_input = test_case["input"]
    expected = test_case["expected"]
    
    full_prompt = CLASSIFIER_PROMPT.format(user_input=test_input)
    
    response, response_time, success = call_ollama(full_prompt, model)
    
    extracted = extract_yes_no(response) if success else "ERROR"
    is_correct = extracted == expected
    
    with progress_lock:
        completed_count += 1
        if completed_count % 10 == 0 or completed_count == total:
            print(f"Progress [{model}]: {completed_count}/{total} ({completed_count/total*100:.1f}%)")
    
    return {
        "test_number": test_number,
        "input": test_input,
        "input_length": len(test_input),
        "expected": expected,
        "raw_response": response,
        "extracted": extracted,
        "correct": is_correct,
        "response_time": response_time,
        "success": success,
        "model": model
    }


def run_benchmark_for_model(test_cases: List[Dict], model: str, max_workers: int = 10) -> Tuple[List[Dict], float]:
    """Run benchmark for a specific model"""
    global completed_count
    completed_count = 0
    
    total = len(test_cases)
    
    print(f"\n{'='*80}")
    print(f"Benchmarking Model: {model}")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total test cases: {total}")
    print(f"{'='*80}\n")
    
    results = []
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_test = {
            executor.submit(process_test_case, test_case, idx + 1, model, total): idx
            for idx, test_case in enumerate(test_cases)
        }
        
        for future in as_completed(future_to_test):
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                print(f"Error processing test case: {e}")
    
    end_time = time.time()
    total_time = end_time - start_time
    
    results.sort(key=lambda x: x["test_number"])
    
    print(f"\n{'='*80}")
    print(f"Model {model} completed in {total_time:.2f}s")
    print(f"{'='*80}\n")
    
    return results, total_time


def analyze_and_compare(results_by_model: Dict[str, Tuple[List[Dict], float]]):
    """Analyze and compare results from different models"""
    print(f"\n{'='*80}")
    print(f"MODEL COMPARISON RESULTS")
    print(f"{'='*80}\n")
    
    comparison = {}
    
    for model, (results, total_time) in results_by_model.items():
        successful = [r for r in results if r["success"]]
        correct = sum(1 for r in successful if r["correct"])
        accuracy = (correct / len(successful)) * 100 if successful else 0
        
        response_times = [r["response_time"] for r in successful]
        avg_time = statistics.mean(response_times) if response_times else 0
        median_time = statistics.median(response_times) if response_times else 0
        
        # Accuracy by length
        short = [r for r in successful if r["input_length"] < 50]
        medium = [r for r in successful if 50 <= r["input_length"] < 200]
        long = [r for r in successful if r["input_length"] >= 200]
        
        short_acc = (sum(1 for r in short if r["correct"]) / len(short) * 100) if short else 0
        medium_acc = (sum(1 for r in medium if r["correct"]) / len(medium) * 100) if medium else 0
        long_acc = (sum(1 for r in long if r["correct"]) / len(long) * 100) if long else 0
        
        comparison[model] = {
            "total_tests": len(results),
            "successful": len(successful),
            "correct": correct,
            "accuracy": accuracy,
            "total_time": total_time,
            "avg_time": avg_time,
            "median_time": median_time,
            "throughput": len(successful) / total_time if total_time > 0 else 0,
            "short_accuracy": short_acc,
            "medium_accuracy": medium_acc,
            "long_accuracy": long_acc,
            "short_count": len(short),
            "medium_count": len(medium),
            "long_count": len(long),
        }
    
    # Print comparison table
    print(f"{'Metric':<30} {'qwen3:0.6b':<20} {'qwen3:1.7b':<20} {'Difference':<15}")
    print(f"{'-'*85}")
    
    metrics = [
        ("Total Tests", "total_tests", ""),
        ("Successful", "successful", ""),
        ("Correct", "correct", ""),
        ("Accuracy (%)", "accuracy", "%"),
        ("Total Time (s)", "total_time", "s"),
        ("Avg Response Time (s)", "avg_time", "s"),
        ("Median Response Time (s)", "median_time", "s"),
        ("Throughput (req/s)", "throughput", "req/s"),
        ("", "", ""),
        ("Short Input Accuracy (%)", "short_accuracy", "%"),
        ("Medium Input Accuracy (%)", "medium_accuracy", "%"),
        ("Long Input Accuracy (%)", "long_accuracy", "%"),
    ]
    
    for label, key, unit in metrics:
        if not label:
            print()
            continue
        
        val_06b = comparison["qwen3:0.6b"].get(key, 0)
        val_17b = comparison["qwen3:1.7b"].get(key, 0)
        
        if key in ["accuracy", "short_accuracy", "medium_accuracy", "long_accuracy", "throughput", "avg_time", "median_time", "total_time"]:
            diff = val_17b - val_06b
            diff_str = f"{diff:+.2f}{unit}"
            val_06b_str = f"{val_06b:.2f}{unit}"
            val_17b_str = f"{val_17b:.2f}{unit}"
        else:
            diff = val_17b - val_06b
            diff_str = f"{diff:+.0f}"
            val_06b_str = f"{val_06b:.0f}"
            val_17b_str = f"{val_17b:.0f}"
        
        print(f"{label:<30} {val_06b_str:<20} {val_17b_str:<20} {diff_str:<15}")
    
    print(f"\n{'='*80}\n")
    
    # Determine winner
    acc_06b = comparison["qwen3:0.6b"]["accuracy"]
    acc_17b = comparison["qwen3:1.7b"]["accuracy"]
    
    print("WINNER:")
    if acc_17b > acc_06b:
        improvement = acc_17b - acc_06b
        print(f"🏆 qwen3:1.7b is MORE ACCURATE by {improvement:.2f}%")
    elif acc_06b > acc_17b:
        improvement = acc_06b - acc_17b
        print(f"🏆 qwen3:0.6b is MORE ACCURATE by {improvement:.2f}%")
    else:
        print(f"🤝 Both models have EQUAL ACCURACY ({acc_06b:.2f}%)")
    
    # Speed comparison
    speed_06b = comparison["qwen3:0.6b"]["avg_time"]
    speed_17b = comparison["qwen3:1.7b"]["avg_time"]
    
    if speed_06b < speed_17b:
        speedup = speed_17b / speed_06b
        print(f"⚡ qwen3:0.6b is FASTER by {speedup:.2f}x")
    else:
        speedup = speed_06b / speed_17b
        print(f"⚡ qwen3:1.7b is FASTER by {speedup:.2f}x")
    
    print(f"\n{'='*80}\n")
    
    return comparison


def main():
    """Main execution function"""
    try:
        # Check Ollama connection
        print("Checking Ollama connection...")
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        response.raise_for_status()
        print("✓ Ollama is running\n")
        
        # Load test cases
        print("Loading test cases...")
        with open('test_cases_real_world.json', 'r') as f:
            test_cases = json.load(f)
        print(f"✓ Loaded {len(test_cases)} test cases\n")
        
        # Run benchmarks for both models
        results_by_model = {}
        
        for model in MODELS:
            results, total_time = run_benchmark_for_model(test_cases, model, max_workers=10)
            results_by_model[model] = (results, total_time)
        
        # Analyze and compare
        comparison = analyze_and_compare(results_by_model)
        
        # Save results
        output_file = f"model_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, 'w') as f:
            json.dump({
                "timestamp": datetime.now().isoformat(),
                "models": MODELS,
                "comparison": comparison,
                "detailed_results": {
                    model: results for model, (results, _) in results_by_model.items()
                }
            }, f, indent=2)
        
        print(f"Detailed results saved to: {output_file}")
        
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to Ollama. Make sure Ollama is running.")
    except FileNotFoundError:
        print("ERROR: test_cases_real_world.json not found.")
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
