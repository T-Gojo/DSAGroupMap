#!/usr/bin/env python3
"""
Benchmark all 6 models with parallel execution
Tests one model at a time with varying parallel workers to test concurrency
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

# All models to test
MODELS = [
    {"name": "qwen3:0.6b", "size": "522 MB"},
    {"name": "deepseek-r1:1.5b", "size": "1.1 GB"},
    {"name": "qwen2.5-coder:1.5b", "size": "986 MB"},
    {"name": "qwen3:1.7b", "size": "1.4 GB"},
]

# Test with different parallel worker counts
WORKER_CONFIGS = [1, 5, 10, 20]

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


def process_test_case(test_case: Dict, test_number: int, model: str, total: int) -> Dict:
    """Process single test case"""
    global completed_count
    
    full_prompt = CLASSIFIER_PROMPT.format(user_input=test_case["input"])
    response, response_time, success = call_ollama(full_prompt, model)
    
    extracted = extract_yes_no(response) if success else "ERROR"
    is_correct = extracted == test_case["expected"]
    
    with progress_lock:
        completed_count += 1
    
    return {
        "test_number": test_number,
        "input": test_case["input"],
        "input_length": len(test_case["input"]),
        "expected": test_case["expected"],
        "extracted": extracted,
        "correct": is_correct,
        "response_time": response_time,
        "success": success
    }


def run_benchmark(test_cases: List[Dict], model: str, workers: int) -> Tuple[List[Dict], float, Dict]:
    """Run benchmark for one model with specified workers"""
    global completed_count
    completed_count = 0
    
    print(f"\n{'='*80}")
    print(f"Model: {model} | Workers: {workers}")
    print(f"{'='*80}")
    
    results = []
    start_time = time.time()
    
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(process_test_case, tc, idx + 1, model, len(test_cases)): idx
            for idx, tc in enumerate(test_cases)
        }
        
        for future in as_completed(futures):
            try:
                results.append(future.result())
            except Exception as e:
                print(f"Error: {e}")
    
    total_time = time.time() - start_time
    results.sort(key=lambda x: x["test_number"])
    
    # Calculate statistics
    successful = [r for r in results if r["success"]]
    correct = sum(1 for r in successful if r["correct"])
    accuracy = (correct / len(successful) * 100) if successful else 0
    
    times = [r["response_time"] for r in successful]
    
    stats = {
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
        "throughput": len(successful) / total_time if total_time > 0 else 0,
        "workers": workers
    }
    
    # Accuracy by length
    short = [r for r in successful if r["input_length"] < 50]
    medium = [r for r in successful if 50 <= r["input_length"] < 200]
    long = [r for r in successful if r["input_length"] >= 200]
    
    stats["short_accuracy"] = (sum(1 for r in short if r["correct"]) / len(short) * 100) if short else 0
    stats["medium_accuracy"] = (sum(1 for r in medium if r["correct"]) / len(medium) * 100) if medium else 0
    stats["long_accuracy"] = (sum(1 for r in long if r["correct"]) / len(long) * 100) if long else 0
    
    print(f"Completed: {stats['accuracy']:.2f}% accuracy in {total_time:.2f}s ({stats['throughput']:.2f} req/s)")
    
    return results, total_time, stats


def generate_markdown_report(all_results: Dict, test_cases_count: int):
    """Generate comprehensive markdown report"""
    
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    md = f"""# Complete Model Benchmark Report

**Generated:** {timestamp}  
**Test Cases:** {test_cases_count} real-world examples  
**Models Tested:** {len(MODELS)}  
**Parallel Configurations:** {WORKER_CONFIGS}

---

## Executive Summary

### Best Performers

"""
    
    # Find best in each category
    best_accuracy = max(all_results.items(), key=lambda x: x[1]["best_accuracy"])
    fastest = min(all_results.items(), key=lambda x: x[1]["best_avg_time"])
    highest_throughput = max(all_results.items(), key=lambda x: x[1]["best_throughput"])
    
    md += f"""
- **🏆 Best Accuracy:** {best_accuracy[0]} ({best_accuracy[1]['best_accuracy']:.2f}%)
- **⚡ Fastest Response:** {fastest[0]} ({fastest[1]['best_avg_time']:.3f}s average)
- **🚀 Highest Throughput:** {highest_throughput[0]} ({highest_throughput[1]['best_throughput']:.2f} req/s)

