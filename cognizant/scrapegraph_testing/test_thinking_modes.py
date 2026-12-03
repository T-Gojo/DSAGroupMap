"""
Test DeepSeek-R1 with thinking enabled vs disabled
Compare quality and speed
"""
import json
import time
from scrapegraphai.graphs import SmartScraperGraph

# Test URLs - using fewer for faster testing
test_urls = [
    "https://docs.ragas.io/en/latest/getstarted/evals/",
    "https://arxiv.org/abs/2309.15217"
]

prompt = """
Extract comprehensive information from this page:
1. Main topic and detailed description
2. Key features and concepts
3. Technical details and architecture
4. Code examples with explanations
5. Use cases and applications
6. Installation or setup information

Provide detailed, well-structured information.
"""

def test_model(model_name, urls, enable_thinking=True, test_name=""):
    """Test a model configuration"""
    print(f"\n{'=' * 80}")
    print(f"Test: {test_name}")
    print(f"Model: {model_name}")
    print(f"Thinking: {'ENABLED' if enable_thinking else 'DISABLED'}")
    print(f"{'=' * 80}\n")
    
    # Build configuration
    config = {
        "llm": {
            "model": f"ollama/{model_name}",
            "temperature": 0,
            "model_tokens": 8192,
        },
        "verbose": True,
        "headless": True,
    }
    
    # For DeepSeek, control thinking mode
    if 'deepseek' in model_name.lower():
        if not enable_thinking:
            # Disable thinking by adding stop tokens and limiting context
            config['llm']['options'] = {
                'num_predict': 4096,  # Limit output
                'stop': ['<think>', '<thinking>', '<|im_start|>think']  # Stop at thinking tokens
            }
            print("⚙️  Thinking disabled via stop tokens and output limits\n")
        else:
            print("🧠 Thinking enabled (default behavior)\n")
    
    results = []
    start_total = time.time()
    
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] Scraping: {url}")
        
        try:
            start = time.time()
            
            scraper = SmartScraperGraph(
                prompt=prompt,
                source=url,
                config=config,
            )
            
            result = scraper.run()
            elapsed = time.time() - start
            
            # Analyze result
            result_str = json.dumps(result, ensure_ascii=False)
            word_count = len(result_str.split())
            char_count = len(result_str)
            has_thinking = '<think>' in result_str or 'thinking' in result_str.lower()[:200]
            
            results.append({
                "url": url,
                "success": True,
                "time": elapsed,
                "words": word_count,
                "chars": char_count,
                "has_thinking_traces": has_thinking,
                "data": result
            })
            
            print(f"  ✓ Time: {elapsed:.2f}s")
            print(f"  📊 Words: {word_count}, Chars: {char_count}")
            print(f"  🧠 Thinking traces: {'Yes' if has_thinking else 'No'}\n")
            
        except Exception as e:
            elapsed = time.time() - start
            results.append({
                "url": url,
                "success": False,
                "time": elapsed,
                "error": str(e)
            })
            print(f"  ✗ Failed: {str(e)[:100]}\n")
    
    total_time = time.time() - start_total
    successful = sum(1 for r in results if r['success'])
    total_words = sum(r.get('words', 0) for r in results if r['success'])
    avg_time = total_time / len(urls) if urls else 0
    
    summary = {
        "test_name": test_name,
        "model": model_name,
        "thinking_enabled": enable_thinking,
        "total_time": total_time,
        "avg_time": avg_time,
        "successful": successful,
        "total": len(urls),
        "total_words": total_words,
        "avg_words": total_words / successful if successful > 0 else 0,
        "results": results
    }
    
    print(f"{'=' * 80}")
    print(f"Summary: {test_name}")
    print(f"  Total Time: {total_time:.2f}s")
    print(f"  Avg Time: {avg_time:.2f}s per URL")
    print(f"  Success: {successful}/{len(urls)}")
    print(f"  Total Words: {total_words}")
    print(f"  Avg Words: {total_words/successful if successful > 0 else 0:.0f} per URL")
    print(f"{'=' * 80}")
    
    return summary

