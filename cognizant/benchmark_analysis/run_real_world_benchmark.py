#!/usr/bin/env python3
"""
Run benchmark with real-world test cases extracted from Gemini Live conversations
"""

import json
import subprocess
import sys

def main():
    print("="*80)
    print("REAL-WORLD TEST CASES BENCHMARK")
    print("="*80)
    print()
    
    # Load real-world test cases
    with open('test_cases_real_world.json', 'r') as f:
        real_world_cases = json.load(f)
    
    print(f"Loaded {len(real_world_cases)} real-world test cases")
    print()
    
    # Show distribution
    questions = [tc for tc in real_world_cases if tc['expected'] == 'YES']
    acknowledgements = [tc for tc in real_world_cases if tc['expected'] == 'NO']
    
    print(f"Distribution:")
    print(f"  Questions (YES): {len(questions)}")
    print(f"  Acknowledgements (NO): {len(acknowledgements)}")
    print()
    
    # Show types
    types = {}
    for tc in real_world_cases:
        t = tc.get('type', 'unknown')
        types[t] = types.get(t, 0) + 1
    
    print(f"Types of inputs:")
    for t, count in sorted(types.items(), key=lambda x: x[1], reverse=True):
        print(f"  {t}: {count}")
    print()
    
    # Backup original test cases
    print("Backing up original test_cases_500.json...")
    try:
        with open('test_cases_500.json', 'r') as f:
            original_cases = json.load(f)
        with open('test_cases_500_backup.json', 'w') as f:
            json.dump(original_cases, f, indent=2)
        print("✓ Backup created: test_cases_500_backup.json")
    except FileNotFoundError:
        print("⚠ No original test_cases_500.json found, skipping backup")
    print()
    
    # Replace with real-world cases
    print("Replacing test cases with real-world data...")
    with open('test_cases_500.json', 'w') as f:
        json.dump(real_world_cases, f, indent=2)
    print("✓ Test cases replaced")
    print()
    
    # Run the parallel benchmark
    print("="*80)
    print("RUNNING PARALLEL BENCHMARK")
    print("="*80)
    print()
    
    try:
        result = subprocess.run(
            ['python3', 'ollama_benchmark_parallel.py'],
            check=True
        )
        
        if result.returncode == 0:
            print()
            print("="*80)
            print("BENCHMARK COMPLETED SUCCESSFULLY")
            print("="*80)
            print()
            print("Next steps:")
            print("  1. View detailed analysis: python3 analyze_benchmark.py")
            print("  2. Check results in: benchmark_results_parallel_*.json")
            print("  3. Restore original test cases if needed:")
            print("     mv test_cases_500_backup.json test_cases_500.json")
    
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Benchmark failed with error code {e.returncode}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n⚠ Benchmark interrupted by user")
        sys.exit(1)

if __name__ == "__main__":
    main()
