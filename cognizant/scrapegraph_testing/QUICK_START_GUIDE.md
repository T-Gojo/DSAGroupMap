# 🚀 ScrapeGraphAI + Ollama Quick Start Guide

## ⚡ 5-Minute Setup

### 1. Install Dependencies
```bash
pip3 install scrapegraphai playwright
python3 -m playwright install
```

### 2. Verify Ollama Models
```bash
ollama list
```

### 3. Run Your First Scrape
```python
from scrapegraphai.graphs import SmartScraperGraph

graph_config = {
    "llm": {
        "model": "ollama/qwen3:1.7b",  # or qwen3:0.6b for speed
        "temperature": 0,
        "model_tokens": 4096,
    },
    "verbose": True,
    "headless": True,
}

scraper = SmartScraperGraph(
    prompt="Extract the main content",
    source="https://example.com",
    config=graph_config,
)

result = scraper.run()
print(result)
```

## 🎯 Common Use Cases

### Extract Article Content
```python
prompt = "Extract the article title, author, date, and main content"
source = "https://news-website.com/article"
```

### Scrape Product Information
```python
prompt = "Extract product name, price, description, and availability"
source = "https://shop.com/product/123"
```

### Get Contact Information
```python
prompt = "Extract company name, address, phone, email, and social media links"
source = "https://company.com/contact"
```

### Extract Structured Data
```python
prompt = """
Extract the following in JSON format:
- Title
- Description
- List of features
- Pricing information
"""
source = "https://saas-product.com"
```

## 🔧 Configuration Options

### Model Selection
```python
# Fast but basic
"model": "ollama/qwen3:0.6b"

# Balanced (RECOMMENDED)
"model": "ollama/qwen3:1.7b"

# Larger model
"model": "ollama/qwen3:4b-instruct"

# Other Ollama models
"model": "ollama/llama3.2"
"model": "ollama/mistral"
```

### Temperature Settings
```python
"temperature": 0      # Deterministic (recommended for scraping)
"temperature": 0.3    # Slightly creative
"temperature": 0.7    # More creative
```

### Headless Mode
```python
"headless": True   # No browser window (faster)
"headless": False  # Show browser (debugging)
```

### Verbose Output
```python
"verbose": True   # Show progress
"verbose": False  # Silent mode
```

## 📊 Model Selection Guide

| Use Case | Model | Why |
|----------|-------|-----|
| Simple text extraction | qwen3:0.6b | Fastest (3-15s) |
| News articles | qwen3:1.7b | Good balance |
| Product pages | qwen3:1.7b | Structured data |
| Complex websites | qwen3:1.7b | Best quality |
| Batch processing | qwen3:0.6b | Speed priority |
| Research/Wikipedia | qwen3:1.7b | Complex extraction |

## 💡 Pro Tips

### 1. Write Clear Prompts
```python
# ❌ Bad
prompt = "Get data"

# ✓ Good
prompt = "Extract the product name, price in USD, and customer rating"

# ✓✓ Better
prompt = """
Extract the following information:
1. Product name
2. Current price (in USD)
3. Original price if on sale
4. Customer rating (out of 5)
5. Number of reviews
"""
```

### 2. Handle Errors
```python
try:
    result = scraper.run()
    if result:
        print("Success:", result)
    else:
        print("No data extracted")
except Exception as e:
    print(f"Error: {e}")
```

### 3. Save Results
```python
import json

result = scraper.run()

# Save to JSON
with open('result.json', 'w') as f:
    json.dump(result, f, indent=2)

# Save to CSV (for lists)
import pandas as pd
df = pd.DataFrame(result)
df.to_csv('result.csv', index=False)
```

### 4. Batch Processing
```python
urls = [
    "https://site1.com",
    "https://site2.com",
    "https://site3.com",
]

results = []
for url in urls:
    scraper = SmartScraperGraph(
        prompt="Extract main content",
        source=url,
        config=graph_config,
    )
    results.append(scraper.run())
```

### 5. Reuse Configuration
```python
# Create config once
config = {
    "llm": {
        "model": "ollama/qwen3:1.7b",
        "temperature": 0,
        "model_tokens": 4096,
    },
    "verbose": False,
    "headless": True,
}

# Reuse for multiple scrapes
scraper1 = SmartScraperGraph(prompt="...", source="url1", config=config)
scraper2 = SmartScraperGraph(prompt="...", source="url2", config=config)
```

## 🐛 Troubleshooting

### Issue: "Model not found"
```bash
# Pull the model
ollama pull qwen3:1.7b
```

### Issue: Slow performance
```python
# Use smaller model
"model": "ollama/qwen3:0.6b"

# Or reduce context
"model_tokens": 2048
```

### Issue: Poor extraction quality
```python
# Use larger model
"model": "ollama/qwen3:1.7b"

# Improve prompt
prompt = "Extract ONLY the following fields: name, price, description"
```

### Issue: Browser not found
```bash
# Reinstall Playwright browsers
python3 -m playwright install
```

### Issue: Connection refused
```bash
# Check Ollama is running
ollama list

# Start Ollama if needed
ollama serve
```

## 📈 Performance Optimization

### 1. Use Appropriate Model
- Simple pages → qwen3:0.6b (3-15s)
- Complex pages → qwen3:1.7b (30-100s)

### 2. Enable Headless Mode
```python
"headless": True  # 10-20% faster
```

### 3. Reduce Token Limit
```python
"model_tokens": 2048  # Faster for simple pages
```

### 4. Disable Verbose
```python
"verbose": False  # Slight performance gain
```

### 5. Parallel Processing
```python
from concurrent.futures import ThreadPoolExecutor

def scrape_url(url):
    scraper = SmartScraperGraph(prompt="...", source=url, config=config)
    return scraper.run()

with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(scrape_url, urls))
```

## 🎓 Advanced Examples

### Extract Table Data
```python
prompt = """
Extract all rows from the pricing table.
Return as a list of objects with: plan_name, price, features
"""
```

### Multi-Page Scraping
```python
from scrapegraphai.graphs import SmartScraperMultiGraph

multi_scraper = SmartScraperMultiGraph(
    prompt="Extract product information",
    source=["url1", "url2", "url3"],
    config=graph_config,
)
results = multi_scraper.run()
```

### Custom Schema
```python
from scrapegraphai.graphs import SmartScraperGraph

schema = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "price": {"type": "number"},
        "in_stock": {"type": "boolean"}
    }
}

# Use schema in prompt
prompt = f"Extract data matching this schema: {schema}"
```

## 📚 Additional Resources

- **Documentation**: https://scrapegraph-ai.readthedocs.io/
- **Examples**: `scrapegraph_testing/Scrapegraph-ai/examples/`
- **Test Scripts**: `scrapegraph_testing/*.py`
- **Performance Stats**: `scrapegraph_testing/STATISTICS.md`

## 🎯 Next Steps

1. ✅ Run the quick demo: `python3 scrapegraph_testing/quick_demo.py`
2. ✅ Try different models: Edit the model in the config
3. ✅ Test your own websites: Change the source URL
4. ✅ Experiment with prompts: Refine extraction quality
5. ✅ Build your application: Integrate into your project

## 💬 Need Help?

- Check `STATISTICS.md` for performance data
- Review `SCRAPING_TEST_SUMMARY.md` for test results
- See `PERFORMANCE_CHART.txt` for visual comparison
- Run test scripts in `scrapegraph_testing/` folder

Happy Scraping! 🎉