# Run tests
print("=" * 80)
print("🧠 THINKING MODE COMPARISON TEST")
print("=" * 80)
print(f"URLs to test: {len(test_urls)}")
print(f"Tests to run: 4")

all_results = []

# Test 1: DeepSeek WITH thinking
result1 = test_model(
    "deepseek-r1:1.5b",
    test_urls,
    enable_thinking=True,
    test_name="DeepSeek-R1 1.5B WITH Thinking"
)
all_results.append(result1)

# Test 2: DeepSeek WITHOUT thinking
result2 = test_model(
    "deepseek-r1:1.5b",
    test_urls,
    enable_thinking=False,
    test_name="DeepSeek-R1 1.5B NO Thinking"
)
all_results.append(result2)

# Test 3: Qwen3 1.7B (baseline)
result3 = test_model(
    "qwen3:1.7b",
    test_urls,
    enable_thinking=False,  # Qwen doesn't have thinking mode
    test_name="Qwen3 1.7B (Baseline)"
)
all_results.append(result3)

# Test 4: Qwen3 0.6B (fast baseline)
result4 = test_model(
    "qwen3:0.6b",
    test_urls,
    enable_thinking=False,
    test_name="Qwen3 0.6B (Fast Baseline)"
)
all_results.append(result4)

# Comparison Summary
print("\n" + "=" * 80)
print("📊 FINAL COMPARISON")
print("=" * 80)

print(f"\n{'Model':<35} {'Thinking':<10} {'Time':<12} {'Words':<10} {'Speed':<10}")
print("-" * 80)

for r in all_results:
    thinking_str = "Yes" if r['thinking_enabled'] else "No"
    time_str = f"{r['total_time']:.1f}s"
    words_str = f"{r['total_words']}"
    speed_str = f"{r['total_words']/r['total_time']:.1f} w/s"
    
    print(f"{r['test_name']:<35} {thinking_str:<10} {time_str:<12} {words_str:<10} {speed_str:<10}")

# Calculate improvements
print("\n" + "=" * 80)
print("💡 KEY INSIGHTS")
print("=" * 80)

deepseek_with = next((r for r in all_results if 'WITH Thinking' in r['test_name']), None)
deepseek_without = next((r for r in all_results if 'NO Thinking' in r['test_name']), None)
qwen_17 = next((r for r in all_results if '1.7B' in r['test_name']), None)
qwen_06 = next((r for r in all_results if '0.6B' in r['test_name']), None)

if deepseek_with and deepseek_without:
    time_saved = deepseek_with['total_time'] - deepseek_without['total_time']
    speedup = deepseek_with['total_time'] / deepseek_without['total_time']
    word_diff = deepseek_with['total_words'] - deepseek_without['total_words']
    
    print(f"\n🧠 DeepSeek: Thinking vs No-Thinking")
    print(f"  Time saved by disabling thinking: {time_saved:.1f}s ({speedup:.2f}x faster)")
    print(f"  Word difference: {word_diff:+d} words")
    print(f"  Quality trade-off: {'Worth it' if abs(word_diff) < 100 else 'Significant loss'}")

if qwen_17 and deepseek_without:
    time_diff = deepseek_without['total_time'] - qwen_17['total_time']
    word_diff = deepseek_without['total_words'] - qwen_17['total_words']
    
    print(f"\n⚖️  DeepSeek (no thinking) vs Qwen3 1.7B")
    print(f"  Time difference: {time_diff:+.1f}s")
    print(f"  Word difference: {word_diff:+d} words")
    print(f"  Winner: {'DeepSeek' if time_diff < 0 and word_diff >= 0 else 'Qwen3'}")

if qwen_06:
    fastest = min(all_results, key=lambda x: x['total_time'])
    print(f"\n⚡ Fastest Model: {fastest['test_name']}")
    print(f"  Time: {fastest['total_time']:.1f}s")
    print(f"  Words: {fastest['total_words']}")

# Save results
output_file = f"scrapegraph_testing/thinking_comparison_{int(time.time())}.json"
with open(output_file, 'w') as f:
    json.dump(all_results, f, indent=2, ensure_ascii=False, default=str)

print(f"\n💾 Results saved to: {output_file}")
print("=" * 80)
