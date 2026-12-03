#!/usr/bin/env python3
"""
Comprehensive comparison: 2 models × 2 thinking modes = 4 configurations
"""

import requests
import time
import json
from typing import List, Dict, Tuple
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock
import statistics

OLLAMA_API_URL = "http://localhost:11434/api/generate"

# Test configurations
CONFIGS = [
    {"model": "qwen3:0.6b", "think": False, "name": "0.6b-NoThink"},
    {"model": "qwen3:0.6b", "think": True, "name": "0.6b-Think"},
    {"model": "qwen3:1.7b", "think": False, "name": "1.7b-NoThink"},
    {"model": "qwen3:1.7b", "think": True, "name": "1.7b-Think"},
]

progress_lock = Lock()
completed_count = 0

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


def call_ollama(prompt: str, model: str, think: bool, timeout: int = 120) -> Tuple[str, float, bool]:
    """Call Ollama API"""
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "think": think,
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


def process_test_case(test_case: Dict, test_number: int, config: Dict, total: int) -> Dict:
    """Process single test case"""
    global completed_count
    
    full_prompt = CLASSIFIER_PROMPT.format(user_input=test_case["input"])
    response, response_time, success = call_ollama(
        full_prompt, config["model"], config["think"]
    )
    
    extracted = extract_yes_no(response) if success else "ERROR"
    is_correct = extracted == test_case["expected"]
    
    with progress_lock:
        completed_count += 1
        if completed_count % 20 == 0:
            print(f"Progress [{config['name']}]: {completed_count}/{total}")
    
    return {
        "test_number": test_number,
        "input": test_case["input"],
        "input_length": len(test_case["input"]),
        "expected": test_case["expected"],
        "extracted": extracted,
        "correct": is_correct,
        "response_time": response_time,
        "success": success,
        "config": config["name"]
    }


def run_benchmark(test_cases: List[Dict], config: Dict) -> Tuple[List[Dict], float]:
    """Run benchmark for one configuration"""
    global completed_count
    completed_count = 0
    
    print(f"\n{'='*80}")
    print(f"Testing: {config['name']} (Model: {config['model']}, Think: {config['think']})")
    print(f"{'='*80}")
    
    results = []
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = {
            executor.submit(process_test_case, tc, idx + 1, config, len(test_cases)): idx
            for idx, tc in enumerate(test_cases)
        }
        
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as e:
                print(f"Error: {e}")
    
    total_time = time.time() - start_time
    results.sort(key=lambda x: x["test_number"])
    
    print(f"Completed in {total_time:.2f}s\n")
    return results, total_time


def analyze_by_length(results: List[Dict]) -> Dict:
    """Analyze results by input length"""
    short = [r for r in results if r["input_length"] < 50]
    medium = [r for r in results if 50 <= r["input_length"] < 200]
    long = [r for r in results if r["input_length"] >= 200]
    
    def calc_stats(data):
        if not data:
            return {"count": 0, "accuracy": 0, "avg_time": 0, "min_time": 0, "max_time": 0}
        
        times = [r["response_time"] for r in data]
        correct = sum(1 for r in data if r["correct"])
        
        return {
            "count": len(data),
            "accuracy": (correct / len(data) * 100) if data else 0,
            "avg_time": statistics.mean(times),
            "min_time": min(times),
            "max_time": max(times),
            "median_time": statistics.median(times)
        }
    
    return {
        "short": calc_stats(short),
        "medium": calc_stats(medium),
        "long": calc_stats(long),
        "overall": calc_stats(results)
    }


