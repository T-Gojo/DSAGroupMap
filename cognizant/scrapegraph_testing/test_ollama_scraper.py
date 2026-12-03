"""
Test ScrapeGraphAI with local Ollama models
"""
import json
import time
from scrapegraphai.graphs import SmartScraperGraph

# Test configuration with different Ollama models
models_to_test = [
    "ollama/qwen3:4b-instruct",
    "ollama/qwen3:1.7b",
    "ollama/qwen3:0.6b"
]

# Target website for scraping
test_url = "https://scrapegraphai.com/"
prompt = "Extract the company description, founders information (names and roles), and social media links."

results = {}

print("=" * 80)
print("ScrapeGraphAI - Ollama Model Testing")
print("=" * 80)
print(f"\nTarget URL: {test_url}")
print(f"Prompt: {prompt}\n")

for model in models_to_test:
    print(f"\n{'=' * 80}")
    print(f"Testing Model: {model}")
    print(f"{'=' * 80}\n")
    
    # Configure the scraper
    graph_config = {
        "llm": {
            "model": model,
            "temperature": 0,
            "model_tokens": 4096,
        },
        "verbose": True,
        "headless": True,  # Run in headless mode for automation
    }
    
    try:
        # Start timing
        start_time = time.time()
        
        # Create and run the scraper
        smart_scraper_graph = SmartScraperGraph(
            prompt=prompt,
            source=test_url,
            config=graph_config,
        )
        
        result = smart_scraper_graph.run()
        
        # Calculate execution time
        execution_time = time.time() - start_time
        
        # Get execution info
        exec_info = smart_scraper_graph.get_execution_info()
        
        # Store results
        results[model] = {
            "success": True,
            "execution_time": execution_time,
            "data": result,
            "exec_info": exec_info
        }
        
        print(f"\n✓ SUCCESS - Execution Time: {execution_time:.2f}s")
        print(f"\nExtracted Data:")
        print(json.dumps(result, indent=2))
        
    except Exception as e:
        results[model] = {
            "success": False,
            "error": str(e),
            "execution_time": time.time() - start_time
        }
        print(f"\n✗ FAILED - Error: {str(e)}")

# Print summary statistics
print("\n" + "=" * 80)
print("SUMMARY STATISTICS")
print("=" * 80)

for model, result in results.items():
    print(f"\nModel: {model}")
    if result["success"]:
        print(f"  Status: ✓ SUCCESS")
        print(f"  Execution Time: {result['execution_time']:.2f}s")
        if "data" in result and result["data"]:
            print(f"  Data Fields: {list(result['data'].keys())}")
    else:
        print(f"  Status: ✗ FAILED")
        print(f"  Error: {result['error']}")

# Save results to file
output_file = f"scrapegraph_testing/scraping_results_{int(time.time())}.json"
with open(output_file, 'w') as f:
    json.dump(results, f, indent=2, default=str)

print(f"\n\nResults saved to: {output_file}")
print("=" * 80)
