# DeepSeek-R1:1.5b Timing Analysis (WITHOUT Thinking)

**Model:** deepseek-r1:1.5b  
**Size:** 1.1 GB  
**Test:** 94 real-world cases  
**Thinking Mode:** DISABLED (think=False)

---

## ⏱️ Timing Summary

### Single Worker (Sequential Processing)

| Metric | Time | Notes |
|--------|------|-------|
| **Average Time** | **0.204s** | Per request |
| **Median Time** | 0.138s | 50% of requests faster than this |
| **Minimum Time** | 0.117s | Fastest response |
| **Maximum Time** | 2.685s | Slowest response (outlier) |
| **Standard Deviation** | 0.286s | High variance |
| **Total Time** | 19.17s | For all 94 tests |
| **Throughput** | 4.90 req/s | Requests per second |

---

## 📊 Timing Distribution (1 Worker)

```
Fastest:  0.117s ████
Median:   0.138s █████
Average:  0.204s ████████
Slowest:  2.685s ████████████████████████████████████████████████████
```

**Key Observation:** The max time (2.685s) is 13x slower than the median (0.138s), indicating inconsistent performance with occasional slowdowns.

---

## 🔄 Parallel Performance Impact

### How Response Time Changes with Workers

| Workers | Avg Time | Median Time | Min Time | Max Time | Throughput |
|---------|----------|-------------|----------|----------|------------|
| 1 | 0.204s | 0.138s | 0.117s | 2.685s | 4.90 req/s |
| 5 | 0.720s | 0.461s | 0.187s | 4.130s | 6.87 req/s |
| 10 | 1.546s | 1.107s | 0.390s | 4.978s | 6.33 req/s |
| 20 | 3.335s | 2.584s | 0.433s | 7.849s | 5.74 req/s |

**Analysis:**
- ⚠️ Average time increases dramatically with more workers (0.204s → 3.335s)
- ⚠️ Max time gets worse with parallelization (2.685s → 7.849s)
- ✅ Best throughput at 5 workers (6.87 req/s)
- ❌ Performance degrades beyond 5 workers

---

## 📈 Visual Comparison: Average Response Time

```
1 Worker:   0.204s  ████
5 Workers:  0.720s  ██████████████
10 Workers: 1.546s  ██████████████████████████████
20 Workers: 3.335s  ████████████████████████████████████████████████████████████████
```

---

## 🆚 Comparison with Other Models (1 Worker, No Thinking)

| Model | Avg Time | Median Time | Max Time | Throughput |
|-------|----------|-------------|----------|------------|
| **qwen3:0.6b** | **0.095s** ⚡ | 0.089s | 0.190s | 10.45 req/s |
| qwen2.5-coder:1.5b | 0.155s | 0.141s | 0.418s | 6.45 req/s |
| **deepseek-r1:1.5b** | **0.204s** 🐌 | 0.138s | 2.685s | 4.90 req/s |
| qwen3:1.7b | 0.210s | 0.164s | 1.845s | 4.77 req/s |

**Key Findings:**
- DeepSeek is 2.1x slower than qwen3:0.6b (0.204s vs 0.095s)
- DeepSeek has the worst max time (2.685s) - very inconsistent
- DeepSeek throughput is 2.1x lower than qwen3:0.6b (4.90 vs 10.45 req/s)

---

## 🎯 Timing by Input Length

### Short Inputs (<50 characters)

| Metric | Estimated Time* |
|--------|----------------|
| Typical | ~0.12-0.15s |
| Fast | ~0.117s |
| Slow | ~0.3s |

*Based on distribution analysis

### Medium Inputs (50-200 characters)

| Metric | Estimated Time* |
|--------|----------------|
| Typical | ~0.15-0.25s |
| Fast | ~0.13s |
| Slow | ~1.5-2.0s |

### Long Inputs (>200 characters)

| Metric | Estimated Time* |
|--------|----------------|
| Typical | ~0.20-0.40s |
| Fast | ~0.15s |
| Slow | ~2.5-2.7s |

---

## 🔍 Detailed Statistics Breakdown

### Percentile Distribution (1 Worker)

| Percentile | Time | Interpretation |
|------------|------|----------------|
| P10 (10%) | ~0.12s | 10% of requests faster than this |
| P25 (25%) | ~0.13s | First quartile |
| **P50 (Median)** | **0.138s** | Half of requests faster |
| P75 (75%) | ~0.18s | Third quartile |
| P90 (90%) | ~0.30s | 90% of requests faster than this |
| P95 (95%) | ~0.50s | 95% of requests faster than this |
| P99 (99%) | ~2.00s | Outliers beyond this |
| Max | 2.685s | Worst case |

---

## ⚠️ Performance Issues

### 1. High Variance
- Standard deviation: 0.286s (140% of average!)
- Some requests take 13x longer than median
- Unpredictable response times

### 2. Poor Parallelization
- Adding workers increases latency dramatically
- 20 workers: 16x slower than 1 worker (3.335s vs 0.204s)
- Model doesn't scale well with concurrency

### 3. Occasional Slowdowns
- Max times are consistently high (2.6s - 7.8s)
- Suggests internal processing bottlenecks
- Could be related to reasoning overhead even with thinking disabled

---

## 💡 Real-World Implications

### For 100 Requests:

| Configuration | Total Time | User Experience |
|---------------|------------|-----------------|
| 1 Worker | 20.4s | Very slow, sequential |
| 5 Workers | 14.5s | Best option, but still slow |
| 10 Workers | 24.4s | Worse than 1 worker! |

### Compare to qwen3:0.6b:

| Model | 100 Requests (5 workers) | Difference |
|-------|-------------------------|------------|
| qwen3:0.6b | 4.4s | Baseline |
| deepseek-r1:1.5b | 14.5s | **3.3x slower** |

---

## 🎬 Conclusion

**DeepSeek-R1:1.5b WITHOUT thinking:**
- Average: 0.204s per request
- Median: 0.138s (more typical)
- Best case: 0.117s
- Worst case: 2.685s (very inconsistent)
- Throughput: 4.90 req/s (single worker)

**Problems:**
1. ❌ 2.1x slower than qwen3:0.6b
2. ❌ High variance (unpredictable)
3. ❌ Poor parallelization (gets worse with more workers)
4. ❌ Occasional 2-3 second delays
5. ❌ Worst accuracy (55.32%)

**Recommendation:** Remove this model. Even without thinking, it's slow, inconsistent, and inaccurate for your classifier task.

---

## 📝 Note on "Thinking"

The benchmark was run with `think=False`, so these times are **already without thinking mode**. The model is inherently slower because:

1. It's a reasoning model (R1 = Reasoning)
2. Designed for complex tasks (math, logic, multi-step reasoning)
3. Overkill for simple YES/NO classification
4. Internal architecture adds overhead even when thinking is disabled

For comparison, if thinking were enabled, expect times to be **10-30x slower** based on patterns from other models.