def print_detailed_tables(all_results: Dict):
    """Print comprehensive comparison tables"""
    
    print("\n" + "="*120)
    print("COMPREHENSIVE COMPARISON: ALL CONFIGURATIONS")
    print("="*120 + "\n")
    
    # Table 1: Overall Performance
    print("TABLE 1: OVERALL PERFORMANCE")
    print("-" * 120)
    print(f"{'Configuration':<20} {'Accuracy':<12} {'Avg Time':<12} {'Min Time':<12} {'Max Time':<12} {'Throughput':<15}")
    print("-" * 120)
    
    for config_name, stats in all_results.items():
        overall = stats["overall"]
        throughput = overall["count"] / stats["total_time"] if stats["total_time"] > 0 else 0
        print(f"{config_name:<20} {overall['accuracy']:>10.2f}% {overall['avg_time']:>10.3f}s {overall['min_time']:>10.3f}s {overall['max_time']:>10.3f}s {throughput:>13.2f} req/s")
    
    print("\n")
    
    # Table 2: Accuracy by Input Length
    print("TABLE 2: ACCURACY BY INPUT LENGTH")
    print("-" * 100)
    print(f"{'Configuration':<20} {'Short (<50)':<15} {'Medium (50-200)':<20} {'Long (>200)':<15} {'Overall':<12}")
    print("-" * 100)
    
    for config_name, stats in all_results.items():
        print(f"{config_name:<20} {stats['short']['accuracy']:>13.2f}% {stats['medium']['accuracy']:>18.2f}% {stats['long']['accuracy']:>13.2f}% {stats['overall']['accuracy']:>10.2f}%")
    
    print("\n")
    
    # Table 3: Response Time by Input Length
    print("TABLE 3: AVERAGE RESPONSE TIME BY INPUT LENGTH (seconds)")
    print("-" * 100)
    print(f"{'Configuration':<20} {'Short (<50)':<15} {'Medium (50-200)':<20} {'Long (>200)':<15} {'Overall':<12}")
    print("-" * 100)
    
    for config_name, stats in all_results.items():
        print(f"{config_name:<20} {stats['short']['avg_time']:>13.3f}s {stats['medium']['avg_time']:>18.3f}s {stats['long']['avg_time']:>13.3f}s {stats['overall']['avg_time']:>10.3f}s")
    
    print("\n")
    
    # Table 4: Min Response Time by Input Length
    print("TABLE 4: MINIMUM RESPONSE TIME BY INPUT LENGTH (seconds)")
    print("-" * 100)
    print(f"{'Configuration':<20} {'Short (<50)':<15} {'Medium (50-200)':<20} {'Long (>200)':<15} {'Overall':<12}")
    print("-" * 100)
    
    for config_name, stats in all_results.items():
        print(f"{config_name:<20} {stats['short']['min_time']:>13.3f}s {stats['medium']['min_time']:>18.3f}s {stats['long']['min_time']:>13.3f}s {stats['overall']['min_time']:>10.3f}s")
    
    print("\n")
    
    # Table 5: Max Response Time by Input Length
    print("TABLE 5: MAXIMUM RESPONSE TIME BY INPUT LENGTH (seconds)")
    print("-" * 100)
    print(f"{'Configuration':<20} {'Short (<50)':<15} {'Medium (50-200)':<20} {'Long (>200)':<15} {'Overall':<12}")
    print("-" * 100)
    
    for config_name, stats in all_results.items():
        print(f"{config_name:<20} {stats['short']['max_time']:>13.3f}s {stats['medium']['max_time']:>18.3f}s {stats['long']['max_time']:>13.3f}s {stats['overall']['max_time']:>10.3f}s")
    
    print("\n")
    
    # Table 6: Test Count by Input Length
    print("TABLE 6: TEST COUNT BY INPUT LENGTH")
    print("-" * 100)
    print(f"{'Configuration':<20} {'Short (<50)':<15} {'Medium (50-200)':<20} {'Long (>200)':<15} {'Total':<12}")
    print("-" * 100)
    
    for config_name, stats in all_results.items():
        total = stats['short']['count'] + stats['medium']['count'] + stats['long']['count']
        print(f"{config_name:<20} {stats['short']['count']:>13} {stats['medium']['count']:>18} {stats['long']['count']:>13} {total:>10}")
    
    print("\n")
    
    # Table 7: Thinking Mode Comparison
    print("TABLE 7: THINKING MODE IMPACT (Same Model)")
    print("-" * 120)
    print(f"{'Model':<15} {'Metric':<20} {'No Thinking':<20} {'With Thinking':<20} {'Difference':<20}")
    print("-" * 120)
    
    for model in ["qwen3:0.6b", "qwen3:1.7b"]:
        no_think = f"{model.split(':')[1]}-NoThink"
        think = f"{model.split(':')[1]}-Think"
        
        if no_think in all_results and think in all_results:
            # Accuracy
            acc_diff = all_results[think]["overall"]["accuracy"] - all_results[no_think]["overall"]["accuracy"]
            print(f"{model:<15} {'Accuracy':<20} {all_results[no_think]['overall']['accuracy']:>18.2f}% {all_results[think]['overall']['accuracy']:>18.2f}% {acc_diff:>18.2f}%")
            
            # Avg Time
            time_diff = all_results[think]["overall"]["avg_time"] - all_results[no_think]["overall"]["avg_time"]
            print(f"{'':<15} {'Avg Response Time':<20} {all_results[no_think]['overall']['avg_time']:>18.3f}s {all_results[think]['overall']['avg_time']:>18.3f}s {time_diff:>18.3f}s")
            
            # Throughput
            tp_no = all_results[no_think]["overall"]["count"] / all_results[no_think]["total_time"]
            tp_yes = all_results[think]["overall"]["count"] / all_results[think]["total_time"]
            tp_diff = tp_yes - tp_no
            print(f"{'':<15} {'Throughput':<20} {tp_no:>16.2f} r/s {tp_yes:>16.2f} r/s {tp_diff:>16.2f} r/s")
            print("-" * 120)
    
    print("\n")
    
    # Table 8: Model Size Comparison
    print("TABLE 8: MODEL SIZE IMPACT (Same Thinking Mode)")
    print("-" * 120)
    print(f"{'Thinking Mode':<20} {'Metric':<20} {'0.6b Model':<20} {'1.7b Model':<20} {'Difference':<20}")
    print("-" * 120)
    
    for think_mode in ["NoThink", "Think"]:
        config_06b = f"0.6b-{think_mode}"
        config_17b = f"1.7b-{think_mode}"
        
        if config_06b in all_results and config_17b in all_results:
            # Accuracy
            acc_diff = all_results[config_17b]["overall"]["accuracy"] - all_results[config_06b]["overall"]["accuracy"]
            print(f"{think_mode:<20} {'Accuracy':<20} {all_results[config_06b]['overall']['accuracy']:>18.2f}% {all_results[config_17b]['overall']['accuracy']:>18.2f}% {acc_diff:>18.2f}%")
            
            # Avg Time
            time_diff = all_results[config_17b]["overall"]["avg_time"] - all_results[config_06b]["overall"]["avg_time"]
            print(f"{'':<20} {'Avg Response Time':<20} {all_results[config_06b]['overall']['avg_time']:>18.3f}s {all_results[config_17b]['overall']['avg_time']:>18.3f}s {time_diff:>18.3f}s")
            print("-" * 120)
    
    print("\n")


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
        
        for config in CONFIGS:
            results, total_time = run_benchmark(test_cases, config)
            stats = analyze_by_length(results)
            stats["total_time"] = total_time
            all_results[config["name"]] = stats
        
        print_detailed_tables(all_results)
        
        # Save results
        output_file = f"comprehensive_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(output_file, 'w') as f:
            json.dump(all_results, f, indent=2)
        
        print(f"Detailed results saved to: {output_file}")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
