"""
Test scraping with a thinking model (DeepSeek-R1) vs non-thinking models
Thinking models use extended reasoning for better quality
"""
import json
import time
from scrapegraphai.graphs import SmartScraperGraph

# Test URL - using a simpler one for comparison
test_url = "https://docs.ragas.io/en/latest/getstarted/evals/"

# Detailed prompt
prompt = """
Extract comprehensive information from this page about Ragas evaluation:

1. What is the main purpose of this page?
2. What are the key concepts explained?
3. What metrics are available?
4. How do you use Ragas for evaluation?
5. What are the integration options?
6. Any code examples or usage patterns?

Provide detailed, well-structured information.
"""

models_to_test = [
    {
        "name": "qwen3:0.6b",
        "type": "Non-thinking (Fast)",
        "description": "Standard small model"
    },
    {
        "name": "qwen3:1.7b", 
        "type": "Non-thinking (Balanced)",
        "description": "Standard medium model"
    },
    {
        "name": "deepseek-r1:1.5b",
        "type": "Thinking Model",
        "description": "Extended reasoning model"
    }
]

print("=" * 80)
print("🧠 THINKING vs NON-THINKING MODEL COMPARISON")
print("=" * 80)
print(f"Test URL: {test_url}\n")

results = []

for model_info in models_to_test:
    model_name = model_info["name"]
    print(f"\n{'=' * 80}")
    print(f"Testing: {model_name}")
    print(f"Type: {model_info['type']}")
    print(f"{'=' * 80}\n")
    
    # Check if model exists
    import subprocess
    check = subprocess.run(['ollama', 'list'], capture_output=True, text=True)
    if model_name.split(':')[0] not in check.stdout:
        print(f"⚠️  Model {model_name} not installed. Skipping...")
        print(f"   To install: ollama pull {model_name}")
        results.append({
            "model": model_name,
            "type": model_info['type'],
            "status": "not_installed",
            "message": f"Run: ollama pull {model_name}"
        })
        continue
    
    graph_config = {
        "llm": {
            "model": f"ollama/{model_name}",
            "temperature": 0,
            "model_tokens": 8192,
        },
        "verbose": True,
        "headless": True,
    }
    
    try:
        start_time = time.time()
        
        scraper = SmartScraperGraph(
            prompt=prompt,
            source=test_url,
            config=graph_config,
        )
        
        result = scraper.run()
        execution_time = time.time() - start_time
        
        # Count words in result
        result_str = json.dumps(result, ensure_ascii=False)
        word_count = len(result_str.split())
        
        results.append({
            "model": model_name,
            "type": model_info['type'],
            "status": "success",
            "execution_time": execution_time,
            "word_count": word_count,
            "data": result
        })
        
        print(f"✓ SUCCESS")
        print(f"Time: {execution_time:.2f}s")
        print(f"Words extracted: {word_count}")
        print(f"\nData preview:")
        print(result_str[:300] + "...")
        
    except Exception as e:
        results.append({
            "model": model_name,
            "type": model_info['type'],
            "status": "error",
            "error": str(e)
        })
        print(f"✗ FAILED: {str(e)}")

# Summary
print("\n" + "=" * 80)
print("📊 COMPARISON SUMMARY")
print("=" * 80)

for r in results:
    print(f"\n{r['model']} ({r['type']}):")
    if r['status'] == 'success':
        print(f"  Time: {r['execution_time']:.2f}s")
        print(f"  Words: {r['word_count']}")
        print(f"  Quality: {'⭐' * min(5, r['word_count'] // 100)}")
    elif r['status'] == 'not_installed':
        print(f"  Status: Not installed")
        print(f"  {r['message']}")
    else:
        print(f"  Status: Error - {r.get('error', 'Unknown')}")

# Save results
output_file = f"scrapegraph_testing/thinking_model_comparison_{int(time.time())}.json"
with open(output_file, 'w') as f:
    json.dump(results, f, indent=2, ensure_ascii=False, default=str)

print(f"\n💾 Results saved to: {output_file}")
print("=" * 80)