---

## Table 1: Overall Performance Summary

| Model | Size | Best Accuracy | Best Avg Time | Best Throughput | Optimal Workers |
|-------|------|---------------|---------------|-----------------|-----------------|
"""
    
    for model_info in MODELS:
        model_name = model_info["name"]
        if model_name in all_results:
            stats = all_results[model_name]
            md += f"| {model_name} | {model_info['size']} | {stats['best_accuracy']:.2f}% | {stats['best_avg_time']:.3f}s | {stats['best_throughput']:.2f} req/s | {stats['best_workers']} |\n"
    
    md += "\n---\n\n## Table 2: Accuracy by Input Length\n\n"
    md += "| Model | Short (<50) | Medium (50-200) | Long (>200) | Overall |\n"
    md += "|-------|-------------|-----------------|-------------|----------|\n"
    
    for model_info in MODELS:
        model_name = model_info["name"]
        if model_name in all_results:
            stats = all_results[model_name]
            md += f"| {model_name} | {stats['best_short_acc']:.2f}% | {stats['best_medium_acc']:.2f}% | {stats['best_long_acc']:.2f}% | {stats['best_accuracy']:.2f}% |\n"
    
    md += "\n---\n\n## Table 3: Response Time Analysis\n\n"
    md += "| Model | Min Time | Avg Time | Median Time | Max Time | Std Dev |\n"
    md += "|-------|----------|----------|-------------|----------|----------|\n"
    
    for model_info in MODELS:
        model_name = model_info["name"]
        if model_name in all_results:
            stats = all_results[model_name]
            md += f"| {model_name} | {stats['best_min_time']:.3f}s | {stats['best_avg_time']:.3f}s | {stats['best_median_time']:.3f}s | {stats['best_max_time']:.3f}s | {stats['best_std_dev']:.3f}s |\n"
    
    md += "\n---\n\n## Table 4: Parallel Performance (Workers Impact)\n\n"
    
    for model_info in MODELS:
        model_name = model_info["name"]
        if model_name in all_results:
            md += f"\n### {model_name}\n\n"
            md += "| Workers | Accuracy | Avg Time | Throughput | Total Time |\n"
            md += "|---------|----------|----------|------------|------------|\n"
            
            for worker_count in WORKER_CONFIGS:
                key = f"{worker_count}w"
                if key in all_results[model_name]["by_workers"]:
                    w_stats = all_results[model_name]["by_workers"][key]
                    md += f"| {worker_count} | {w_stats['accuracy']:.2f}% | {w_stats['avg_time']:.3f}s | {w_stats['throughput']:.2f} req/s | {w_stats['total_time']:.2f}s |\n"
    
    md += "\n---\n\n## Table 5: Model Size vs Performance\n\n"
    md += "| Model | Size | Accuracy | Speed | Efficiency Score* |\n"
    md += "|-------|------|----------|-------|-------------------|\n"
    
    for model_info in MODELS:
        model_name = model_info["name"]
        if model_name in all_results:
            stats = all_results[model_name]
            # Efficiency = accuracy / avg_time (higher is better)
            efficiency = stats['best_accuracy'] / stats['best_avg_time'] if stats['best_avg_time'] > 0 else 0
            md += f"| {model_name} | {model_info['size']} | {stats['best_accuracy']:.2f}% | {stats['best_avg_time']:.3f}s | {efficiency:.2f} |\n"
    
    md += "\n*Efficiency Score = Accuracy / Avg Response Time (higher is better)\n"
    
    md += "\n---\n\n## Key Findings\n\n"
    
    # Sort models by accuracy
    sorted_by_acc = sorted(all_results.items(), key=lambda x: x[1]["best_accuracy"], reverse=True)
    sorted_by_speed = sorted(all_results.items(), key=lambda x: x[1]["best_avg_time"])
    
    md += "### Accuracy Ranking\n\n"
    for i, (model, stats) in enumerate(sorted_by_acc, 1):
        md += f"{i}. **{model}**: {stats['best_accuracy']:.2f}%\n"
    
    md += "\n### Speed Ranking\n\n"
    for i, (model, stats) in enumerate(sorted_by_speed, 1):
        md += f"{i}. **{model}**: {stats['best_avg_time']:.3f}s average\n"
    
    md += "\n---\n\n## Recommendations\n\n"
    
    md += f"""
