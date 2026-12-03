"""
Quick demo of ScrapeGraphAI with Ollama
"""
import json
import time
from scrapegraphai.graphs import SmartScraperGraph

print("=" * 80)
print("🕷️  ScrapeGraphAI + Ollama Demo")
print("=" * 80)

# Configuration
model = "ollama/qwen3:0.6b"  # Fastest model
test_url = "https://example.com"
prompt = "Extract all the text content from this webpage."

print(f"\n📋 Configuration:")
print(f"   Model: {model}")
print(f"   URL: {test_url}")
print(f"   Prompt: {prompt}")

graph_config = {
    "llm": {
        "model": model,
        "temperature": 0,
        "model_tokens": 4096,
    },
    "verbose": True,
    "headless": True,
}

print(f"\n🚀 Starting scraping process...\n")

start_time = time.time()

smart_scraper_graph = SmartScraperGraph(
    prompt=prompt,
    source=test_url,
    config=graph_config,
)

result = smart_scraper_graph.run()
execution_time = time.time() - start_time

print(f"\n{'=' * 80}")
print(f"✅ SCRAPING COMPLETED")
print(f"{'=' * 80}")
print(f"\n⏱️  Execution Time: {execution_time:.2f} seconds")
print(f"\n📊 Extracted Data:")
print(json.dumps(result, indent=2, ensure_ascii=False))

# Save to file
output_file = f"scrapegraph_testing/demo_result_{int(time.time())}.json"
with open(output_file, 'w') as f:
    json.dump({
        "model": model,
        "url": test_url,
        "prompt": prompt,
        "execution_time": execution_time,
        "data": result
    }, f, indent=2, ensure_ascii=False)

print(f"\n💾 Results saved to: {output_file}")
print("=" * 80)
