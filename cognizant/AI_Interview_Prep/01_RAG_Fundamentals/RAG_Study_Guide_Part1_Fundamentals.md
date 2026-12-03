# RAG Interview Preparation Study Guide - Part 1: Fundamentals

## Table of Contents
1. [RAG Architecture Overview](#rag-architecture-overview)
2. [Vector Similarity Metrics](#vector-similarity-metrics)
3. [Embedding Models](#embedding-models)
4. [Chunking Strategies](#chunking-strategies)

---

## 1. RAG Architecture Overview

### What is RAG?

**Retrieval-Augmented Generation (RAG)** is a technique that enhances Large Language Models by retrieving relevant information from external knowledge bases before generating responses.

### Core Components

```
┌─────────────────────────────────────────────────────────────┐
│                    RAG ARCHITECTURE                          │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  1. INDEXING PHASE                                           │
│     ┌──────────────┐    ┌──────────────┐    ┌────────────┐ │
│     │  Documents   │───▶│   Chunking   │───▶│ Embeddings │ │
│     └──────────────┘    └──────────────┘    └────────────┘ │
│                                                      │        │
│                                                      ▼        │
│                                              ┌────────────┐  │
│                                              │  Vector DB │  │
│                                              └────────────┘  │
│                                                               │
│  2. RETRIEVAL PHASE                                          │
│     ┌──────────────┐    ┌──────────────┐    ┌────────────┐ │
│     │ User Query   │───▶│Query Embedding│───▶│Similarity  │ │
│     └──────────────┘    └──────────────┘    │  Search    │ │
│                                              └────────────┘ │
│                                                      │        │
│                                                      ▼        │
│                                              ┌────────────┐  │
│                                              │  Top K     │  │
│                                              │ Documents  │  │
│                                              └────────────┘  │
│                                                               │
│  3. GENERATION PHASE                                         │
│     ┌──────────────┐    ┌──────────────┐    ┌────────────┐ │
│     │Retrieved Docs│───▶│   Prompt     │───▶│    LLM     │ │
│     │  + Query     │    │ Construction │    │ Generation │ │
│     └──────────────┘    └──────────────┘    └────────────┘ │
│                                                      │        │
│                                                      ▼        │
│                                              ┌────────────┐  │
│                                              │  Response  │  │
│                                              └────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Key Benefits of RAG

1. **Dynamic Knowledge Updates**: Update knowledge base without retraining
2. **Reduced Hallucinations**: Grounds responses in factual data
3. **Cost-Effective**: Cheaper than fine-tuning for knowledge updates
4. **Explainability**: Can trace answers back to source documents
5. **Domain Specificity**: Access to private/proprietary data

### RAG vs Fine-Tuning Comparison

| Aspect | RAG | Fine-Tuning |
|--------|-----|-------------|
| **Knowledge Updates** | Easy - just update documents | Requires retraining |
| **Cost** | Lower operational cost | High computational cost |
| **Explainability** | High - can cite sources | Low - knowledge embedded |
| **Accuracy** | Good for factual queries | Better for style/tone |
| **Latency** | Slightly higher (retrieval) | Lower (direct inference) |
| **Use Case** | Frequently changing data | Stable domain knowledge |

**When to use RAG:**
- Knowledge changes frequently
- Need source attribution
- Working with large document collections
- Cost is a concern

**When to use Fine-Tuning:**
- Need specific writing style/tone
- Static domain knowledge
- Inference speed critical
- Have resources for retraining

---

## 2. Vector Similarity Metrics

### Cosine Similarity

**Definition**: Measures the angle between two vectors, normalized by magnitude.

**Formula**:
```
cosine_similarity(A, B) = (A · B) / (||A|| × ||B||)

Where:
- A · B = dot product
- ||A|| = magnitude of vector A
- ||B|| = magnitude of vector B
```

**Range**: -1 to +1
- 1 = identical direction
- 0 = orthogonal (perpendicular)
- -1 = opposite direction

**Visual Representation**:
```
        Vector A
          ↗
         /
        /  θ (angle)
       /
      /________→ Vector B
      
Cosine Similarity = cos(θ)
```

**Advantages**:
- Normalized - not affected by vector magnitude
- Good for text embeddings (document length doesn't matter)
- Computationally efficient for sparse vectors

**Python Example**:
```python
import numpy as np

def cosine_similarity(vec_a, vec_b):
    dot_product = np.dot(vec_a, vec_b)
    norm_a = np.linalg.norm(vec_a)
    norm_b = np.linalg.norm(vec_b)
    return dot_product / (norm_a * norm_b)

# Example
vec1 = np.array([1, 2, 3])
vec2 = np.array([4, 5, 6])
similarity = cosine_similarity(vec1, vec2)
print(f"Cosine Similarity: {similarity:.4f}")
```


### Dot Product

**Definition**: Sum of element-wise multiplication of two vectors.

**Formula**:
```
dot_product(A, B) = A₁B₁ + A₂B₂ + ... + AₙBₙ
                  = ||A|| × ||B|| × cos(θ)
```

**Range**: -∞ to +∞

**Characteristics**:
- Considers both angle AND magnitude
- Larger vectors have higher dot products
- Not normalized

**When to Use**:
- When magnitude matters (e.g., popularity in recommendations)
- Normalized embeddings (then equivalent to cosine)
- Faster computation (no division needed)

**Comparison Table**:

| Metric | Normalized | Magnitude Sensitive | Use Case |
|--------|-----------|---------------------|----------|
| **Cosine Similarity** | Yes | No | Text similarity, semantic search |
| **Dot Product** | No | Yes | Recommendation systems, normalized embeddings |
| **Euclidean Distance** | No | Yes | Spatial data, clustering |

**Key Interview Point**: 
> "Cosine similarity focuses on direction (angle), while dot product considers both direction and magnitude. For text embeddings where document length varies, cosine similarity is preferred."

---

## 3. Embedding Models

### Google's Text-Embedding-Gecko

**Specifications**:
- **Dimensions**: 768 (standard) or 256 (compact)
- **Max Input**: 2048 tokens
- **Performance**: 66.31 average score on MTEB benchmark
- **Use Case**: General-purpose text embeddings

**Key Features**:
1. Distilled from large language models
2. Supports Matryoshka Representation Learning (MRL)
3. Efficient for production use
4. Good balance of accuracy and speed

### Choosing an Embedding Model

**Decision Factors**:

1. **Task Type**
   - General text: text-embedding-gecko
   - Code: code-embedding models
   - Multilingual: multilingual-e5

2. **Performance Requirements**
   - Accuracy: Larger dimensions (768, 1536)
   - Speed: Smaller dimensions (256, 384)
   - Storage: Consider dimension size

3. **Cost Considerations**
   - API costs per token
   - Storage costs (dimension × number of vectors)
   - Compute costs for similarity search

4. **Evaluation Metrics**
   - Test on your specific data
   - Measure: Recall@K, Precision@K, MRR

**Embedding Model Comparison**:

| Model | Dimensions | MTEB Score | Best For |
|-------|-----------|------------|----------|
| text-embedding-gecko | 768 | 66.31 | General purpose |
| text-embedding-004 | 768 | ~67 | Latest Google model |
| OpenAI ada-002 | 1536 | 61.0 | OpenAI ecosystem |
| Cohere embed-v3 | 1024 | 64.5 | Multilingual |

**Python Example - Using Vertex AI**:
```python
from vertexai.language_models import TextEmbeddingModel

# Initialize model
model = TextEmbeddingModel.from_pretrained("textembedding-gecko@003")

# Generate embeddings
texts = ["This is a sample document", "Another example text"]
embeddings = model.get_embeddings(texts)

for idx, embedding in enumerate(embeddings):
    print(f"Text {idx}: {len(embedding.values)} dimensions")
    print(f"First 5 values: {embedding.values[:5]}")
```

---

## 4. Chunking Strategies

### Why Chunking Matters

**Problem**: LLMs have context window limits, and large documents need to be split.

**Impact**: Chunking strategy can improve retrieval accuracy by **40-70%** according to recent benchmarks.

### Optimal Chunk Sizes (Research-Based)

**General Guidelines**:
- **Small chunks (128-256 tokens)**: Factual queries, precise answers
- **Medium chunks (400-512 tokens)**: Balanced approach (recommended baseline)
- **Large chunks (512-1024 tokens)**: Complex analytical questions

**Overlap Recommendations**:
- **Standard**: 10-20% of chunk size
- **High context**: 20-50% overlap
- **Example**: 512 token chunks with 100-200 token overlap

### Chunking Strategies

#### 1. Fixed-Size Chunking
```python
def fixed_size_chunking(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks
```

**Pros**: Simple, fast, predictable
**Cons**: May split sentences/paragraphs awkwardly

#### 2. Recursive Character Splitting (LangChain)
```python
from langchain.text_splitter import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=200,
    separators=["\n\n", "\n", ". ", " ", ""]
)

chunks = text_splitter.split_text(document_text)
```

**Pros**: Respects natural boundaries
**Cons**: Variable chunk sizes

#### 3. Semantic Chunking
```python
# Conceptual approach
def semantic_chunking(text, embedding_model):
    sentences = split_into_sentences(text)
    embeddings = [embedding_model.embed(s) for s in sentences]
    
    chunks = []
    current_chunk = [sentences[0]]
    
    for i in range(1, len(sentences)):
        similarity = cosine_similarity(
            embeddings[i-1], 
            embeddings[i]
        )
        
        if similarity < threshold:  # New topic
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentences[i]]
        else:
            current_chunk.append(sentences[i])
    
    return chunks
```

**Pros**: Maintains semantic coherence
**Cons**: Computationally expensive, variable sizes

### Chunking Best Practices

**Production Recommendations**:

1. **Start with baseline**: 400-512 tokens, 10-20% overlap
2. **Test on your data**: Different content types need different strategies
3. **Preserve structure**: Keep tables, code blocks, lists intact
4. **Add metadata**: Store source, page number, section headers
5. **Monitor performance**: Track retrieval accuracy metrics

**Chunk Size Decision Tree**:
```
Is your content structured (code, tables)?
├─ Yes → Use document-aware chunking
└─ No → Is it technical documentation?
    ├─ Yes → Use 512-800 tokens
    └─ No → Is it conversational?
        ├─ Yes → Use 256-400 tokens
        └─ No → Use 400-512 tokens (default)
```

**Interview Key Points**:
- Chunk size depends on: content type, query complexity, embedding model context window
- Overlap prevents context loss at boundaries
- Semantic chunking improves accuracy but costs more
- Always test on actual data - no one-size-fits-all

