# Slow Questions Analysis

**Total Test Cases:** 94  
**Models Analyzed:** 4

---

## Summary: Slowest Questions by Model


### qwen3:0.6b

**Slowest 10 Questions:**

| Rank | Time | Length | Input | Expected |
|------|------|--------|-------|----------|
| 1 | 0.924s | 187 | okay so yeah my name is prasanna i have around three point six years of experien... | YES |
| 2 | 0.143s | 841 | I'm currently learning about microservices architecture and I find it quite fasc... | YES |
| 3 | 0.143s | 961 | I need advice on choosing between MongoDB and PostgreSQL for my upcoming project... | YES |
| 4 | 0.128s | 787 | I have been working on this project for several weeks now and I'm encountering a... | YES |
| 5 | 0.117s | 439 | retrieval here means we are fetching the data and generation here means we are o... | YES |
| 6 | 0.113s | 4 | okay | NO |
| 7 | 0.108s | 34 | as the gemini is trained by google | NO |
| 8 | 0.106s | 337 | so we will take the embedding model from the google because they have a differen... | YES |
| 9 | 0.105s | 278 | I'm getting a 'NoneType object has no attribute' error in my Python code when I ... | YES |
| 10 | 0.101s | 3 | yes | NO |

**Statistics:**
- Average: 0.100s
- Min: 0.080s
- Max: 0.924s
- Slow (>0.5s): 1/94 (1.1%)
- Very Slow (>1.0s): 0/94 (0.0%)

### deepseek-r1:1.5b

**Slowest 10 Questions:**

| Rank | Time | Length | Input | Expected |
|------|------|--------|-------|----------|
| 1 | 2.540s | 278 | I'm getting a 'NoneType object has no attribute' error in my Python code when I ... | YES |
| 2 | 1.228s | 187 | okay so yeah my name is prasanna i have around three point six years of experien... | YES |
| 3 | 0.725s | 199 | What's the best way to handle authentication in a React application? Should I us... | YES |
| 4 | 0.684s | 57 | Why Cosine similarity only. Why not any other similarity? | YES |
| 5 | 0.625s | 841 | I'm currently learning about microservices architecture and I find it quite fasc... | YES |
| 6 | 0.502s | 195 | How can I optimize database queries in PostgreSQL? My application is running slo... | YES |
| 7 | 0.374s | 24 | so in our case of gemini | NO |
| 8 | 0.357s | 787 | I have been working on this project for several weeks now and I'm encountering a... | YES |
| 9 | 0.338s | 961 | I need advice on choosing between MongoDB and PostgreSQL for my upcoming project... | YES |
| 10 | 0.269s | 193 | Let's say you did accurately, like the data is correct. Then also it is not able... | YES |

**Statistics:**
- Average: 0.203s
- Min: 0.109s
- Max: 2.540s
- Slow (>0.5s): 6/94 (6.4%)
- Very Slow (>1.0s): 2/94 (2.1%)

### qwen2.5-coder:1.5b

**Slowest 10 Questions:**

| Rank | Time | Length | Input | Expected |
|------|------|--------|-------|----------|
| 1 | 1.430s | 187 | okay so yeah my name is prasanna i have around three point six years of experien... | YES |
| 2 | 0.278s | 961 | I need advice on choosing between MongoDB and PostgreSQL for my upcoming project... | YES |
| 3 | 0.240s | 841 | I'm currently learning about microservices architecture and I find it quite fasc... | YES |
| 4 | 0.239s | 787 | I have been working on this project for several weeks now and I'm encountering a... | YES |
| 5 | 0.179s | 439 | retrieval here means we are fetching the data and generation here means we are o... | YES |
| 6 | 0.177s | 193 | Let's say you did accurately, like the data is correct. Then also it is not able... | YES |
| 7 | 0.175s | 337 | so we will take the embedding model from the google because they have a differen... | YES |
| 8 | 0.175s | 278 | I'm getting a 'NoneType object has no attribute' error in my Python code when I ... | YES |
| 9 | 0.174s | 4 | okay | NO |
| 10 | 0.168s | 3 | yes | NO |

**Statistics:**
- Average: 0.148s
- Min: 0.111s
- Max: 1.430s
- Slow (>0.5s): 1/94 (1.1%)
- Very Slow (>1.0s): 1/94 (1.1%)

### qwen3:1.7b

**Slowest 10 Questions:**

