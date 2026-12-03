#!/usr/bin/env python3
"""
Analyze and visualize benchmark results
"""

import json
import sys
from collections import Counter

def load_results(filename):
    """Load benchmark results from JSON file"""
    with open(filename, 'r') as f:
        return json.load(f)

def print_detailed_analysis(data):
    """Print detailed analysis of benchmark results"""
    results = data['results']
    summary = data['summary']
    
    print(f"\n{'='*80}")
    print(f"DETAILED BENCHMARK ANALYSIS")
    print(f"{'='*80}\n")
    
    # Confusion matrix
    true_positives = sum(1 for r in results if r['expected'] == 'YES' and r['extracted'] == 'YES')
    false_positives = sum(1 for r in results if r['expected'] == 'NO' and r['extracted'] == 'YES')
    true_negatives = sum(1 for r in results if r['expected'] == 'NO' and r['extracted'] == 'NO')
    false_negatives = sum(1 for r in results if r['expected'] == 'YES' and r['extracted'] == 'NO')
    
    print("CONFUSION MATRIX:")
    print(f"                  Predicted YES    Predicted NO")
    print(f"Actual YES        {true_positives:>6}          {false_negatives:>6}")
    print(f"Actual NO         {false_positives:>6}          {true_negatives:>6}")
    print()
    
    # Precision, Recall, F1
    precision = true_positives / (true_positives + false_positives) if (true_positives + false_positives) > 0 else 0
    recall = true_positives / (true_positives + false_negatives) if (true_positives + false_negatives) > 0 else 0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    print(f"CLASSIFICATION METRICS:")
    print(f"  Precision: {precision:.3f}")
    print(f"  Recall: {recall:.3f}")
    print(f"  F1 Score: {f1:.3f}")
    print()
    
    # Error analysis
    print("ERROR ANALYSIS:")
    
    # False positives (said YES when should be NO)
    false_pos = [r for r in results if r['expected'] == 'NO' and r['extracted'] == 'YES']
    if false_pos:
        print(f"\nFalse Positives ({len(false_pos)}): Model said YES but should be NO")
        print("Common patterns:")
        fp_inputs = [r['input'][:50] for r in false_pos[:10]]
        for inp in fp_inputs:
            print(f"  - '{inp}...'")
    
    # False negatives (said NO when should be YES)
    false_neg = [r for r in results if r['expected'] == 'YES' and r['extracted'] == 'NO']
    if false_neg:
        print(f"\nFalse Negatives ({len(false_neg)}): Model said NO but should be YES")
        print("Common patterns:")
        fn_inputs = [r['input'][:50] for r in false_neg[:10]]
        for inp in fn_inputs:
            print(f"  - '{inp}...'")
    
    # Response time analysis
    print(f"\n{'='*80}")
    print("RESPONSE TIME ANALYSIS:")
    print(f"{'='*80}\n")
    
    # Group by input length
    short = [r for r in results if r['input_length'] < 50]
    medium = [r for r in results if 50 <= r['input_length'] < 200]
    long = [r for r in results if r['input_length'] >= 200]
    
    if short:
        avg_short = sum(r['response_time'] for r in short) / len(short)
        print(f"Short inputs (<50 chars): {avg_short:.3f}s average")
    if medium:
        avg_medium = sum(r['response_time'] for r in medium) / len(medium)
        print(f"Medium inputs (50-200 chars): {avg_medium:.3f}s average")
    if long:
        avg_long = sum(r['response_time'] for r in long) / len(long)
        print(f"Long inputs (>200 chars): {avg_long:.3f}s average")
    
    # Slowest requests
    slowest = sorted(results, key=lambda x: x['response_time'], reverse=True)[:5]
    print(f"\nSlowest 5 requests:")
    for r in slowest:
        print(f"  {r['response_time']:.3f}s - '{r['input'][:60]}...'")
    
    # Fastest requests
    fastest = sorted(results, key=lambda x: x['response_time'])[:5]
    print(f"\nFastest 5 requests:")
    for r in fastest:
        print(f"  {r['response_time']:.3f}s - '{r['input'][:60]}...'")
    
    print(f"\n{'='*80}\n")

def main():
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        # Find the most recent benchmark file
        import glob
        files = glob.glob('benchmark_results_parallel_*.json')
        if not files:
            print("No benchmark results found!")
            return
        filename = max(files)
    
    print(f"Analyzing: {filename}")
    data = load_results(filename)
    print_detailed_analysis(data)

if __name__ == "__main__":
    main()