### For Production Use

1. **Best Overall**: {best_accuracy[0]}
   - Highest accuracy: {best_accuracy[1]['best_accuracy']:.2f}%
   - Optimal workers: {best_accuracy[1]['best_workers']}

2. **Best for Speed**: {fastest[0]}
   - Fastest response: {fastest[1]['best_avg_time']:.3f}s
   - Good for real-time applications

3. **Best for Throughput**: {highest_throughput[0]}
   - Highest throughput: {highest_throughput[1]['best_throughput']:.2f} req/s
   - Best for high-volume processing

### Parallel Processing Insights

"""
    
    for model_name, stats in all_results.items():
        md += f"- **{model_name}**: Optimal at {stats['best_workers']} workers ({stats['best_throughput']:.2f} req/s)\n"
    
    md += "\n---\n\n## Conclusion\n\n"
    md += f"Tested {len(MODELS)} models with {len(WORKER_CONFIGS)} different parallel configurations. "
    md += f"The {best_accuracy[0]} model achieved the highest accuracy ({best_accuracy[1]['best_accuracy']:.2f}%), "
    md += f"while {fastest[0]} was the fastest ({fastest[1]['best_avg_time']:.3f}s average response time).\n"
    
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
        
        for model_info in MODELS:
            model_name = model_info["name"]
            print(f"\n{'#'*80}")
            print(f"# Testing Model: {model_name} ({model_info['size']})")
            print(f"{'#'*80}")
            
            model_results = {
                "by_workers": {},
                "best_accuracy": 0,
                "best_avg_time": float('inf'),
                "best_throughput": 0,
                "best_workers": 1,
                "best_min_time": float('inf'),
                "best_max_time": 0,
                "best_median_time": 0,
                "best_std_dev": 0,
                "best_short_acc": 0,
                "best_medium_acc": 0,
                "best_long_acc": 0
            }
            
            for workers in WORKER_CONFIGS:
                results, total_time, stats = run_benchmark(test_cases, model_name, workers)
                
                model_results["by_workers"][f"{workers}w"] = stats
                
                # Track best performance
                if stats["accuracy"] > model_results["best_accuracy"]:
                    model_results["best_accuracy"] = stats["accuracy"]
                
                if stats["avg_time"] < model_results["best_avg_time"]:
                    model_results["best_avg_time"] = stats["avg_time"]
                    model_results["best_min_time"] = stats["min_time"]
                    model_results["best_max_time"] = stats["max_time"]
                    model_results["best_median_time"] = stats["median_time"]
                    model_results["best_std_dev"] = stats["std_dev"]
                
                if stats["throughput"] > model_results["best_throughput"]:
                    model_results["best_throughput"] = stats["throughput"]
                    model_results["best_workers"] = workers
                
                # Track best accuracy by length
                if stats["short_accuracy"] > model_results["best_short_acc"]:
                    model_results["best_short_acc"] = stats["short_accuracy"]
                if stats["medium_accuracy"] > model_results["best_medium_acc"]:
                    model_results["best_medium_acc"] = stats["medium_accuracy"]
                if stats["long_accuracy"] > model_results["best_long_acc"]:
                    model_results["best_long_acc"] = stats["long_accuracy"]
            
            all_results[model_name] = model_results
        
        # Generate markdown report
        print("\n\nGenerating markdown report...")
        markdown_report = generate_markdown_report(all_results, len(test_cases))
        
        # Save report
        report_file = f"ALL_MODELS_BENCHMARK_REPORT.md"
        with open(report_file, 'w') as f:
            f.write(markdown_report)
        
        print(f"\n✅ Report saved to: {report_file}")
        
        # Also save raw JSON
        json_file = f"all_models_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(json_file, 'w') as f:
            json.dump(all_results, f, indent=2)
        
        print(f"✅ Raw data saved to: {json_file}")
        
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
