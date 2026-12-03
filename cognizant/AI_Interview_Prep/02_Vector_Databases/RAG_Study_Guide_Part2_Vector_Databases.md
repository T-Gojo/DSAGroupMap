# RAG Interview Preparation Study Guide - Part 2: Vector Databases & Retrieval

## Table of Contents
1. [Vector Databases vs Traditional Databases](#vector-databases-vs-traditional-databases)
2. [Vector Database Options](#vector-database-options)
3. [Retrieval Strategies](#retrieval-strategies)
4. [Hybrid Search & Re-ranking](#hybrid-search--re-ranking)

---

## 1. Vector Databases vs Traditional Databases

### Why Not SQL/NoSQL for Vectors?

**The Problem**: Traditional databases are optimized for exact matches, not similarity search.

### Performance Comparison

| Operation | SQL Database | Vector Database |
|-----------|--------------|-----------------|
| **Exact Match** | O(log n) with index | O(log n) |
| **Similarity Search** | O(n) - full scan | O(log n) - ANN |
| **Scalability** | Millions of rows | Billions of vectors |
| **Query Type** | WHERE id = 123 | Find similar to vector X |

### Technical Differences

#### SQL/NoSQL Approach
```sql
-- Hypothetical similarity search in SQL
SELECT id, text, 
  (vector[1]*query[1] + vector[2]*query[2] + ...) / 
  (SQRT(vector[1]^2 + ...) * SQRT(query[1]^2 + ...)) as similarity
FROM documents
ORDER BY similarity DESC
LIMIT 10;

-- Problem: Calculates distance to EVERY vector (O(n))
```

#### Vector Database Approach
```python
# Uses specialized indexing (HNSW, IVF, etc.)
results = vector_db.search(
    query_vector=query_embedding,
    top_k=10,
    metric="cosine"
)
# Uses ANN algorithms: O(log n) or better
```

### Indexing Algorithms

**1. HNSW (Hierarchical Navigable Small World)**
```
Layer 2:  A ←→ B
          ↓    ↓
Layer 1:  A ←→ C ←→ B ←→ D
          ↓    ↓    ↓    ↓
Layer 0:  A-C-E-B-F-D-G-H

Search: Start at top layer, navigate down
Speed: O(log n)
Accuracy: 95-99%
```

**2. IVF (Inverted File Index)**
- Clusters vectors into groups
- Search only relevant clusters
- Faster but less accurate than HNSW

**3. Product Quantization**
- Compresses vectors
- Reduces memory usage
- Slight accuracy trade-off

### PostgreSQL with pgvector Extension

**When to Use**:
- Small to medium datasets (< 100M vectors)
- Already using PostgreSQL
- Need ACID transactions with vectors
- Cost-sensitive projects

**Setup Example**:
```sql
-- Enable extension
CREATE EXTENSION vector;

-- Create table with vector column
CREATE TABLE documents (
  id SERIAL PRIMARY KEY,
  content TEXT,
  embedding VECTOR(768)
);

-- Create index for fast similarity search
CREATE INDEX ON documents 
USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 100);

-- Query similar vectors
SELECT id, content, 
  1 - (embedding <=> query_vector) as similarity
FROM documents
ORDER BY embedding <=> query_vector
LIMIT 10;
```

**Limitations**:
- Not optimized for billion-scale vectors
- Slower than purpose-built vector DBs
- Limited to specific distance metrics

### Vector Database Features

**Essential Features**:
1. **Approximate Nearest Neighbor (ANN) Search**
2. **Metadata Filtering**
3. **Hybrid Search** (keyword + vector)
4. **Scalability** (horizontal scaling)
5. **Real-time Updates**
6. **Multiple Distance Metrics**

**Interview Key Point**:
> "Traditional databases use B-tree indexes for exact matches (O(log n)). Vector databases use ANN algorithms like HNSW for similarity search, achieving sub-linear time complexity even with billions of vectors."

---

## 2. Vector Database Options

### Vertex AI Vector Search (GCP)

**Specifications**:
- **Scale**: Billions of vectors
- **Latency**: < 50ms for 10M vectors
- **Integration**: Native GCP integration
- **Pricing**: Pay per query + storage

**Architecture**:
```
┌─────────────────────────────────────────┐
│     Vertex AI Vector Search             │
├─────────────────────────────────────────┤
│                                          │
│  ┌──────────────┐    ┌──────────────┐  │
│  │   Index      │    │  Deployed    │  │
│  │  (Storage)   │───▶│   Endpoint   │  │
│  └──────────────┘    └──────────────┘  │
│         │                    │          │
│         │                    │          │
│    [Embeddings]         [Queries]      │
│                                          │
└─────────────────────────────────────────┘
```

**Python Example**:
```python
from google.cloud import aiplatform

# Initialize
aiplatform.init(project="your-project", location="us-central1")

# Create index
index = aiplatform.MatchingEngineIndex.create_tree_ah_index(
    display_name="my-index",
    dimensions=768,
    approximate_neighbors_count=10,
    distance_measure_type="COSINE_DISTANCE"
)

# Deploy endpoint
endpoint = aiplatform.MatchingEngineIndexEndpoint.create(
    display_name="my-endpoint"
)

endpoint.deploy_index(
    index=index,
    deployed_index_id="deployed_index_id"
)

# Query
response = endpoint.find_neighbors(
    deployed_index_id="deployed_index_id",
    queries=[query_embedding],
    num_neighbors=10
)
```

### Pinecone

**Pros**:
- Fully managed
- Easy to use
- Good documentation
- Serverless option

**Cons**:
- Can be expensive at scale
- Vendor lock-in

### Weaviate

**Pros**:
- Open source
- Hybrid search built-in
- GraphQL API
- Multi-modal support

**Cons**:
- Self-hosting complexity
- Smaller community

### Comparison Matrix

| Feature | Vertex AI | Pinecone | Weaviate | pgvector |
|---------|-----------|----------|----------|----------|
| **Scale** | Billions | Billions | Millions | Millions |
| **Managed** | Yes | Yes | Optional | No |
| **Cost** | Medium | High | Low-Medium | Low |
| **Hybrid Search** | No | Yes | Yes | Limited |
| **Open Source** | No | No | Yes | Yes |
| **Best For** | GCP users | Ease of use | Flexibility | PostgreSQL users |


---

## 3. Retrieval Strategies

### Basic Retrieval Parameters

#### Top K
**Definition**: Number of most similar documents to retrieve

**Where Defined**: In the retriever, NOT the LLM

```python
# Correct - defined in retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 10}  # Top K here
)

# LLM parameters are separate
llm = ChatOpenAI(
    temperature=0.7,  # LLM parameter
    top_p=0.9        # LLM parameter
)
```

**Choosing K**:
- Too small (k=1-3): May miss relevant context
- Too large (k=20+): Noise, exceeds context window
- **Recommended**: k=5-10 for most use cases

#### Search Types

**1. Similarity Search**
```python
# Returns top K most similar
results = vector_store.similarity_search(
    query="What is RAG?",
    k=5
)
```

**2. Similarity Search with Score**
```python
# Returns documents with similarity scores
results = vector_store.similarity_search_with_score(
    query="What is RAG?",
    k=5
)
# [(doc1, 0.95), (doc2, 0.87), ...]
```

**3. MMR (Maximal Marginal Relevance)**
```python
# Balances relevance and diversity
results = vector_store.max_marginal_relevance_search(
    query="What is RAG?",
    k=5,
    fetch_k=20,  # Fetch more, then diversify
    lambda_mult=0.5  # 0=diversity, 1=relevance
)
```

**4. Threshold-Based Retrieval**
```python
# Only return results above threshold
results = vector_store.similarity_search_with_relevance_scores(
    query="What is RAG?",
    k=10,
    score_threshold=0.7  # Only scores > 0.7
)
```

### Retrieval Evaluation Metrics

#### Recall@K
**Definition**: Percentage of relevant documents in top K results

```python
def recall_at_k(retrieved_docs, relevant_docs, k):
    retrieved_k = set(retrieved_docs[:k])
    relevant_set = set(relevant_docs)
    return len(retrieved_k & relevant_set) / len(relevant_set)

# Example
retrieved = ["doc1", "doc2", "doc3", "doc4", "doc5"]
relevant = ["doc1", "doc3", "doc6"]
recall = recall_at_k(retrieved, relevant, k=5)
# Result: 2/3 = 0.667 (found 2 out of 3 relevant docs)
```

#### Precision@K
**Definition**: Percentage of retrieved documents that are relevant

```python
def precision_at_k(retrieved_docs, relevant_docs, k):
    retrieved_k = set(retrieved_docs[:k])
    relevant_set = set(relevant_docs)
    return len(retrieved_k & relevant_set) / k

# Example
precision = precision_at_k(retrieved, relevant, k=5)
# Result: 2/5 = 0.4 (2 relevant out of 5 retrieved)
```

#### Mean Reciprocal Rank (MRR)
**Definition**: Average of reciprocal ranks of first relevant document

```python
def mrr(queries_results, relevant_docs):
    reciprocal_ranks = []
    for query_results in queries_results:
        for rank, doc in enumerate(query_results, 1):
            if doc in relevant_docs:
                reciprocal_ranks.append(1.0 / rank)
                break
    return sum(reciprocal_ranks) / len(reciprocal_ranks)

# Example
# Query 1: relevant doc at position 2 → 1/2 = 0.5
# Query 2: relevant doc at position 1 → 1/1 = 1.0
# Query 3: relevant doc at position 3 → 1/3 = 0.333
# MRR = (0.5 + 1.0 + 0.333) / 3 = 0.611
```

### LangChain Retriever Integration

**Basic Setup**:
```python
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI

# Create vector store
embeddings = OpenAIEmbeddings()
vector_store = FAISS.from_documents(documents, embeddings)

# Convert to retriever
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 5}
)

# Create QA chain
qa_chain = RetrievalQA.from_chain_type(
    llm=OpenAI(temperature=0),
    chain_type="stuff",  # or "map_reduce", "refine"
    retriever=retriever,
    return_source_documents=True
)

# Query
result = qa_chain({"query": "What is RAG?"})
print(result["result"])
print(result["source_documents"])
```

---

## 4. Hybrid Search & Re-ranking

### What is Hybrid Search?

**Definition**: Combines keyword-based search (BM25) with semantic vector search

**Why Use It**:
- Keyword search: Good for exact terms, acronyms, IDs
- Vector search: Good for semantic meaning, synonyms
- Together: Best of both worlds

### BM25 Algorithm

**BM25 (Best Matching 25)**: Probabilistic ranking function

**Formula**:
```
BM25(D, Q) = Σ IDF(qi) × (f(qi, D) × (k1 + 1)) / 
             (f(qi, D) + k1 × (1 - b + b × |D| / avgdl))

Where:
- D = document
- Q = query
- qi = query term i
- f(qi, D) = term frequency in document
- |D| = document length
- avgdl = average document length
- k1, b = tuning parameters (typically k1=1.5, b=0.75)
```

**Key Characteristics**:
- Term frequency saturation
- Document length normalization
- Inverse document frequency weighting

### Reciprocal Rank Fusion (RRF)

**Purpose**: Merge results from multiple retrieval methods

**Formula**:
```
RRF_score(d) = Σ 1 / (k + rank_i(d))

Where:
- d = document
- rank_i(d) = rank of document d in retrieval method i
- k = constant (typically 60)
```

**Example**:
```
Vector Search Results:    BM25 Results:
1. Doc A                  1. Doc C
2. Doc B                  2. Doc A
3. Doc C                  3. Doc D

RRF Scores:
Doc A: 1/(60+1) + 1/(60+2) = 0.0164 + 0.0161 = 0.0325
Doc B: 1/(60+2) + 0 = 0.0161
Doc C: 1/(60+3) + 1/(60+1) = 0.0159 + 0.0164 = 0.0323
Doc D: 0 + 1/(60+3) = 0.0159

Final Ranking: A, C, B, D
```

**Python Implementation**:
```python
def reciprocal_rank_fusion(rankings, k=60):
    """
    rankings: List of lists, each containing doc IDs in rank order
    k: Constant for RRF formula
    """
    scores = {}
    
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, 1):
            if doc_id not in scores:
                scores[doc_id] = 0
            scores[doc_id] += 1 / (k + rank)
    
    # Sort by score descending
    sorted_docs = sorted(scores.items(), 
                        key=lambda x: x[1], 
                        reverse=True)
    return [doc_id for doc_id, score in sorted_docs]

# Example usage
vector_results = ["doc_a", "doc_b", "doc_c"]
bm25_results = ["doc_c", "doc_a", "doc_d"]
final_ranking = reciprocal_rank_fusion([vector_results, bm25_results])
```

### Hybrid Search Implementation

**Using LangChain**:
```python
from langchain.retrievers import BM25Retriever, EnsembleRetriever
from langchain.vectorstores import FAISS

# BM25 retriever (keyword-based)
bm25_retriever = BM25Retriever.from_documents(documents)
bm25_retriever.k = 5

# Vector retriever (semantic)
vector_store = FAISS.from_documents(documents, embeddings)
vector_retriever = vector_store.as_retriever(search_kwargs={"k": 5})

# Ensemble retriever (hybrid)
ensemble_retriever = EnsembleRetriever(
    retrievers=[bm25_retriever, vector_retriever],
    weights=[0.5, 0.5]  # Equal weight
)

# Query
results = ensemble_retriever.get_relevant_documents(
    "What is machine learning?"
)
```

### Re-ranking

**Purpose**: Refine initial retrieval results using more sophisticated model

**Two-Stage Retrieval**:
```
Stage 1: Fast Retrieval (Vector Search)
  ↓ Retrieve top 100 candidates
Stage 2: Re-ranking (Cross-Encoder)
  ↓ Re-rank to top 10
Final Results
```

**Cross-Encoder Re-ranking**:
```python
from sentence_transformers import CrossEncoder

# Initialize re-ranker
reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

# Get initial results
initial_results = vector_store.similarity_search(query, k=50)

# Prepare pairs for re-ranking
pairs = [[query, doc.page_content] for doc in initial_results]

# Get re-ranking scores
scores = reranker.predict(pairs)

# Sort by score
ranked_results = [doc for _, doc in sorted(
    zip(scores, initial_results),
    key=lambda x: x[0],
    reverse=True
)][:10]  # Top 10 after re-ranking
```

**Performance Impact**:
- Retrieval accuracy improvement: 15-30%
- Latency increase: 2-5x
- Cost increase: Moderate

**Interview Key Points**:
- Hybrid search combines keyword (BM25) and semantic (vector) search
- RRF merges rankings without needing normalized scores
- Re-ranking improves precision but adds latency
- Use hybrid search for: technical docs, product catalogs, mixed query types

