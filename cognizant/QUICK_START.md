# 🚀 Quick Start Guide

## Run the Complete Benchmark in 3 Steps

```bash
# Step 1: Generate 500 test cases (takes ~1 second)
python3 generate_test_cases.py

# Step 2: Run parallel benchmark (takes ~23 seconds)
python3 ollama_benchmark_parallel.py

# Step 3: View results
python3 analyze_benchmark.py
```

## What You Get

✅ **500 diverse test cases** with typos, various lengths, real-world scenarios  
✅ **Parallel execution** with 10 workers for fast results  
✅ **Comprehensive metrics**: accuracy, speed, confusion matrix, error analysis  
✅ **JSON output** for further analysis  

## Key Results at a Glance

| Metric | Value |
|--------|-------|
| **Accuracy** | 70% overall, 100% on long inputs |
| **Speed** | 21.30 requests/second |
| **Response Time** | 0.465s average |
| **Total Time** | 23.47s for 500 tests |

## The Trade-off

**Thinking Mode ON** (Recommended for Production):
- ✅ 95% accuracy
- ⏱️ 1.78s per request
- 🎯 Best for accuracy-critical applications

**Thinking Mode OFF** (For Speed):
- ⚡ 3.8x faster (0.465s per request)
- ❌ 70% accuracy (25% drop)
- 🏃 Best for high-throughput, less critical tasks

## Files Created

```
📁 Benchmark Suite
├── 📄 test_cases_500.json              # 500 test cases
├── 🐍 generate_test_cases.py           # Generate test data
├── 🐍 ollama_benchmark_parallel.py     # Main benchmark (parallel)
├── 🐍 ollama_benchmark.py              # Simple benchmark (sequential)
├── 🐍 analyze_benchmark.py             # Detailed analysis
├── 🐍 compare_thinking_modes.py        # Compare thinking on/off
├── 📊 benchmark_results_parallel_*.json # Results with timestamp
├── 📋 BENCHMARK_SUMMARY.md             # Complete analysis
├── 📖 BENCHMARK_README.md              # Full documentation
└── 📊 benchmark_chart.txt              # Visual results
```

## Common Commands

```bash
# Run quick test (20 cases, sequential)
python3 ollama_benchmark.py

# Run full benchmark (500 cases, parallel)
python3 ollama_benchmark_parallel.py

# Compare thinking modes
python3 compare_thinking_modes.py

# Analyze specific result file
python3 analyze_benchmark.py benchmark_results_parallel_20260127_001518.json

# View visual chart
cat benchmark_chart.txt
```

## Requirements

```bash
# Install dependencies
pip install requests

# Make sure Ollama is running
ollama serve

# Pull the model (if not already done)
ollama pull qwen3:0.6b
```

## Troubleshooting

**"Cannot connect to Ollama"**
```bash
# Start Ollama server
ollama serve
```

**"test_cases_500.json not found"**
```bash
# Generate test cases first
python3 generate_test_cases.py
```

**Slow performance**
```bash
# Reduce parallel workers in ollama_benchmark_parallel.py
max_workers = 5  # Instead of 10
```

## Next Steps

1. ✅ Run the benchmark
2. 📊 Review `BENCHMARK_SUMMARY.md` for detailed analysis
3. 🔧 Adjust parameters based on your needs
4. 🚀 Integrate into your production pipeline

## Pro Tips

💡 **For Production**: Keep thinking enabled (95% accuracy)  
💡 **For Speed**: Disable thinking + add rule-based filters  
💡 **For Scale**: Use parallel processing with 10+ workers  
💡 **For Accuracy**: Use larger model (qwen3:1.5b or higher)  

---

**Need help?** Check `BENCHMARK_README.md` for full documentation
