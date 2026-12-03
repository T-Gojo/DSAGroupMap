"""
Detailed scraping of Ragas evaluation data
Using qwen3:1.7b for better quality and comprehensive extraction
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

# Configuration with qwen3:1.7b for better quality
graph_config = {
    "llm": {
        "model": "ollama/qwen3:1.7b",
        "temperature": 0,
        "model_tokens": 8192,  # Increased for more content
    },
    "verbose": True,
    "headless": True,
}

# More detailed prompt for comprehensive extraction
prompt = """
Extract comprehensive information from this page. Include:

1. MAIN TOPIC/TITLE: What is this page about?

2. DETAILED DESCRIPTION: Provide a thorough explanation of the content (3-5 paragraphs)

3. KEY FEATURES/CONCEPTS: List all important features, concepts, or components mentioned

4. TECHNICAL DETAILS: 
   - Architecture or system design
   - Technologies used
   - Integration points
   - Configuration options

5. CODE EXAMPLES: Extract any code snippets, commands, or usage examples with explanations

6. METRICS/EVALUATION: Any evaluation metrics, benchmarks, or performance data mentioned

7. USE CASES: Specific use cases, applications, or scenarios described

8. INSTALLATION/SETUP: Any setup instructions, requirements, or getting started information

9. BEST PRACTICES: Tips, recommendations, or best practices mentioned

10. LINKS/RESOURCES: Important links, references, or related resources

Be thorough and extract as much relevant information as possible.
"""

print("=" * 80)
print("🕷️  Detailed Scraping of Ragas Evaluation URLs")
print("=" * 80)
print(f"Model: qwen3:1.7b (Better Quality)")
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
        print(f"\n📊 Extracted Data Preview:")
        # Show first 500 chars of result
        result_str = json.dumps(result, indent=2, ensure_ascii=False)
        print(result_str[:500] + "..." if len(result_str) > 500 else result_str)
        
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
json_file = f"scrapegraph_testing/ragas_detailed_results_{int(time.time())}.json"
with open(json_file, 'w') as f:
    json.dump({
        "metadata": {
            "model": "qwen3:1.7b",
            "total_urls": len(urls),
            "successful": successful,
            "failed": len(urls) - successful,
            "total_time": total_time,
            "scraped_at": time.strftime("%Y-%m-%d %H:%M:%S")
        },
        "results": all_results
    }, f, indent=2, ensure_ascii=False, default=str)

print(f"\n💾 JSON results saved to: {json_file}")

# Create detailed markdown document
md_file = "scrapegraph_testing/RAGAS_DETAILED_DATA.md"
with open(md_file, 'w') as f:
    f.write("# Ragas Data Evaluation - Detailed Extraction\n\n")
    f.write(f"**Scraped on:** {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
    f.write(f"**Model used:** qwen3:1.7b (Better Quality)\n")
    f.write(f"**Total URLs:** {len(urls)}\n")
    f.write(f"**Success rate:** {successful}/{len(urls)}\n")
    f.write(f"**Total time:** {total_time:.2f}s\n\n")
    f.write("---\n\n")
    
    for i, result in enumerate(all_results, 1):
        f.write(f"## {i}. {result['url']}\n\n")
        
        if result['success']:
            f.write(f"**Status:** ✅ Success\n")
            f.write(f"**Execution time:** {result['execution_time']:.2f}s\n\n")
            f.write("### Extracted Information\n\n")
            
            # Write the extracted data
            data = result['data']
            if isinstance(data, dict):
                for key, value in data.items():
                    # Format the key nicely
                    formatted_key = key.replace('_', ' ').replace('-', ' ').title()
                    f.write(f"#### {formatted_key}\n\n")
                    
                    if isinstance(value, list):
                        for item in value:
                            if isinstance(item, dict):
                                for k, v in item.items():
                                    f.write(f"**{k}:** {v}\n")
                                f.write("\n")
                            else:
                                f.write(f"- {item}\n")
                        f.write("\n")
                    elif isinstance(value, dict):
                        for k, v in value.items():
                            f.write(f"**{k}:** {v}\n")
                        f.write("\n")
                    else:
                        f.write(f"{value}\n\n")
            else:
                f.write(f"{data}\n\n")
        else:
            f.write(f"**Status:** ❌ Failed\n")
            f.write(f"**Error:** {result.get('error', 'Unknown error')}\n\n")
        
        f.write("---\n\n")
    
    # Add summary section
    f.write("## Summary Statistics\n\n")
    f.write(f"- **Total URLs Scraped:** {len(urls)}\n")
    f.write(f"- **Successful:** {successful}\n")
    f.write(f"- **Failed:** {len(urls) - successful}\n")
    f.write(f"- **Total Time:** {total_time:.2f}s\n")
    f.write(f"- **Average Time per URL:** {total_time/len(urls):.2f}s\n")
    f.write(f"- **Model Used:** qwen3:1.7b\n")
    f.write(f"- **Quality:** High (comprehensive extraction)\n")

print(f"📄 Detailed markdown document saved to: {md_file}")
print("=" * 80)
print("\n✨ Detailed extraction complete! Check RAGAS_DETAILED_DATA.md for comprehensive results.")
