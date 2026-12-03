"""
Test DeepSeek-R1 with thinking disabled + parallel fetching
Compare: Sequential vs Parallel, Thinking vs No-Thinking
"""
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from scrapegraphai.graphs import SmartScraperGraph

# URLs to scrape
urls = [
    "https://langfuse.com/guides/cookbook/evaluation_of_rag_with_ragas",
    "https://github.com/vibrantlabsai/ragas",
    "https://docs.ragas.io/en/latest/getstarted/evals/",
    "https://docs.ragas.io/en/stable/getstarted/rag_eval/",
    "https://arxiv.org/abs/2309.15217"
]

prompt = """
Extract comprehensive information from this page:
1. Main topic and description
2. Key features and concepts
3. Technical details
4. Code examples if any
5. Use cases
"""

def scrape_url(url, config, test_name):
    """Scrape a single URL"""
    try:
        start = time.time()
        scraper = SmartScraperGraph(
            prompt=prompt,
            source=url,
            config=config,
        )
        result = scraper.run()
        elapsed = time.time() - start
        
        word_count = len(json.dumps(result, ensure_ascii=False).split())
        
        return {
            "url": url,
            "test": test_name,
            "success": True,
            "time": elapsed,
            "words": word_count,
            "data": result
        }
    except Exception as e:
        return {
            "url": url,
            "test": test_name,
            "success": False,
            "error": str(e),
            "time": time.time() - start
        }

def run_sequential(urls, config, test_name):
    """Run scraping sequentially"""
    print(f"\n{'=' * 80}")
    print(f"Running: {test_name} (Sequential)")
    print(f"{'=' * 80}\n")
    
    start_total = time.time()
    results = []
    
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] Scraping: {url[:50]}...")
        result = scrape_url(url, config, test_name)
        results.append(result)
        if result['success']:
            print(f"  ✓ {result['time']:.2f}s - {result['words']} words")
        else:
            print(f"  ✗ Failed: {result.get('error', 'Unknown')[:50]}")
    
    total_time = time.time() - start_total
    return results, total_time

def run_parallel(urls, config, test_name, max_workers=3):
    """Run scraping in parallel"""
    print(f"\n{'=' * 80}")
    print(f"Running: {test_name} (Parallel - {max_workers} workers)")
    print(f"{'=' * 80}\n")
    
    start_total = time.time()
    results = []
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_url = {
            executor.submit(scrape_url, url, config, test_name): url 
            for url in urls
        }
        
        for i, future in enumerate(as_completed(future_to_url), 1):
            url = future_to_url[future]
            result = future.result()
            results.append(result)
            
            print(f"[{i}/{len(urls)}] Completed: {url[:50]}...")
            if result['success']:
                print(f"  ✓ {result['time']:.2f}s - {result['words']} words")
            else:
                print(f"  ✗ Failed: {result.get('error', 'Unknown')[:50]}")
    
    total_time = time.time() - start_total
    return results, total_time

# Test configurations
tests = [
    {
        "name": "DeepSeek-R1 1.5B - WITH Thinking (Sequential)",
        "model": "deepseek-r1:1.5b",
        "thinking": True,
        "parallel": False,
        "config_extra": {}
    },
    {
        "name": "DeepSeek-R1 1.5B - NO Thinking (Sequential)",
        "model": "deepseek-r1:1.5b",
        "thinking": False,
        "parallel": False,
        "config_extra": {"num_ctx": 8192}  # Disable thinking by limiting context
    },
    {
        "name": "DeepSeek-R1 1.5B - NO Thinking (Parallel 3x)",
        "model": "deepseek-r1:1.5b",
        "thinking": False,
        "parallel": True,
        "config_extra": {"num_ctx": 8192}
    },
    {
        "name": "Qwen3 1.7B - Baseline (Sequential)",
        "model": "qwen3:1.7b",
        "thinking": False,
        "parallel": False,
        "config_extra": {}
    },
    {
        "name": "Qwen3 1.7B - Baseline (Parallel 3x)",
        "model": "qwen3:1.7b",
        "thinking": False,
        "parallel": True,
        "config_extra": {}
    }
]

print("=" * 80)
print("🚀 PARALLEL + NO-THINKING PERFORMANCE TEST")
print("=" * 80)
print(f"URLs to scrape: {len(urls)}")
print(f"Tests to run: {len(tests)}")

