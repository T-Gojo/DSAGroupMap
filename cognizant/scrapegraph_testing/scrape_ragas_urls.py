"""
Scrape Ragas evaluation data from multiple URLs
Using qwen3:0.6b model for fast extraction
"""
import json
import time
from scrapegraphai.graphs import SmartScraperGraph

# URLs to scrape
urls = [
    "https://langfuse.com/guides/cookbook/evaluation_of_rag_with_ragas",
    "https://github.com/vibrantlabsai/ragas",
    "https://docs.ragas.io/en/latest/getstarted/evals/",
    "https://docs.ragas.io/en/stable/getstarted/rag_eval/",
    "https://arxiv.org/abs/2309.15217"
]

# Configuration with qwen3:0.6b for speed
graph_config = {
    "llm": {
        "model": "ollama/qwen3:0.6b",
        "temperature": 0,
        "model_tokens": 4096,
    },
    "verbose": True,
    "headless": True,
}

# Prompt for extraction
prompt = """
Extract the following information from this page:
1. Main topic or title
2. Key concepts or features mentioned
3. Important technical details
4. Code examples or usage patterns (if any)
5. Main purpose or use case

Provide a clear summary of the content.
"""

print("=" * 80)
print("🕷️  Scraping Ragas Evaluation URLs")
print("=" * 80)
print(f"Model: qwen3:0.6b")
print(f"Total URLs: {len(urls)}\n")

all_results = []
start_total = time.time()

for i, url in enumerate(urls, 1):
    print(f"\n{'=' * 80}")
    print(f"[{i}/{len(urls)}] Scraping: {url}")
    print(f"{'=' * 80}\n")
    
    try:
        start_time = time.time()
        
        scraper = SmartScraperGraph(
            prompt=prompt,
            source=url,
            config=graph_config,
        )
        
        result = scraper.run()
        execution_time = time.time() - start_time
        
        result_data = {
            "url": url,
            "success": True,
            "execution_time": execution_time,
            "data": result,
            "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        all_results.append(result_data)
        
        print(f"✓ SUCCESS - Time: {execution_time:.2f}s")
        print(f"\n📊 Extracted Data:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
        
    except Exception as e:
        result_data = {
            "url": url,
            "success": False,
            "error": str(e),
            "execution_time": time.time() - start_time,
            "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        all_results.append(result_data)
        print(f"✗ FAILED - Error: {str(e)}")

total_time = time.time() - start_total

# Print summary
print("\n" + "=" * 80)
print("📈 SCRAPING SUMMARY")
print("=" * 80)

successful = sum(1 for r in all_results if r["success"])
print(f"\nTotal URLs: {len(urls)}")
print(f"Successful: {successful}/{len(urls)}")
print(f"Failed: {len(urls) - successful}/{len(urls)}")
print(f"Total Time: {total_time:.2f}s")
print(f"Average Time: {total_time/len(urls):.2f}s per URL")

# Save results to JSON
json_file = f"scrapegraph_testing/ragas_scraping_results_{int(time.time())}.json"
with open(json_file, 'w') as f:
    json.dump({
        "metadata": {
            "model": "qwen3:0.6b",
            "total_urls": len(urls),
            "successful": successful,
            "failed": len(urls) - successful,
            "total_time": total_time,
            "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S")
        },
        "results": all_results
    }, f, indent=2, ensure_ascii=False, default=str)

print(f"\n💾 JSON results saved to: {json_file}")

# Create markdown document
md_file = "scrapegraph_testing/RAGAS_EVALUATION_DATA.md"
with open(md_file, 'w') as f:
    f.write("# Ragas Data Evaluation - Scraped Information\n\n")
    f.write(f"**Scraped on:** {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write(f"**Model used:** qwen3:0.6b\n")
    f.write(f"**Total URLs:** {len(urls)}\n")
    f.write(f"**Success rate:** {successful}/{len(urls)}\n")
    f.write(f"**Total time:** {total_time:.2f}s\n\n")
    f.write("---\n\n")
    
    for i, result in enumerate(all_results, 1):
        f.write(f"## {i}. {result['url']}\n\n")
        
        if result['success']:
            f.write(f"**Status:** ✅ Success\n")
            f.write(f"**Execution time:** {result['execution_time']:.2f}s\n\n")
            f.write("### Extracted Data\n\n")
            
            # Write the extracted data
            data = result['data']
            if isinstance(data, dict):
                for key, value in data.items():
                    f.write(f"**{key.replace('_', ' ').title()}:**\n")
                    if isinstance(value, list):
                        for item in value:
                            f.write(f"- {item}\n")
                    else:
                        f.write(f"{value}\n")
                    f.write("\n")
            else:
                f.write(f"{data}\n\n")
        else:
            f.write(f"**Status:** ❌ Failed\n")
            f.write(f"**Error:** {result.get('error', 'Unknown error')}\n\n")
        
        f.write("---\n\n")

print(f"📄 Markdown document saved to: {md_file}")
print("=" * 80)
