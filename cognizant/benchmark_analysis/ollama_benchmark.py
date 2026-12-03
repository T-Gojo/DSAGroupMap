#!/usr/bin/env python3
"""
Ollama Model Benchmarking Script
Tests the Qwen3:0.6b model with a classifier prompt
"""

import requests
import time
import json
from typing import List, Dict, Tuple
from datetime import datetime

# Ollama API endpoint
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen3:0.6b"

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

# Test cases: (input_text, expected_response)
TEST_CASES = [
    ("What is the capital of France?", "YES"),
    ("Okay", "NO"),
    ("Can you explain how RAG works?", "YES"),
    ("Hmm", "NO"),
    ("Tell me about machine learning", "YES"),
    ("I see", "NO"),
    ("How do I install Python?", "YES"),
    ("Got it", "NO"),
    ("What's the difference between FastAPI and Flask?", "YES"),
    ("Uh-huh", "NO"),
    ("Why is the sky blue?", "YES"),
    ("Right", "NO"),
    ("Could you help me debug this code?", "YES"),
    ("Thanks", "NO"),
    ("What are the best practices for prompt engineering?", "YES"),
    ("Yeah", "NO"),
    ("Explain vector databases", "YES"),
    ("Alright", "NO"),
    ("How does attention mechanism work in transformers?", "YES"),
    ("Cool", "NO"),
]


def call_ollama(prompt: str) -> Tuple[str, float]:
    """
    Call Ollama API with the given prompt
    Returns: (response_text, response_time_seconds)
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "think": False,  # Disable thinking mode for faster responses
        "options": {
            "temperature": 0.0,  # Zero temperature for deterministic output
        }
    }
    
    start_time = time.time()
    
    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=30)
        response.raise_for_status()
        
        end_time = time.time()
        response_time = end_time - start_time
        
        result = response.json()
        response_text = result.get("response", "").strip()
        
        return response_text, response_time
    
    except requests.exceptions.RequestException as e:
        end_time = time.time()
        response_time = end_time - start_time
        return f"ERROR: {str(e)}", response_time


def extract_yes_no(response: str) -> str:
    """Extract YES or NO from the response"""
    response_upper = response.upper().strip()
    
    # Check for YES or NO in the response
    if "YES" in response_upper and "NO" not in response_upper:
        return "YES"
    elif "NO" in response_upper and "YES" not in response_upper:
        return "NO"
    elif response_upper.startswith("YES"):
        return "YES"
    elif response_upper.startswith("NO"):
        return "NO"
    else:
        return response_upper[:10]  # Return first 10 chars if unclear


def run_benchmark() -> List[Dict]:
    """Run benchmark tests and collect results"""
    results = []
    
    print(f"{'='*80}")
    print(f"Ollama Model Benchmark - {MODEL_NAME}")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*80}\n")
    
    for idx, (test_input, expected) in enumerate(TEST_CASES, 1):
        print(f"Test {idx}/20: ", end="", flush=True)
        
        # Create the full prompt
        full_prompt = CLASSIFIER_PROMPT.format(user_input=test_input)
        
        # Call the model
        response, response_time = call_ollama(full_prompt)
        
        # Extract YES/NO
        extracted = extract_yes_no(response)
        
        # Check if correct
        is_correct = extracted == expected
        
        # Store result
        result = {
            "test_number": idx,
            "input": test_input,
            "expected": expected,
            "raw_response": response,
            "extracted": extracted,
            "correct": is_correct,
            "response_time": response_time
        }
        results.append(result)
        
        # Print result
        status = "✓" if is_correct else "✗"
        print(f"{status} ({response_time:.2f}s) - Input: '{test_input[:40]}...'")
        print(f"   Expected: {expected}, Got: {extracted}")
        if not is_correct:
            print(f"   Raw response: {response[:100]}")
        print()
    
    return results


def analyze_results(results: List[Dict]):
    """Analyze and display benchmark results"""
    total_tests = len(results)
    correct_count = sum(1 for r in results if r["correct"])
    accuracy = (correct_count / total_tests) * 100
    
    response_times = [r["response_time"] for r in results]
    avg_time = sum(response_times) / len(response_times)
    min_time = min(response_times)
    max_time = max(response_times)
    total_time = sum(response_times)
    
    print(f"\n{'='*80}")
    print(f"BENCHMARK RESULTS")
    print(f"{'='*80}\n")
    
    print(f"Model: {MODEL_NAME}")
    print(f"Total Tests: {total_tests}")
    print(f"Correct: {correct_count}")
    print(f"Incorrect: {total_tests - correct_count}")
    print(f"Accuracy: {accuracy:.1f}%\n")
    
    print(f"PERFORMANCE METRICS:")
    print(f"  Average Response Time: {avg_time:.3f}s")
    print(f"  Minimum Response Time: {min_time:.3f}s")
    print(f"  Maximum Response Time: {max_time:.3f}s")
    print(f"  Total Time: {total_time:.2f}s\n")
    
    # Show incorrect predictions
    incorrect = [r for r in results if not r["correct"]]
    if incorrect:
        print(f"INCORRECT PREDICTIONS ({len(incorrect)}):")
        for r in incorrect:
            print(f"  Test {r['test_number']}: '{r['input']}'")
            print(f"    Expected: {r['expected']}, Got: {r['extracted']}")
            print(f"    Raw: {r['raw_response'][:80]}...")
            print()
    
    # Performance chart
    print(f"RESPONSE TIME DISTRIBUTION:")
    print(f"{'Test':<6} {'Time (s)':<10} {'Bar'}")
    print(f"{'-'*50}")
    for r in results:
        bar_length = int(r['response_time'] * 10)
        bar = '█' * bar_length
        status = '✓' if r['correct'] else '✗'
        print(f"{r['test_number']:<6} {r['response_time']:<10.3f} {bar} {status}")
    
    print(f"\n{'='*80}\n")
    
    # Save results to JSON
    output_file = f"benchmark_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(output_file, 'w') as f:
        json.dump({
            "model": MODEL_NAME,
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_tests": total_tests,
                "correct": correct_count,
                "accuracy": accuracy,
                "avg_response_time": avg_time,
                "min_response_time": min_time,
                "max_response_time": max_time,
                "total_time": total_time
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
        
        # Run benchmark
        results = run_benchmark()
        
        # Analyze results
        analyze_results(results)
        
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to Ollama. Make sure Ollama is running.")
        print("Start Ollama with: ollama serve")
    except Exception as e:
        print(f"ERROR: {str(e)}")


if __name__ == "__main__":
    main()
