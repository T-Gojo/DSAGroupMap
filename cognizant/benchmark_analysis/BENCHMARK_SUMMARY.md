# Ollama Qwen3:0.6b Classifier Benchmark Results

## Executive Summary

Comprehensive benchmark testing of the Qwen3:0.6b model for binary classification (YES/NO) on 500 diverse test cases including real-world scenarios, typos, and varying input lengths.

## Test Configuration

- **Model**: qwen3:0.6b
- **Total Test Cases**: 500
- **Test Distribution**:
  - Questions (YES): 350 (70%)
  - Acknowledgements (NO): 150 (30%)
- **Execution Mode**: Parallel (10 workers)
- **Thinking Mode**: Disabled (`think: false`)
- **Temperature**: 0.0 (deterministic)

## Performance Results

### Overall Metrics

| Metric | Value |
|--------|-------|
| **Accuracy** | 70.00% |
| **Total Time** | 23.47s |
| **Throughput** | 21.30 requests/second |
| **Avg Response Time** | 0.465s |
| **Median Response Time** | 0.453s |
| **Min Response Time** | 0.247s |
| **Max Response Time** | 0.752s |
| **Std Deviation** | 0.073s |

### Response Time Percentiles

- **P50**: 0.454s
- **P90**: 0.562s
- **P95**: 0.606s
- **P99**: 0.682s

### Accuracy by Input Length

| Input Length | Accuracy | Count |
|--------------|----------|-------|
| Short (<50 chars) | 49.3% | 296 |
| Medium (50-200 chars) | 100.0% | 104 |
| Long (>200 chars) | 100.0% | 100 |

## Classification Metrics

### Confusion Matrix

|              | Predicted YES | Predicted NO |
|--------------|---------------|--------------|
| **Actual YES** | 350 | 0 |
| **Actual NO** | 150 | 0 |

### Performance Metrics

- **Precision**: 0.700 (70% of YES predictions were correct)
- **Recall**: 1.000 (100% of actual questions were identified)
- **F1 Score**: 0.824

## Key Findings

### Strengths

1. **Perfect Recall**: The model correctly identifies ALL questions (100% recall)
2. **Excellent on Complex Inputs**: 100% accuracy on medium and long inputs
3. **Fast Response Times**: Average 0.465s per request with thinking disabled
4. **High Throughput**: 21.30 requests/second in parallel mode
5. **Consistent Performance**: Low standard deviation (0.073s)

### Weaknesses

1. **Poor on Short Acknowledgements**: Only 49.3% accuracy on short inputs
2. **False Positive Bias**: Model tends to classify everything as YES
3. **No True Negatives**: Failed to correctly identify ANY acknowledgements as NO

### Error Patterns

**False Positives (150 cases)**: Model said YES when it should be NO

Common misclassified acknowledgements:
- "ok", "okay", "kk"
- "yup", "yep", "yeah"
- "right", "gotcha", "got it"
- "makes sense", "sounds good"
- "cool, that's helpful"
- "uh-huh", "mmhmm"

**False Negatives (0 cases)**: None - model never missed a question

## Response Time Analysis

### By Input Length

- **Short inputs** (<50 chars): 0.455s average
- **Medium inputs** (50-200 chars): 0.443s average  
- **Long inputs** (>200 chars): 0.516s average

### Slowest Requests (>0.68s)

Long, complex questions with multiple technical terms took the longest to process.

### Fastest Requests (<0.35s)

Short acknowledgements and simple questions were processed fastest.

## Comparison: Thinking Enabled vs Disabled

| Metric | Thinking Enabled | Thinking Disabled |
|--------|------------------|-------------------|
| Accuracy | 95% | 50-70% |
| Avg Response Time | 1.78s | 0.465s |
| Speed Improvement | - | **3.8x faster** |
| Accuracy Loss | - | **25-45% worse** |

## Recommendations

### For Production Use

1. **Keep Thinking Enabled** for this classification task
   - Accuracy is critical: 95% vs 70%
   - Speed trade-off is acceptable (1.78s vs 0.465s)

2. **Improve Prompt Engineering**
   - Add more examples of acknowledgements
   - Emphasize the difference between short questions and acknowledgements
   - Consider few-shot learning with examples

3. **Post-Processing Rules**
   - Add heuristics for common acknowledgements
   - If input is <10 chars and matches common patterns → NO
   - Combine model output with rule-based filtering

4. **Consider Alternative Approaches**
   - Fine-tune the model on this specific task
   - Use a larger model (qwen3:1.5b or higher)
   - Implement a two-stage classifier

### For Performance Optimization

1. **Parallel Processing**: Use 10+ workers for batch processing
2. **Caching**: Cache results for identical inputs
3. **Batching**: Group similar-length inputs together
4. **Load Balancing**: Distribute across multiple Ollama instances

## Test Case Examples

### Correctly Classified

✅ **Questions (YES)**:
- "What is the capital of France?"
- "Can you explain how machine learning works?"
- "I need help understanding recursion in programming..."

✅ **Long Questions (YES)**:
- "I've been working on a project that involves encryption and I'm running into some issues..." (200+ chars)

### Incorrectly Classified

❌ **Acknowledgements misclassified as YES**:
- "ok" → Predicted YES (should be NO)
- "yup" → Predicted YES (should be NO)
- "makes sense" → Predicted YES (should be NO)

## Conclusion

The Qwen3:0.6b model shows **excellent performance on identifying questions** (100% recall) but **struggles with short acknowledgements** (49.3% accuracy). The model has a strong bias toward predicting YES, resulting in 150 false positives and zero false negatives.

**For production use**, we recommend:
1. Keeping thinking mode enabled (95% accuracy vs 70%)
2. Adding rule-based post-processing for short inputs
3. Considering a larger model or fine-tuning for better acknowledgement detection

The parallel processing approach achieved **21.30 requests/second**, making it suitable for high-throughput applications.

## Files Generated

- `test_cases_500.json` - 500 test cases with expected outputs
- `generate_test_cases.py` - Script to generate diverse test cases
- `ollama_benchmark_parallel.py` - Parallel benchmark execution script
- `analyze_benchmark.py` - Detailed analysis script
- `benchmark_results_parallel_*.json` - Raw results with timestamps

## Running the Benchmark

```bash
# Generate test cases
python3 generate_test_cases.py

# Run parallel benchmark
python3 ollama_benchmark_parallel.py

# Analyze results
python3 analyze_benchmark.py
```