| Rank | Time | Length | Input | Expected |
|------|------|--------|-------|----------|
| 1 | 1.611s | 187 | okay so yeah my name is prasanna i have around three point six years of experien... | YES |
| 2 | 0.308s | 961 | I need advice on choosing between MongoDB and PostgreSQL for my upcoming project... | YES |
| 3 | 0.305s | 841 | I'm currently learning about microservices architecture and I find it quite fasc... | YES |
| 4 | 0.261s | 787 | I have been working on this project for several weeks now and I'm encountering a... | YES |
| 5 | 0.216s | 439 | retrieval here means we are fetching the data and generation here means we are o... | YES |
| 6 | 0.209s | 62 | i am actually not familiar with the ranking models i would say | YES |
| 7 | 0.195s | 278 | I'm getting a 'NoneType object has no attribute' error in my Python code when I ... | YES |
| 8 | 0.190s | 337 | so we will take the embedding model from the google because they have a differen... | YES |
| 9 | 0.188s | 30 | Which LLM models you have used | YES |
| 10 | 0.176s | 142 | like for this vector whatever the vector is stored how much similarity it has ma... | YES |

**Statistics:**
- Average: 0.159s
- Min: 0.117s
- Max: 1.611s
- Slow (>0.5s): 1/94 (1.1%)
- Very Slow (>1.0s): 1/94 (1.1%)

---

## Detailed Analysis: Questions Taking >0.5s


### qwen3:0.6b - 1 Slow Questions

**Test #1 - 0.924s**
- Length: 187 characters
- Expected: YES
- Input: `okay so yeah my name is prasanna i have around three point six years of experience i've been working mostly on data engineering data pipeline development backend automations and generated`


### deepseek-r1:1.5b - 6 Slow Questions

**Test #60 - 2.540s**
- Length: 278 characters
- Expected: YES
- Input: `I'm getting a 'NoneType object has no attribute' error in my Python code when I try to access a dictionary key. Here's the traceback and the relevant code snippet. What could be causing this and how d`
  _(truncated, full length: 278 chars)_

**Test #1 - 1.228s**
- Length: 187 characters
- Expected: YES
- Input: `okay so yeah my name is prasanna i have around three point six years of experience i've been working mostly on data engineering data pipeline development backend automations and generated`

**Test #61 - 0.725s**
- Length: 199 characters
- Expected: YES
- Input: `What's the best way to handle authentication in a React application? Should I use JWT tokens stored in localStorage, httpOnly cookies, or something else? I'm concerned about security and XSS attacks.`

**Test #35 - 0.684s**
- Length: 57 characters
- Expected: YES
- Input: `Why Cosine similarity only. Why not any other similarity?`

**Test #73 - 0.625s**
- Length: 841 characters
- Expected: YES
- Input: `I'm currently learning about microservices architecture and I find it quite fascinating but also challenging. I've read several articles and watched some tutorials, but I still don't fully grasp the c`
  _(truncated, full length: 841 chars)_

**Test #62 - 0.502s**
- Length: 195 characters
- Expected: YES
- Input: `How can I optimize database queries in PostgreSQL? My application is running slow with large datasets and I think it's because of inefficient queries. Should I add indexes or rewrite the queries?`


### qwen2.5-coder:1.5b - 1 Slow Questions

**Test #1 - 1.430s**
- Length: 187 characters
- Expected: YES
- Input: `okay so yeah my name is prasanna i have around three point six years of experience i've been working mostly on data engineering data pipeline development backend automations and generated`


### qwen3:1.7b - 1 Slow Questions

**Test #1 - 1.611s**
- Length: 187 characters
- Expected: YES
- Input: `okay so yeah my name is prasanna i have around three point six years of experience i've been working mostly on data engineering data pipeline development backend automations and generated`


---

## Comparison: Which Questions Are Universally Slow?

Questions that are slow across multiple models:

**Test #1** - Slow on 4 models
- Length: 187 characters
- Expected: YES
- Input: `okay so yeah my name is prasanna i have around three point six years of experience i've been working mostly on data engineering data pipeline developm`
  _(truncated)_
- Timings:
  - qwen3:1.7b: 1.611s
  - qwen2.5-coder:1.5b: 1.430s
  - deepseek-r1:1.5b: 1.228s
  - qwen3:0.6b: 0.924s


---

## Patterns in Slow Questions

### qwen3:0.6b

**By Length:**
- Short (<50): 0/1
- Medium (50-200): 1/1
- Long (>200): 0/1

**By Expected Answer:**
- YES (questions): 1/1
- NO (acknowledgements): 0/1

### deepseek-r1:1.5b

**By Length:**
- Short (<50): 0/6
- Medium (50-200): 4/6
- Long (>200): 2/6

**By Expected Answer:**
- YES (questions): 6/6
- NO (acknowledgements): 0/6

### qwen2.5-coder:1.5b

**By Length:**
- Short (<50): 0/1
- Medium (50-200): 1/1
- Long (>200): 0/1

**By Expected Answer:**
- YES (questions): 1/1
- NO (acknowledgements): 0/1

### qwen3:1.7b

**By Length:**
- Short (<50): 0/1
- Medium (50-200): 1/1
- Long (>200): 0/1

**By Expected Answer:**
- YES (questions): 1/1
- NO (acknowledgements): 0/1