# Check if deepseek model is available
import subprocess
check = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
has_deepseek = 'deepseek-r1' in check.stdout

if not has_deepseek:
    print("\n⚠️  DeepSeek-R1 model not found!")
    print("Installing deepseek-r1:1.5b...")
    install = subprocess.run(['ollama', 'pull', 'deepseek-r1:1.5b'], 
                           capture_output=True, text=True)
    if install.returncode != 0:
        print("❌ Failed to install model")
        print("Please run manually: ollama pull deepseek-r1:1.5b")
        exit(1)
    print("✓ Model installed successfully")

all_results = {}

for test in tests:
    # Skip deepseek tests if not available
    if 'deepseek' in test['model'].lower() and not has_deepseek:
        print(f"\n⚠️  Skipping {test['name']} - model not available")
        continue
    
    # Build config
    config = {
        "llm": {
            "model": f"ollama/{test['model']}",
            "temperature": 0,
            "model_tokens": 8192,
            **test['config_extra']
        },
        "verbose": False,  # Less verbose for cleaner output
        "headless": True,
    }
    
    # Add thinking control for deepseek
    if 'deepseek' in test['model'].lower():
        if not test['thinking']:
            # Disable thinking by setting specific parameters
            config['llm']['options'] = {
                'num_predict': 2048,  # Limit output to prevent thinking
                'stop': ['<think>', '<thinking>']  # Stop at thinking tokens
            }
    
    try:
        if test['parallel']:
            results, total_time = run_parallel(urls, config, test['name'], max_workers=3)
        else:
            results, total_time = run_sequential(urls, config, test['name'])
        
        successful = sum(1 for r in results if r['success'])
        total_words = sum(r.get('words', 0) for r in results if r['success'])
        avg_time = total_time / len(urls)
        
        all_results[test['name']] = {
            "model": test['model'],
            "thinking": test['thinking'],
            "parallel": test['parallel'],
            "total_time": total_time,
            "avg_time": avg_time,
            "successful": successful,
            "total_words": total_words,
            "results": results
        }
        
        print(f"\n✓ Completed: {total_time:.2f}s total, {avg_time:.2f}s avg")
        print(f"  Success: {successful}/{len(urls)}, Words: {total_words}")
        
    except Exception as e:
        print(f"\n✗ Test failed: {str(e)}")
        all_results[test['name']] = {
            "error": str(e)
        }

# Print comparison summary
print("\n" + "=" * 80)
print("📊 PERFORMANCE COMPARISON")
print("=" * 80)

comparison_data = []
for name, data in all_results.items():
    if 'error' not in data:
        comparison_data.append({
            "name": name,
            "total_time": data['total_time'],
            "avg_time": data['avg_time'],
            "words": data['total_words'],
            "success": data['successful']
        })

# Sort by total time
comparison_data.sort(key=lambda x: x['total_time'])

print(f"\n{'Rank':<5} {'Test Name':<50} {'Total':<10} {'Avg':<10} {'Words':<8}")
print("-" * 90)

for i, item in enumerate(comparison_data, 1):
    rank_emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
    print(f"{rank_emoji:<5} {item['name'][:48]:<50} {item['total_time']:>6.1f}s   "
          f"{item['avg_time']:>6.1f}s   {item['words']:>6}")

# Calculate speedups
if len(comparison_data) >= 2:
    baseline = next((x for x in comparison_data if 'Baseline (Sequential)' in x['name']), None)
    if baseline:
        print(f"\n{'Speedup Analysis (vs Baseline Sequential):'}")
        print("-" * 90)
        for item in comparison_data:
            if item != baseline:
                speedup = baseline['total_time'] / item['total_time']
                speedup_str = f"{speedup:.2f}x" if speedup > 1 else f"{1/speedup:.2f}x slower"
                print(f"  {item['name'][:60]:<62} {speedup_str}")

# Save results
output_file = f"scrapegraph_testing/parallel_thinking_test_{int(time.time())}.json"
with open(output_file, 'w') as f:
    json.dump(all_results, f, indent=2, ensure_ascii=False, default=str)

print(f"\n💾 Results saved to: {output_file}")
print("=" * 80)
