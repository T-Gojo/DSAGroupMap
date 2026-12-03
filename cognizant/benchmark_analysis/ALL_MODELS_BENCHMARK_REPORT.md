# Complete Model Benchmark Report

**Generated:** 2026-01-27 01:12:32  
**Test Cases:** 94 real-world examples  
**Models Tested:** 4  
**Parallel Configurations:** [1, 5, 10, 20]

---

## Executive Summary

### Best Performers


- **🏆 Best Accuracy:** qwen3:1.7b (75.53%)
- **⚡ Fastest Response:** qwen3:0.6b (0.095s average)
- **🚀 Highest Throughput:** qwen3:0.6b (22.56 req/s)

---

## Table 1: Overall Performance Summary

| Model | Size | Best Accuracy | Best Avg Time | Best Throughput | Optimal Workers |
|-------|------|---------------|---------------|-----------------|-----------------|
| qwen3:0.6b | 522 MB | 58.51% | 0.095s | 22.56 req/s | 5 |
| deepseek-r1:1.5b | 1.1 GB | 55.32% | 0.204s | 6.87 req/s | 5 |
| qwen2.5-coder:1.5b | 986 MB | 63.83% | 0.155s | 8.45 req/s | 5 |
| qwen3:1.7b | 1.4 GB | 75.53% | 0.210s | 6.42 req/s | 10 |

---

## Table 2: Accuracy by Input Length

| Model | Short (<50) | Medium (50-200) | Long (>200) | Overall |
|-------|-------------|-----------------|-------------|----------|
| qwen3:0.6b | 15.22% | 100.00% | 100.00% | 58.51% |
| deepseek-r1:1.5b | 84.78% | 18.92% | 54.55% | 55.32% |
| qwen2.5-coder:1.5b | 45.65% | 81.08% | 81.82% | 63.83% |
| qwen3:1.7b | 95.65% | 56.76% | 54.55% | 75.53% |

---

## Table 3: Response Time Analysis

| Model | Min Time | Avg Time | Median Time | Max Time | Std Dev |
|-------|----------|----------|-------------|----------|----------|
| qwen3:0.6b | 0.082s | 0.095s | 0.089s | 0.190s | 0.018s |
| deepseek-r1:1.5b | 0.117s | 0.204s | 0.138s | 2.685s | 0.286s |
| qwen2.5-coder:1.5b | 0.114s | 0.155s | 0.141s | 0.418s | 0.050s |
| qwen3:1.7b | 0.138s | 0.210s | 0.164s | 1.845s | 0.183s |

---

## Table 4: Parallel Performance (Workers Impact)


### qwen3:0.6b

| Workers | Accuracy | Avg Time | Throughput | Total Time |
|---------|----------|----------|------------|------------|
| 1 | 58.51% | 0.095s | 10.45 req/s | 8.99s |
| 5 | 58.51% | 0.217s | 22.56 req/s | 4.17s |
| 10 | 58.51% | 0.441s | 21.76 req/s | 4.32s |
| 20 | 58.51% | 0.865s | 21.20 req/s | 4.43s |

### deepseek-r1:1.5b

| Workers | Accuracy | Avg Time | Throughput | Total Time |
|---------|----------|----------|------------|------------|
| 1 | 55.32% | 0.204s | 4.90 req/s | 19.17s |
| 5 | 55.32% | 0.720s | 6.87 req/s | 13.68s |
| 10 | 55.32% | 1.546s | 6.33 req/s | 14.85s |
| 20 | 55.32% | 3.335s | 5.74 req/s | 16.38s |

### qwen2.5-coder:1.5b

| Workers | Accuracy | Avg Time | Throughput | Total Time |
|---------|----------|----------|------------|------------|
| 1 | 63.83% | 0.155s | 6.45 req/s | 14.56s |
| 5 | 63.83% | 0.582s | 8.45 req/s | 11.12s |
| 10 | 63.83% | 1.179s | 8.20 req/s | 11.46s |
| 20 | 63.83% | 2.351s | 7.99 req/s | 11.77s |

### qwen3:1.7b

| Workers | Accuracy | Avg Time | Throughput | Total Time |
|---------|----------|----------|------------|------------|
| 1 | 75.53% | 0.210s | 4.77 req/s | 19.72s |
| 5 | 75.53% | 0.791s | 6.17 req/s | 15.22s |
| 10 | 75.53% | 1.500s | 6.42 req/s | 14.63s |
| 20 | 75.53% | 3.046s | 6.17 req/s | 15.23s |

---

## Table 5: Model Size vs Performance

| Model | Size | Accuracy | Speed | Efficiency Score* |
|-------|------|----------|-------|-------------------|
| qwen3:0.6b | 522 MB | 58.51% | 0.095s | 612.99 |
| deepseek-r1:1.5b | 1.1 GB | 55.32% | 0.204s | 271.70 |
| qwen2.5-coder:1.5b | 986 MB | 63.83% | 0.155s | 412.88 |
| qwen3:1.7b | 1.4 GB | 75.53% | 0.210s | 360.50 |

*Efficiency Score = Accuracy / Avg Response Time (higher is better)

---

## Key Findings

### Accuracy Ranking

1. **qwen3:1.7b**: 75.53%
2. **qwen2.5-coder:1.5b**: 63.83%
3. **qwen3:0.6b**: 58.51%
4. **deepseek-r1:1.5b**: 55.32%

### Speed Ranking

1. **qwen3:0.6b**: 0.095s average
2. **qwen2.5-coder:1.5b**: 0.155s average
3. **deepseek-r1:1.5b**: 0.204s average
4. **qwen3:1.7b**: 0.210s average

---

## Recommendations


### For Production Use

1. **Best Overall**: qwen3:1.7b
   - Highest accuracy: 75.53%
   - Optimal workers: 10

2. **Best for Speed**: qwen3:0.6b
   - Fastest response: 0.095s
   - Good for real-time applications

3. **Best for Throughput**: qwen3:0.6b
   - Highest throughput: 22.56 req/s
   - Best for high-volume processing

### Parallel Processing Insights

- **qwen3:0.6b**: Optimal at 5 workers (22.56 req/s)
- **deepseek-r1:1.5b**: Optimal at 5 workers (6.87 req/s)
- **qwen2.5-coder:1.5b**: Optimal at 5 workers (8.45 req/s)
- **qwen3:1.7b**: Optimal at 10 workers (6.42 req/s)

---

## Conclusion

Tested 4 models with 4 different parallel configurations. The qwen3:1.7b model achieved the highest accuracy (75.53%), while qwen3:0.6b was the fastest (0.095s average response time).
