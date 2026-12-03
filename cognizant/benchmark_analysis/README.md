# Ollama Model Benchmark Analysis

This folder contains all benchmark scripts, results, and analysis reports for testing Ollama models on a YES/NO classifier task.

---

## 📁 Folder Structure

```
benchmark_analysis/
├── README.md                              # This file
│
├── Scripts/
│   ├── ollama_benchmark.py                # Initial benchmark script
│   ├── ollama_benchmark_parallel.py       # Parallel execution benchmark
│   ├── generate_test_cases.py             # Generate synthetic test cases
│   ├── run_real_world_benchmark.py        # Real-world test cases benchmark
│   ├── compare_models.py                  # Compare multiple models
│   ├── compare_thinking_modes.py          # Compare thinking vs no-thinking
│   ├── comprehensive_comparison.py        # Full comparison (4 configs)
│   ├── benchmark_all_models.py            # Benchmark all models with workers
│   ├── analyze_slow_questions.py          # Identify slow questions
│   └── analyze_benchmark.py               # Analyze benchmark results
│
├── Reports/
│   ├── ALL_MODELS_BENCHMARK_REPORT.md     # Complete benchmark report (4 models)
│   ├── NEW_MODELS_ANALYSIS.md             # Analysis of new models
│   ├── COMPREHENSIVE_COMPARISON_SUMMARY.md # Thinking mode comparison
│   ├── MODEL_COMPARISON_SUMMARY.md        # Model comparison summary
│   ├── REAL_WORLD_BENCHMARK_SUMMARY.md    # Real-world test results
│   ├── BENCHMARK_SUMMARY.md               # General benchmark summary
│   ├── BENCHMARK_README.md                # Benchmark documentation
│   ├── deepseek_timing_analysis.md        # DeepSeek timing details
│   ├── LATENCY_VS_THROUGHPUT_EXPLAINED.md # Latency vs throughput guide
│   ├── SLOW_QUESTIONS_ANALYSIS.md         # Detailed slow questions analysis
│   └── SLOW_QUESTIONS_SUMMARY.md          # Slow questions summary
│
├── Visual Charts/
│   ├── model_comparison_visual.txt        # Visual comparison charts
│   ├── benchmark_chart.txt                # Benchmark charts
│   ├── comprehensive_tables.txt           # Comprehensive tables
│   ├── model_comparison_chart.txt         # Model comparison chart
│   └── real_world_comparison.txt          # Real-world comparison
│
└── Results Data/
    ├── all_models_results_*.json          # All models benchmark results
    ├── benchmark_results_*.json           # Individual benchmark results
    ├── comprehensive_comparison_*.json    # Comprehensive comparison data
    ├── model_comparison_*.json            # Model comparison data
    └── timing_details_*.json              # Individual model timing details
```

---

## 🎯 Quick Start

### Run Complete Benchmark

```bash
cd benchmark_analysis
python3 benchmark_all_models.py
```

This will:
- Test all installed models
- Run with 1, 5, 10, 20 parallel workers
- Generate markdown report
- Save JSON results

### Analyze Slow Questions

```bash
python3 analyze_slow_questions.py
```

This will:
- Test each model individually
- Identify questions taking >0.5s
- Generate detailed analysis report

---

## 📊 Key Reports

### 1. ALL_MODELS_BENCHMARK_REPORT.md
Complete benchmark results for all models with:
- Overall performance summary
- Accuracy by input length
- Response time analysis
- Parallel performance impact
- Recommendations

### 2. NEW_MODELS_ANALYSIS.md
Detailed analysis of the 4 current models:
- qwen3:0.6b (speed champion)
- qwen3:1.7b (accuracy champion)
- qwen2.5-coder:1.5b (to remove)
- deepseek-r1:1.5b (to remove)

### 3. SLOW_QUESTIONS_ANALYSIS.md
Identifies which specific questions take the longest time:
- Slowest 10 questions per model
- Questions taking >0.5s
- Universal slow questions
- Patterns in slow questions

### 4. LATENCY_VS_THROUGHPUT_EXPLAINED.md
Explains the difference between:
- Individual request latency
- Parallel throughput
- When workers matter
- Real-world implications

---

## 🔧 Models Tested

### Current Models (Recommended)
- **qwen3:0.6b** (522 MB) - Speed champion, 22.56 req/s
- **qwen3:1.7b** (1.4 GB) - Accuracy champion, 75.53%

### Tested & Removed
- qwen2.5-coder:1.5b (986 MB) - Redundant
- deepseek-r1:1.5b (1.1 GB) - Inconsistent, worst accuracy

### Previously Tested
- gemma3:270m, gemma3:1b
- smollm2:360m
- llama3.2:1b (broken)

---

## 📈 Key Findings

