# AI Developer Interview Questions - Complete Guide

## 📋 Table of Contents
1. [Machine Learning Fundamentals](#machine-learning-fundamentals)
2. [Prompt Engineering](#prompt-engineering)
3. [MLOps & Production Systems](#mlops--production-systems)
4. [LLM Engineering](#llm-engineering)
5. [Coding Challenges](#coding-challenges)
6. [System Design](#system-design)

---

## 1. Machine Learning Fundamentals

### Basic Concepts

**Q1: What is the difference between supervised, unsupervised, and reinforcement learning?**

**Answer**:
- **Supervised Learning**: Model learns from labeled data (input-output pairs)
  - Examples: Classification, Regression
  - Use cases: Spam detection, house price prediction
  
- **Unsupervised Learning**: Model finds patterns in unlabeled data
  - Examples: Clustering, Dimensionality reduction
  - Use cases: Customer segmentation, anomaly detection
  
- **Reinforcement Learning**: Agent learns by interacting with environment
  - Examples: Q-learning, Policy gradients
  - Use cases: Game playing, robotics, recommendation systems

**Q2: Explain overfitting and how to prevent it**

**Answer**:
Overfitting occurs when a model learns training data too well, including noise, resulting in poor generalization.

**Prevention techniques**:
1. **Regularization**: L1 (Lasso), L2 (Ridge)
2. **Cross-validation**: K-fold validation
3. **Early stopping**: Stop training when validation error increases
4. **Dropout**: Randomly drop neurons during training
5. **Data augmentation**: Increase training data variety
6. **Ensemble methods**: Combine multiple models
7. **Reduce model complexity**: Fewer parameters

**Q3: What is bias-variance tradeoff?**

**Answer**:
- **Bias**: Error from wrong assumptions (underfitting)
  - High bias = model too simple
  
- **Variance**: Error from sensitivity to training data (overfitting)
  - High variance = model too complex

**Tradeoff**: 
```
Total Error = Bias² + Variance + Irreducible Error

Low Bias + High Variance = Overfitting
High Bias + Low Variance = Underfitting
Goal: Balance both
```

**Q4: Explain gradient descent and its variants**

**Answer**:

**Gradient Descent**: Optimization algorithm to minimize loss function

**Variants**:

1. **Batch Gradient Descent**
   - Uses entire dataset
   - Slow but stable
   - Formula: `θ = θ - α∇J(θ)`

2. **Stochastic Gradient Descent (SGD)**
   - Uses one sample at a time
   - Fast but noisy
   - Better for large datasets

3. **Mini-batch Gradient Descent**
   - Uses small batches (32, 64, 128)
   - Balance of speed and stability
   - Most commonly used

4. **Adam (Adaptive Moment Estimation)**
   - Combines momentum and RMSprop
   - Adaptive learning rates
   - Default choice for deep learning

**Q5: What are neural networks and how do they work?**

**Answer**:

Neural networks are computing systems inspired by biological neural networks.

**Components**:
1. **Input Layer**: Receives features
2. **Hidden Layers**: Process information
3. **Output Layer**: Produces predictions
4. **Weights**: Connection strengths
5. **Activation Functions**: Introduce non-linearity

**How they work**:
```
1. Forward Propagation:
   - Input → Hidden layers → Output
   - Each neuron: activation(Σ(weight × input) + bias)

2. Loss Calculation:
   - Compare prediction with actual

3. Backpropagation:
   - Calculate gradients
   - Update weights using gradient descent

4. Repeat until convergence
```

**Common Activation Functions**:
- **ReLU**: max(0, x) - Most common
- **Sigmoid**: 1/(1+e^-x) - Binary classification
- **Tanh**: (e^x - e^-x)/(e^x + e^-x) - Centered at 0
- **Softmax**: Multi-class classification

---

## 2. Prompt Engineering

### Core Concepts

**Q6: What is prompt engineering?**

**Answer**:
Prompt engineering is the practice of designing and optimizing text inputs (prompts) to guide AI models toward desired outputs.

**Key aspects**:
1. **Clarity**: Clear, specific instructions
2. **Context**: Relevant background information
3. **Format**: Desired output structure
4. **Examples**: Few-shot learning
5. **Constraints**: Boundaries and limitations

**Q7: Explain different prompting techniques**

**Answer**:

**1. Zero-Shot Prompting**
```
Prompt: "Classify the sentiment: 'This product is amazing!'"
No examples provided
```

**2. Few-Shot Prompting**
```
Prompt: 
"Classify sentiment:
'Great product!' → Positive
'Terrible quality' → Negative
'It's okay' → Neutral
'Best purchase ever!' → ?"
```

**3. Chain-of-Thought (CoT)**
```
Prompt: "Let's solve this step by step:
1. First, identify...
2. Then, calculate...
3. Finally, conclude..."
```

**4. ReAct (Reasoning + Acting)**
```
Thought: I need to find...
Action: Search for...
Observation: Found...
Thought: Now I should...
```

**5. Self-Consistency**
```
Generate multiple reasoning paths
Select most consistent answer
```

**Q8: How do you handle prompt injection attacks?**

**Answer**:

**Prompt Injection**: Malicious inputs that manipulate model behavior

**Prevention strategies**:

1. **Input Sanitization**
```python
def sanitize_input(user_input):
    # Remove special characters
    cleaned = re.sub(r'[<>{}]', '', user_input)
    # Limit length
    cleaned = cleaned[:1000]
    return cleaned
```

2. **Prompt Isolation**
```python
system_prompt = "You are a helpful assistant."
user_input = sanitize_input(user_input)
# Keep system and user prompts separate
```

3. **Output Validation**
```python
def validate_output(response):
    # Check for sensitive data
    # Verify format
    # Ensure appropriate content
    return is_valid
```

4. **Rate Limiting**: Prevent abuse
5. **Monitoring**: Log suspicious patterns
6. **Instruction Hierarchy**: System > User prompts

**Q9: How do you optimize prompts for better performance?**

**Answer**:

**Optimization strategies**:

1. **Be Specific**
```
❌ "Summarize this"
✅ "Summarize this article in 3 bullet points, focusing on key findings"
```

2. **Provide Context**
```
"You are an expert data scientist with 10 years of experience.
Explain gradient descent to a beginner."
```

3. **Use Delimiters**
```
"Analyze the text between triple backticks:
```
{user_input}
```
"
```

4. **Specify Format**
```
"Return response as JSON:
{
  "summary": "...",
  "key_points": ["...", "..."],
  "sentiment": "positive/negative/neutral"
}"
```

5. **Iterative Refinement**
- Test with examples
- Measure performance
- Adjust based on results
- A/B test variations

**Q10: What are common prompt engineering mistakes?**

**Answer**:

**Common mistakes**:

1. **Vague Instructions**
   - Problem: "Make it better"
   - Solution: "Improve clarity by adding examples"

2. **No Output Format**
   - Problem: Inconsistent responses
   - Solution: Specify JSON schema

3. **Missing Context**
   - Problem: Generic answers
   - Solution: Provide relevant background

4. **Too Complex**
   - Problem: Model confusion
   - Solution: Break into steps

5. **No Error Handling**
   - Problem: Unexpected inputs fail
   - Solution: Add fallback instructions

6. **Ignoring Token Limits**
   - Problem: Truncated responses
   - Solution: Chunk long inputs



---

## 3. MLOps & Production Systems

### Deployment & Monitoring

**Q11: What is MLOps and why is it important?**

**Answer**:

**MLOps** (Machine Learning Operations) is a set of practices for deploying, managing, and monitoring ML models in production.

**Key components**:
1. **CI/CD for ML**: Automated training and deployment
2. **Model Versioning**: Track model iterations
3. **Monitoring**: Performance tracking
4. **Data Management**: Pipeline automation
5. **Reproducibility**: Consistent results

**Why important**:
- Faster deployment cycles
- Reliable model performance
- Easier collaboration
- Scalability
- Compliance and governance

**Q12: How do you monitor ML models in production?**

**Answer**:

**Monitoring strategies**:

**1. Performance Metrics**
```python
# Track key metrics
metrics = {
    'accuracy': 0.95,
    'latency_ms': 50,
    'throughput': 1000,  # requests/sec
    'error_rate': 0.01
}
```

**2. Data Drift Detection**
```python
from scipy.stats import ks_2samp

def detect_drift(reference_data, current_data):
    """Kolmogorov-Smirnov test for distribution shift"""
    statistic, p_value = ks_2samp(reference_data, current_data)
    return p_value < 0.05  # Drift detected
```

**3. Model Drift Detection**
```python
def detect_model_drift(predictions, actuals, threshold=0.05):
    """Monitor prediction accuracy over time"""
    current_accuracy = accuracy_score(actuals, predictions)
    baseline_accuracy = 0.95
    
    if current_accuracy < baseline_accuracy - threshold:
        alert("Model drift detected!")
```

**4. Logging & Alerting**
```python
import logging

logging.info(f"Prediction: {prediction}, Confidence: {confidence}")

if confidence < 0.7:
    alert("Low confidence prediction")
```

**Tools**: Prometheus, Grafana, MLflow, Weights & Biases

**Q13: Explain CI/CD for machine learning**

**Answer**:

**CI/CD for ML** differs from traditional software:

**Continuous Integration**:
1. **Code Testing**: Unit tests for data processing
2. **Data Validation**: Schema checks, quality tests
3. **Model Testing**: Performance benchmarks

**Continuous Deployment**:
1. **Model Training**: Automated retraining
2. **Model Validation**: A/B testing
3. **Gradual Rollout**: Canary deployment

**Pipeline Example**:
```yaml
# .github/workflows/ml-pipeline.yml
name: ML Pipeline

on: [push]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - name: Run tests
        run: pytest tests/
      
      - name: Validate data
        run: python validate_data.py
  
  train:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Train model
        run: python train.py
      
      - name: Evaluate model
        run: python evaluate.py
  
  deploy:
    needs: train
    runs-on: ubuntu-latest
    steps:
      - name: Deploy to staging
        run: python deploy.py --env staging
      
      - name: Run integration tests
        run: python integration_tests.py
      
      - name: Deploy to production
        run: python deploy.py --env production
```

**Q14: How do you handle model versioning?**

**Answer**:

**Model versioning strategies**:

**1. Semantic Versioning**
```
v1.2.3
│ │ │
│ │ └─ Patch: Bug fixes
│ └─── Minor: New features (backward compatible)
└───── Major: Breaking changes
```

**2. Using MLflow**
```python
import mlflow

# Log model
with mlflow.start_run():
    mlflow.log_param("learning_rate", 0.01)
    mlflow.log_metric("accuracy", 0.95)
    mlflow.sklearn.log_model(model, "model")
    
# Load specific version
model = mlflow.sklearn.load_model("models:/my_model/1")
```

**3. Model Registry**
```python
# Register model
mlflow.register_model(
    model_uri="runs:/abc123/model",
    name="fraud_detection_model"
)

# Transition to production
client.transition_model_version_stage(
    name="fraud_detection_model",
    version=3,
    stage="Production"
)
```

**4. Metadata Tracking**
```python
model_metadata = {
    'version': '1.2.0',
    'training_date': '2024-01-15',
    'dataset_version': 'v3',
    'hyperparameters': {...},
    'metrics': {'accuracy': 0.95},
    'features': ['feature1', 'feature2']
}
```

**Q15: What is A/B testing for ML models?**

**Answer**:

**A/B Testing**: Compare two model versions in production

**Implementation**:

```python
import random

def route_to_model(user_id):
    """Route 50% traffic to each model"""
    if hash(user_id) % 2 == 0:
        return model_a.predict(features)
    else:
        return model_b.predict(features)

# Track metrics
def log_prediction(model_version, prediction, actual, latency):
    metrics_db.insert({
        'model': model_version,
        'prediction': prediction,
        'actual': actual,
        'latency': latency,
        'timestamp': datetime.now()
    })

# Analyze results
def compare_models():
    model_a_accuracy = calculate_accuracy('model_a')
    model_b_accuracy = calculate_accuracy('model_b')
    
    # Statistical significance test
    p_value = ttest_ind(model_a_results, model_b_results)
    
    if p_value < 0.05 and model_b_accuracy > model_a_accuracy:
        promote_model('model_b')
```

**Best practices**:
- Run for sufficient time (statistical significance)
- Monitor both performance and business metrics
- Use gradual rollout (10% → 50% → 100%)
- Have rollback plan

---

## 4. LLM Engineering

### Advanced LLM Topics

**Q16: Explain the transformer architecture**

**Answer**:

**Transformer**: Neural network architecture for sequence processing

**Key components**:

**1. Self-Attention Mechanism**
```
Attention(Q, K, V) = softmax(QK^T / √d_k)V

Where:
Q = Query matrix
K = Key matrix
V = Value matrix
d_k = Dimension of keys
```

**2. Multi-Head Attention**
- Multiple attention mechanisms in parallel
- Captures different aspects of relationships

**3. Position Encoding**
- Adds position information to embeddings
- Sine/cosine functions

**4. Feed-Forward Networks**
- Two linear transformations with ReLU

**5. Layer Normalization**
- Stabilizes training

**Architecture**:
```
Input Embedding
    ↓
+ Positional Encoding
    ↓
[Encoder Block] × N
    ├─ Multi-Head Attention
    ├─ Add & Norm
    ├─ Feed Forward
    └─ Add & Norm
    ↓
[Decoder Block] × N
    ├─ Masked Multi-Head Attention
    ├─ Add & Norm
    ├─ Cross Attention (Encoder-Decoder)
    ├─ Add & Norm
    ├─ Feed Forward
    └─ Add & Norm
    ↓
Linear + Softmax
    ↓
Output
```

**Q17: What is fine-tuning and when should you use it?**

**Answer**:

**Fine-tuning**: Adapting pre-trained model to specific task

**Types**:

**1. Full Fine-Tuning**
- Update all model parameters
- Requires significant compute
- Best for large datasets

**2. Parameter-Efficient Fine-Tuning (PEFT)**

**LoRA (Low-Rank Adaptation)**:
```python
from peft import LoraConfig, get_peft_model

config = LoraConfig(
    r=8,  # Rank
    lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.1
)

model = get_peft_model(base_model, config)
# Only trains ~0.1% of parameters
```

**3. Prompt Tuning**
- Learn soft prompts
- Freeze model weights

**When to use**:
- ✅ Domain-specific language (legal, medical)
- ✅ Specific writing style/tone
- ✅ Task-specific performance
- ✅ Have quality training data
- ❌ Frequently changing knowledge (use RAG)
- ❌ Need explainability (use RAG)

**Q18: How do you reduce LLM hallucinations?**

**Answer**:

**Hallucination**: Model generates false or nonsensical information

**Mitigation strategies**:

**1. Retrieval-Augmented Generation (RAG)**
```python
# Ground responses in factual data
context = retrieve_relevant_docs(query)
prompt = f"Based on: {context}\nAnswer: {query}"
```

**2. Temperature Control**
```python
# Lower temperature = more deterministic
response = llm.generate(
    prompt=prompt,
    temperature=0.1  # vs 0.7 for creative tasks
)
```

**3. Prompt Engineering**
```python
prompt = """
Answer based ONLY on the provided context.
If the answer is not in the context, say "I don't have enough information."

Context: {context}
Question: {question}
"""
```

**4. Output Validation**
```python
def validate_response(response, context):
    # Check if claims are supported
    claims = extract_claims(response)
    for claim in claims:
        if not is_supported_by(claim, context):
            return False
    return True
```

**5. Ensemble Methods**
```python
# Multiple models/prompts, consensus
responses = [model1.generate(), model2.generate(), model3.generate()]
final_answer = majority_vote(responses)
```

**6. Fine-tuning on Factual Data**
- Train on verified information
- Penalize hallucinations

**Q19: Explain token economics in LLMs**

**Answer**:

**Tokens**: Basic units of text (words, subwords, characters)

**Token Economics**:

**1. Token Counting**
```python
import tiktoken

encoding = tiktoken.encoding_for_model("gpt-4")
tokens = encoding.encode("Hello, world!")
num_tokens = len(tokens)  # ~3 tokens
```

**2. Cost Calculation**
```python
# GPT-4 pricing (example)
INPUT_COST_PER_1K = 0.03  # $0.03 per 1K tokens
OUTPUT_COST_PER_1K = 0.06  # $0.06 per 1K tokens

def calculate_cost(input_tokens, output_tokens):
    input_cost = (input_tokens / 1000) * INPUT_COST_PER_1K
    output_cost = (output_tokens / 1000) * OUTPUT_COST_PER_1K
    return input_cost + output_cost
```

**3. Optimization Strategies**
```python
# Reduce prompt size
def optimize_prompt(long_prompt):
    # Remove unnecessary context
    # Use abbreviations
    # Compress examples
    return compressed_prompt

# Batch requests
def batch_process(queries):
    # Process multiple queries in one call
    combined_prompt = "\n".join(queries)
    return llm.generate(combined_prompt)

# Cache responses
@lru_cache(maxsize=1000)
def cached_generate(prompt):
    return llm.generate(prompt)
```

**4. Context Window Management**
```python
MAX_TOKENS = 4096

def manage_context(conversation_history, new_message):
    total_tokens = count_tokens(conversation_history + new_message)
    
    if total_tokens > MAX_TOKENS:
        # Truncate old messages
        conversation_history = truncate_history(conversation_history)
    
    return conversation_history + new_message
```

**Q20: What are embedding models and how do you choose one?**

**Answer**:

**Embedding Models**: Convert text to dense vector representations

**Selection criteria**:

**1. Dimension Size**
```
Small (256-384): Fast, less storage, good for simple tasks
Medium (768): Balanced, most common
Large (1536-4096): Better accuracy, more expensive
```

**2. Performance Metrics**
- MTEB (Massive Text Embedding Benchmark) score
- Task-specific evaluation

**3. Domain Specificity**
```python
# General purpose
model = "text-embedding-ada-002"  # OpenAI

# Code-specific
model = "code-embedding-ada-002"

# Multilingual
model = "multilingual-e5-large"
```

**4. Cost & Latency**
```python
# Compare options
options = {
    'openai-ada-002': {'cost': 0.0001, 'latency': 50, 'dim': 1536},
    'cohere-embed': {'cost': 0.0001, 'latency': 40, 'dim': 1024},
    'sentence-transformers': {'cost': 0, 'latency': 20, 'dim': 768}
}
```

**5. Evaluation**
```python
def evaluate_embedding_model(model, test_queries, relevant_docs):
    embeddings = model.encode(test_queries)
    
    # Calculate metrics
    recall_at_5 = calculate_recall(embeddings, relevant_docs, k=5)
    mrr = calculate_mrr(embeddings, relevant_docs)
    
    return {'recall@5': recall_at_5, 'mrr': mrr}
```

