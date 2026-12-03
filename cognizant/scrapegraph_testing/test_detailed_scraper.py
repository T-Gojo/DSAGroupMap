"""
Detailed test of ScrapeGraphAI with Ollama models
Testing on a simpler website for better extraction
"""
import json
import time
from scrapegraphai.graphs import SmartScraperGraph

# Test with the fastest model for demonstration
model = "ollama/qwen3:1.7b"

# Test different websites
test_cases = [
    {
        "name": "Wikipedia - Python",
        "url": "https://en.wikipedia.org/wiki/Python_(programming_language)",
        "prompt": "Extract the programming language name, year created, creator, and main features."
    },
    {
        "name": "GitHub - About",
        "url": "https://github.com/about",
        "prompt": "Extract information about what GitHub is and its main features."
    },
    {
        "name": "Example.com",
        "url": "https://example.com",
        "prompt": "Extract all text content from the page."
    }
]

print("=" * 80)
print(f"ScrapeGraphAI - Detailed Testing with {model}")
print("=" * 80)

all_results = []

for i, test_case in enumerate(test_cases, 1):
    print(f"\n{'=' * 80}")
    print(f"Test Case {i}/{len(test_cases)}: {test_case['name']}")
    print(f"{'=' * 80}")
    print(f"URL: {test_case['url']}")
    print(f"Prompt: {test_case['prompt']}\n")
    
    graph_config = {
        "llm": {
            "model": model,
            "temperature": 0,
            "model_tokens": 4096,
        },
        "verbose": False,  # Less verbose for cleaner output
        "headless": True,
    }
    
    try:
        start_time = time.time()
        
        smart_scraper_graph = SmartScraperGraph(
            prompt=test_case['prompt'],
            source=test_case['url'],
            config=graph_config,
        )
        
        result = smart_scraper_graph.run()
        execution_time = time.time() - start_time
        
        test_result = {
            "test_name": test_case['name'],
            "url": test_case['url'],
            "prompt": test_case['prompt'],
            "success": True,
            "execution_time": execution_time,
            "data": result
        }
        
        all_results.append(test_result)
        
        print(f"✓ SUCCESS - Execution Time: {execution_time:.2f}s")
        print(f"\n📊 Extracted Data:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        
    except Exception as e:
        test_result = {
            "test_name": test_case['name'],
            "url": test_case['url'],
            "prompt": test_case['prompt'],
            "success": False,
            "error": str(e),
            "execution_time": time.time() - start_time
        }
        all_results.append(test_result)
        print(f"✗ FAILED - Error: {str(e)}")

# Print final summary
print("\n" + "=" * 80)
print("📈 FINAL STATISTICS")
print("=" * 80)

successful = sum(1 for r in all_results if r["success"])
total_time = sum(r["execution_time"] for r in all_results)
avg_time = total_time / len(all_results) if all_results else 0

print(f"\nModel: {model}")
print(f"Total Tests: {len(all_results)}")
print(f"Successful: {successful}/{len(all_results)}")
print(f"Total Execution Time: {total_time:.2f}s")
print(f"Average Time per Test: {avg_time:.2f}s")

print("\n📋 Individual Results:")
for result in all_results:
    status = "✓" if result["success"] else "✗"
    print(f"  {status} {result['test_name']}: {result['execution_time']:.2f}s")

# Save results
output_file = f"scrapegraph_testing/detailed_results_{int(time.time())}.json"
with open(output_file, 'w') as f:
    json.dump(all_results, f, indent=2, ensure_ascii=False, default=str)

print(f"\n💾 Results saved to: {output_file}")
print("=" * 80)