### Best for Speed (0.5s requirement)
**qwen3:0.6b**
- 99% of questions under 0.5s
- Average: 0.095s
- Max: 0.924s
- Throughput: 22.56 req/s

### Best for Accuracy
**qwen3:1.7b**
- Accuracy: 75.53%
- Average: 0.210s
- Still under 0.5s requirement
- Best on short inputs (95.65%)

### Worst Performer
**deepseek-r1:1.5b**
- 6.4% of questions exceed 0.5s
- Max: 2.540s (unacceptable)
- Worst accuracy: 55.32%
- Inconsistent performance

---

## 🧪 Test Data

### Real-World Test Cases
- **File:** `../test_cases_real_world.json`
- **Count:** 94 test cases
- **Source:** Actual Gemini Live interview conversations
- **Distribution:** 55 questions (YES), 39 acknowledgements (NO)

### Synthetic Test Cases
- **File:** `../test_cases_500.json`
- **Count:** 500 test cases
- **Distribution:** 350 questions, 150 acknowledgements
- **Includes:** Various lengths, typos, complexity levels

---

## 🎬 Classifier Task

**Prompt:** Determine if input is a real question (YES) or acknowledgement/filler (NO)

**Examples:**
- "What is RAG?" → YES
- "okay" → NO
- "Can you explain vector databases?" → YES
- "hmm" → NO

**Configuration:**
- Temperature: 0.0 (deterministic)
- Thinking: False (disabled for speed)
- Stream: False (wait for complete response)

---

## 📝 Usage Examples

### Test Single Model

```python
from benchmark_all_models import call_ollama, CLASSIFIER_PROMPT

prompt = CLASSIFIER_PROMPT.format(user_input="What is RAG?")
response, time, success = call_ollama(prompt, "qwen3:0.6b")
print(f"Response: {response} in {time:.3f}s")
```

### Compare Models

```bash
python3 compare_models.py
```

### Analyze Thinking Impact

```bash
python3 compare_thinking_modes.py
```

---

## 🔍 Analysis Scripts

### ollama_benchmark.py
Initial benchmark with 20 test cases, tests thinking vs no-thinking.

### ollama_benchmark_parallel.py
Parallel execution with 10 workers, 500 synthetic test cases.

### run_real_world_benchmark.py
Benchmark using 94 real-world conversational test cases.

### compare_models.py
Compare qwen3:0.6b vs qwen3:1.7b on real-world data.

### comprehensive_comparison.py
Test 2 models × 2 thinking modes = 4 configurations.

### benchmark_all_models.py
Test all models with 1, 5, 10, 20 workers, generate full report.

### analyze_slow_questions.py
Identify specific questions that take >0.5s, analyze patterns.

---

## 📊 Results Format

### JSON Results Structure

```json
{
  "model_name": {
    "by_workers": {
      "1w": {
        "accuracy": 75.53,
        "avg_time": 0.210,
        "throughput": 4.77,
        "total_time": 19.72,
        ...
      }
    },
    "best_accuracy": 75.53,
    "best_avg_time": 0.210,
    "best_throughput": 6.42,
    "best_workers": 10
  }
}
```

---

## 🎯 Recommendations

### For Production Use

**Use qwen3:0.6b with 5 workers:**
```python
model = "qwen3:0.6b"
workers = 5
expected_latency = 0.095  # seconds
expected_throughput = 22.56  # req/s
```

**For higher accuracy, use qwen3:1.7b with 10 workers:**
```python
model = "qwen3:1.7b"
workers = 10
expected_latency = 0.210  # seconds
expected_throughput = 6.42  # req/s
```

### Models to Remove

```bash
ollama rm deepseek-r1:1.5b
ollama rm qwen2.5-coder:1.5b
```

Space savings: 2.1 GB

---

## 📚 Documentation

- **ALL_MODELS_BENCHMARK_REPORT.md** - Start here for complete overview
- **NEW_MODELS_ANALYSIS.md** - Detailed model comparison and recommendations
- **SLOW_QUESTIONS_ANALYSIS.md** - Understand performance edge cases
- **LATENCY_VS_THROUGHPUT_EXPLAINED.md** - Learn about parallel execution

---

## 🔄 Update History

- **2026-01-27:** Initial benchmark with 6 models
- **2026-01-27:** Real-world test cases from Gemini Live
- **2026-01-27:** Comprehensive thinking mode comparison
- **2026-01-27:** New models tested (deepseek-r1, qwen2.5-coder)
- **2026-01-27:** Slow questions analysis added

---

## 🛠️ Requirements

```bash
pip install requests
```

**Ollama must be running:**
```bash
ollama serve
```

**Check available models:**
```bash
ollama list
```

---

## 📞 Support

For questions or issues with the benchmark scripts, refer to:
- Script comments and docstrings
- Generated markdown reports
- JSON result files for raw data
