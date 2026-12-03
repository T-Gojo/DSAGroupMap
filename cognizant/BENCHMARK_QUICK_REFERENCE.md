# Ollama Model Benchmark - Quick Reference

All benchmark analysis files have been organized in the `benchmark_analysis/` folder.

---

## 📁 Location

```
benchmark_analysis/
├── Scripts (9 Python files)
├── Reports (11 Markdown files)
├── Visual Charts (5 Text files)
└── Results Data (JSON files)
```

**See:** `benchmark_analysis/README.md` for complete documentation

---

## 🎯 Quick Results

### Recommended Models

**For Speed (0.5s requirement):**
```bash
Model: qwen3:0.6b
Size: 522 MB
Latency: 0.095s average
Throughput: 22.56 req/s
Accuracy: 58.51%
```

**For Accuracy:**
```bash
Model: qwen3:1.7b
Size: 1.4 GB
Latency: 0.210s average
Throughput: 6.42 req/s
Accuracy: 75.53%
```

### Models to Remove

```bash
ollama rm deepseek-r1:1.5b      # Worst: 55.32% accuracy, 2.5s outliers
ollama rm qwen2.5-coder:1.5b    # Redundant: Not specialized enough
```

**Space Savings:** 2.1 GB

---

## 📊 Key Reports

| Report | Description |
|--------|-------------|
| `ALL_MODELS_BENCHMARK_REPORT.md` | Complete benchmark results for all 4 models |
| `NEW_MODELS_ANALYSIS.md` | Detailed analysis and recommendations |
| `SLOW_QUESTIONS_ANALYSIS.md` | Which questions take the longest time |
| `LATENCY_VS_THROUGHPUT_EXPLAINED.md` | Understanding parallel execution |

---

## 🚀 Run Benchmarks

```bash
cd benchmark_analysis

# Test all models
python3 benchmark_all_models.py

# Analyze slow questions
python3 analyze_slow_questions.py

# Compare models
python3 compare_models.py
```

---

## 📈 Performance Summary

| Model | Accuracy | Speed | Slow Questions (>0.5s) | Max Time |
|-------|----------|-------|----------------------|----------|
| qwen3:0.6b ⭐ | 58.51% | 0.095s | 1/94 (1.1%) | 0.924s |
| qwen3:1.7b ⭐ | 75.53% | 0.210s | 1/94 (1.1%) | 1.611s |
| qwen2.5-coder | 63.83% | 0.155s | 1/94 (1.1%) | 1.430s |
| deepseek-r1 ❌ | 55.32% | 0.204s | 6/94 (6.4%) | 2.540s |

---

## 🎯 For Your Use Case

**Requirement:** Classify within 0.5s to pass to another LLM

**Solution:** Use `qwen3:0.6b`
- ✅ 99% of questions under 0.5s
- ✅ Average: 0.095s (5.6x faster than requirement)
- ✅ Max: 0.924s (acceptable outlier)
- ✅ Most consistent performance

---

## 📚 Full Documentation

See `benchmark_analysis/README.md` for:
- Complete folder structure
- All scripts and their usage
- Detailed findings
- Test data information
- Configuration examples
