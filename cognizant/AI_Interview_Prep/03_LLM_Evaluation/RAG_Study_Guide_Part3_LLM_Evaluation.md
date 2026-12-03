# RAG Interview Preparation Study Guide - Part 3: LLM Parameters & Evaluation

## Table of Contents
1. [LLM Generation Parameters](#llm-generation-parameters)
2. [Prompt Engineering](#prompt-engineering)
3. [RAG Evaluation with RAGAS](#rag-evaluation-with-ragas)
4. [LLM-as-a-Judge](#llm-as-a-judge)

---

## 1. LLM Generation Parameters

### Temperature

**Definition**: Controls randomness in token selection

**Range**: 0.0 to 2.0 (typically 0.0 to 1.0)

**How it Works**:
```
Original Probabilities:
Token A: 0.5
Token B: 0.3
Token C: 0.2

Temperature = 0.1 (Low):
Token A: 0.85  ← More deterministic
Token B: 0.10
Token C: 0.05

Temperature = 1.0 (High):
Token A: 0.45  ← More random
Token B: 0.32
Token C: 0.23
```

**Formula**:
```
P(token_i) = exp(logit_i / T) / Σ exp(logit_j / T)

Where T = temperature
```

**Use Cases**:
- **Temperature = 0**: Deterministic, factual tasks (code, math, legal)
- **Temperature = 0.3-0.5**: Balanced (Q&A, summaries)
- **Temperature = 0.7-1.0**: Creative tasks (writing, brainstorming)

**Python Example**:
```python
from openai import OpenAI

client = OpenAI()

# Deterministic response
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "What is 2+2?"}],
    temperature=0.0  # Always same answer
)

# Creative response
response = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Write a poem"}],
    temperature=0.9  # More varied outputs
)
```

### Top-P (Nucleus Sampling)

**Definition**: Samples from smallest set of tokens whose cumulative probability ≥ p

**Range**: 0.0 to 1.0

**How it Works**:
```
Token Probabilities (sorted):
Token A: 0.40
Token B: 0.30
Token C: 0.15
Token D: 0.10
Token E: 0.05

Top-P = 0.7:
Cumulative: 0.40 + 0.30 = 0.70 ✓
Sample from: {A, B} only

Top-P = 0.9:
Cumulative: 0.40 + 0.30 + 0.15 = 0.85
Add Token D: 0.85 + 0.10 = 0.95 ✓
Sample from: {A, B, C, D}
```

**Visual Representation**:
```
Probability Distribution:
|
|  ████  A (40%)
|  ███   B (30%)
|  ██    C (15%)
|  █     D (10%)
|  ▌     E (5%)
└─────────────────
   Top-P=0.7 cuts here ↑
   (includes A, B)
```

**Use Cases**:
- **Top-P = 0.1**: Very focused, deterministic
- **Top-P = 0.5-0.7**: Balanced quality
- **Top-P = 0.9-0.95**: More diverse (recommended)

### Top-K

**Definition**: Samples from top K most likely tokens

**Range**: 1 to vocabulary size

**How it Works**:
```
All Tokens (sorted by probability):
1. Token A: 0.40
2. Token B: 0.30
3. Token C: 0.15
4. Token D: 0.10
5. Token E: 0.05
...

Top-K = 3:
Sample from: {A, B, C} only
Renormalize: A=0.47, B=0.35, C=0.18
```

**Comparison with Top-P**:
- **Top-K**: Fixed number of tokens
- **Top-P**: Dynamic based on probability distribution

**Use Cases**:
- **Top-K = 1**: Greedy decoding (most likely token)
- **Top-K = 10-50**: Balanced
- **Top-K = 100+**: More diverse

### Parameter Interaction

**Order of Application**:
```
1. Temperature applied to logits
2. Top-K filters to K tokens
3. Top-P filters by cumulative probability
4. Sample from remaining tokens
```

**Common Configurations**:

| Use Case | Temperature | Top-P | Top-K |
|----------|-------------|-------|-------|
| **Code Generation** | 0.0-0.2 | 0.1 | 1-10 |
| **Q&A / RAG** | 0.0-0.3 | 0.5-0.7 | 10-40 |
| **Summarization** | 0.3-0.5 | 0.7-0.9 | 40-50 |
| **Creative Writing** | 0.7-1.0 | 0.9-0.95 | 50-100 |
| **Chatbot** | 0.5-0.7 | 0.8-0.9 | 40-50 |

**Interview Key Point**:
> "Temperature, Top-P, and Top-K are defined in the LLM generation stage, NOT in the retriever. Top-K in retrieval (number of documents) is different from Top-K in generation (number of tokens)."

---

## 2. Prompt Engineering

### Core Techniques

#### 1. Zero-Shot Prompting
**Definition**: Direct instruction without examples

```python
prompt = """
Classify the sentiment of this review as positive, negative, or neutral.

Review: "The product works well but shipping was slow."
Sentiment:
"""
```

**When to Use**: Simple, well-defined tasks

#### 2. Few-Shot Prompting
**Definition**: Provide examples before the task

```python
prompt = """
Classify the sentiment of reviews.

Review: "Amazing product! Highly recommend."
Sentiment: Positive

Review: "Terrible quality, waste of money."
Sentiment: Negative

Review: "It's okay, nothing special."
Sentiment: Neutral

Review: "The product works well but shipping was slow."
Sentiment:
"""
```

**When to Use**: Complex tasks, specific output format

**Benefits**:
- Improves accuracy by 20-40%
- Shows desired output format
- Reduces ambiguity

#### 3. Chain-of-Thought (CoT) Prompting
**Definition**: Ask model to show reasoning steps

```python
prompt = """
Question: A store has 15 apples. They sell 7 and receive 12 more. 
How many apples do they have now?

Let's solve this step by step:
1. Start with 15 apples
2. Sell 7: 15 - 7 = 8 apples
3. Receive 12: 8 + 12 = 20 apples

Answer: 20 apples

Question: A library has 45 books. They lend out 18 and receive 23 more.
How many books do they have now?

Let's solve this step by step:
"""
```

**When to Use**: Math, logic, multi-step reasoning

**Performance Improvement**: 30-50% on complex tasks

#### 4. Structured Output (JSON)

**Technique 1: Explicit Schema**
```python
prompt = """
Extract information from this text and return as JSON.

Text: "John Smith, age 35, works as a software engineer in San Francisco."

Return format:
{
  "name": "string",
  "age": number,
  "occupation": "string",
  "location": "string"
}

JSON:
"""
```

**Technique 2: Using Pydantic (Python)**
```python
from pydantic import BaseModel
from openai import OpenAI

class PersonInfo(BaseModel):
    name: str
    age: int
    occupation: str
    location: str

client = OpenAI()
response = client.beta.chat.completions.parse(
    model="gpt-4",
    messages=[{
        "role": "user",
        "content": "Extract: John Smith, age 35, software engineer in SF"
    }],
    response_format=PersonInfo
)

person = response.choices[0].message.parsed
```

### Prompt Engineering Best Practices

**1. Be Specific**
```
❌ Bad: "Summarize this"
✅ Good: "Summarize this article in 3 bullet points, focusing on key findings"
```

**2. Use Delimiters**
```python
prompt = """
Analyze the following text delimited by triple backticks.

Text: ```
{user_input}
```

Provide:
1. Main topic
2. Key points
3. Sentiment
"""
```

**3. Specify Output Format**
```python
prompt = """
List 5 benefits of exercise.

Format:
- Benefit 1
- Benefit 2
...
"""
```

**4. Add Role/Persona**
```python
prompt = """
You are an expert data scientist with 10 years of experience.
Explain gradient descent to a beginner in simple terms.
"""
```

**5. Handle Edge Cases**
```python
prompt = """
Answer the question based on the context below.

Context: {context}

Question: {question}

If the answer is not in the context, respond with:
"I don't have enough information to answer this question."

Answer:
"""
```


---

## 3. RAG Evaluation with RAGAS

### What is RAGAS?

**RAGAS** = Retrieval-Augmented Generation Assessment

**Purpose**: Framework for evaluating RAG systems using automated metrics

### Core RAGAS Metrics

#### 1. Faithfulness (Groundedness)

**Definition**: Measures if the answer is factually consistent with retrieved context

**Formula**:
```
Faithfulness = |Supported Claims| / |Total Claims|
```

**How it Works**:
1. Extract claims from generated answer
2. Check if each claim is supported by context
3. Calculate ratio

**Example**:
```
Context: "Paris is the capital of France. It has a population of 2.1 million."

Answer: "Paris is the capital of France with 2.1 million people and is known for the Eiffel Tower."

Claims:
1. "Paris is capital of France" ✓ (supported)
2. "Population is 2.1 million" ✓ (supported)
3. "Known for Eiffel Tower" ✗ (not in context)

Faithfulness = 2/3 = 0.67
```

**Python Implementation**:
```python
from ragas import evaluate
from ragas.metrics import faithfulness

# Prepare data
data = {
    "question": ["What is the capital of France?"],
    "answer": ["Paris is the capital with 2.1M people"],
    "contexts": [["Paris is the capital of France. Population: 2.1M"]],
    "ground_truth": ["Paris"]
}

# Evaluate
result = evaluate(
    dataset=data,
    metrics=[faithfulness]
)

print(f"Faithfulness Score: {result['faithfulness']}")
```

#### 2. Answer Relevancy

**Definition**: Measures how relevant the answer is to the question

**How it Works**:
1. Generate embeddings for question and answer
2. Calculate cosine similarity
3. Higher similarity = more relevant

**Example**:
```
Question: "What is the capital of France?"
Answer A: "Paris is the capital of France." → High relevancy
Answer B: "France is a country in Europe." → Low relevancy
```

**Code**:
```python
from ragas.metrics import answer_relevancy

result = evaluate(
    dataset=data,
    metrics=[answer_relevancy]
)
```

#### 3. Context Precision

**Definition**: Measures relevance of retrieved context to the question

**Formula**:
```
Context Precision = Σ (Precision@k × relevance(k)) / |Relevant Contexts|
```

**How it Works**:
- Checks if retrieved chunks are actually relevant
- Penalizes irrelevant chunks in top positions

**Example**:
```
Question: "What is RAG?"
Retrieved Contexts:
1. "RAG stands for Retrieval-Augmented Generation..." ✓ Relevant
2. "Machine learning is a subset of AI..." ✗ Irrelevant
3. "RAG combines retrieval with generation..." ✓ Relevant

Context Precision considers both relevance and ranking
```

#### 4. Context Recall

**Definition**: Measures if all necessary information was retrieved

**Formula**:
```
Context Recall = |Sentences in Ground Truth Attributable to Context| / 
                 |Total Sentences in Ground Truth|
```

**Example**:
```
Ground Truth: "Paris is the capital of France and has the Eiffel Tower."

Retrieved Context: "Paris is the capital of France."

Attributable: 1 sentence (capital)
Not Attributable: 1 sentence (Eiffel Tower)

Context Recall = 1/2 = 0.5
```

### Complete RAGAS Evaluation

```python
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall
)

# Prepare evaluation dataset
eval_data = {
    "question": [
        "What is RAG?",
        "How does vector search work?"
    ],
    "answer": [
        "RAG is Retrieval-Augmented Generation...",
        "Vector search uses embeddings..."
    ],
    "contexts": [
        ["RAG combines retrieval with generation..."],
        ["Vector databases store embeddings..."]
    ],
    "ground_truth": [
        "RAG is a technique that enhances LLMs...",
        "Vector search finds similar vectors..."
    ]
}

dataset = Dataset.from_dict(eval_data)

# Evaluate
result = evaluate(
    dataset=dataset,
    metrics=[
        faithfulness,
        answer_relevancy,
        context_precision,
        context_recall
    ]
)

# Print results
print(f"Faithfulness: {result['faithfulness']:.3f}")
print(f"Answer Relevancy: {result['answer_relevancy']:.3f}")
print(f"Context Precision: {result['context_precision']:.3f}")
print(f"Context Recall: {result['context_recall']:.3f}")
```

### RAGAS Metrics Summary

| Metric | What it Measures | Stage | Good Score |
|--------|------------------|-------|------------|
| **Faithfulness** | Answer grounded in context | Generation | > 0.8 |
| **Answer Relevancy** | Answer addresses question | Generation | > 0.7 |
| **Context Precision** | Retrieved context is relevant | Retrieval | > 0.7 |
| **Context Recall** | All needed info retrieved | Retrieval | > 0.8 |

### Additional Evaluation Metrics

#### Completeness
**Definition**: Does the answer cover all aspects of the question?

**Manual Evaluation**:
- Check if all sub-questions answered
- Verify no important details missing

#### Coherence
**Definition**: Is the answer well-organized and logical?

**Evaluation Criteria**:
- Logical flow
- Clear structure
- No contradictions

#### Conciseness
**Definition**: Is the answer appropriately brief?

**Metrics**:
- Answer length vs optimal length
- Information density

---

## 4. LLM-as-a-Judge

### What is LLM-as-a-Judge?

**Definition**: Using an LLM to evaluate outputs from another LLM

**Benefits**:
- Scalable (no human annotators needed)
- Fast (automated evaluation)
- Consistent (same criteria applied)
- Cost-effective (cheaper than humans)

**Limitations**:
- Potential biases
- Self-enhancement bias (favors own model family)
- Position bias (prefers first/last options)
- Can be gamed with prompt injection

### Evaluation Modes

**1. Binary Classification**
```python
judge_prompt = """
Evaluate if the answer contains hallucinations.

Question: {question}
Context: {context}
Answer: {answer}

Does the answer contain information not supported by the context?
Respond with only: YES or NO

Evaluation:
"""
```

**2. Likert Scale Scoring**
```python
judge_prompt = """
Rate the answer on a scale of 1-5 for:
- Relevance (1=irrelevant, 5=highly relevant)
- Accuracy (1=inaccurate, 5=accurate)
- Completeness (1=incomplete, 5=complete)

Question: {question}
Answer: {answer}

Provide scores in JSON format:
{
  "relevance": <score>,
  "accuracy": <score>,
  "completeness": <score>
}
"""
```

**3. Pairwise Comparison**
```python
judge_prompt = """
Compare two answers and choose the better one.

Question: {question}

Answer A: {answer_a}
Answer B: {answer_b}

Which answer is better? Consider:
- Accuracy
- Relevance
- Clarity

Respond with: A or B
Explanation: <brief reason>

Evaluation:
"""
```

**4. Ranked Lists**
```python
judge_prompt = """
Rank these 4 answers from best to worst.

Question: {question}

Answer 1: {answer_1}
Answer 2: {answer_2}
Answer 3: {answer_3}
Answer 4: {answer_4}

Provide ranking as: [1, 3, 2, 4]
(where position indicates rank)

Ranking:
"""
```

### Implementation Example

```python
from openai import OpenAI

client = OpenAI()

def llm_as_judge(question, answer, context):
    judge_prompt = f"""
You are an expert evaluator. Rate the following answer on a scale of 1-10.

Question: {question}
Context: {context}
Answer: {answer}

Evaluation Criteria:
1. Faithfulness: Is the answer supported by the context?
2. Relevance: Does it address the question?
3. Completeness: Does it cover all aspects?

Provide:
- Overall Score (1-10)
- Reasoning (2-3 sentences)

Format:
Score: <number>
Reasoning: <text>
"""
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": judge_prompt}],
        temperature=0.0  # Deterministic evaluation
    )
    
    return response.choices[0].message.content

# Example usage
question = "What is RAG?"
answer = "RAG is Retrieval-Augmented Generation..."
context = "RAG combines retrieval with LLM generation..."

evaluation = llm_as_judge(question, answer, context)
print(evaluation)
```

### Best Practices for LLM-as-a-Judge

**1. Use Strong Models**
- GPT-4, Claude 3, or Gemini Pro
- Weaker models less reliable as judges

**2. Clear Evaluation Criteria**
```python
criteria = """
Evaluate based on:
1. Factual Accuracy (0-10): No false information
2. Relevance (0-10): Directly answers question
3. Completeness (0-10): Covers all aspects
4. Clarity (0-10): Easy to understand

Provide score for each criterion.
"""
```

**3. Mitigate Biases**
- Randomize answer order (position bias)
- Use multiple judges (ensemble)
- Blind evaluation (hide model names)

**4. Validate with Human Evaluation**
```python
# Compare LLM judge with human ratings
human_scores = [8, 7, 9, 6, 8]
llm_scores = [7, 8, 9, 6, 7]

from scipy.stats import pearsonr
correlation, p_value = pearsonr(human_scores, llm_scores)
print(f"Correlation: {correlation:.3f}")
# Good if > 0.7
```

### LLM Judge Ensemble

**Concept**: Use multiple LLMs as judges and aggregate

```python
def ensemble_judge(question, answer, context):
    judges = ["gpt-4", "claude-3", "gemini-pro"]
    scores = []
    
    for model in judges:
        score = get_judge_score(model, question, answer, context)
        scores.append(score)
    
    # Aggregate (mean, median, or voting)
    final_score = np.mean(scores)
    return final_score
```

**Benefits**:
- Reduces individual model biases
- More robust evaluation
- Higher correlation with human judgment

**Interview Key Points**:
- RAGAS provides automated metrics for RAG evaluation
- Faithfulness and Context Recall are most critical
- LLM-as-a-Judge is scalable but has biases
- Always validate automated metrics with human evaluation
- Use ensemble methods for more reliable judgments

