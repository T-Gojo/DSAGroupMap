# Advanced RAG Techniques - Interview Questions

## 📋 Table of Contents
1. [Hybrid Retrieval](#hybrid-retrieval)
2. [Reciprocal Rank Fusion (RRF)](#reciprocal-rank-fusion-rrf)
3. [Re-ranking Models](#re-ranking-models)
4. [Chunking Strategies](#chunking-strategies)
5. [Multi-Query Techniques](#multi-query-techniques)
6. [PDF Extraction (Images & Unstructured Data)](#pdf-extraction)
7. [Evaluation Metrics Deep Dive](#evaluation-metrics-deep-dive)

---

## Hybrid Retrieval

### What is Hybrid Retrieval?

**Hybrid retrieval** combines multiple retrieval methods to leverage their individual strengths and improve overall search quality.

**Common Combinations**:
1. **Vector Search + Keyword Search (BM25)**
2. **Dense Retrieval + Sparse Retrieval**
3. **Semantic Search + Metadata Filtering**

### Why Use Hybrid Retrieval?

**Vector Search Strengths**:
- Captures semantic meaning
- Handles synonyms and paraphrasing
- Good for conceptual queries

**Vector Search Weaknesses**:
- May miss exact keyword matches
- Can struggle with rare terms or proper nouns
- Computationally expensive

**Keyword Search (BM25) Strengths**:
- Excellent for exact matches
- Fast and efficient
- Good for specific terms, names, codes

**Keyword Search Weaknesses**:
- Misses semantic similarity
- Struggles with synonyms
- No understanding of context

### Implementation Example

```python
from typing import List, Dict
import numpy as np

class HybridRetriever:
    """Combines vector search and BM25 keyword search."""
    
    def __init__(self, vector_db, bm25_index):
        self.vector_db = vector_db
        self.bm25_index = bm25_index
    
    def retrieve(
        self,
        query: str,
        k: int = 10,
        alpha: float = 0.5
    ) -> List[Dict]:
        """
        Hybrid retrieval combining vector and keyword search.
        
        Args:
            query: Search query
            k: Number of results to return
            alpha: Weight for vector search (1-alpha for BM25)
                  0.0 = pure BM25, 1.0 = pure vector search
        
        Returns:
            List of retrieved documents with scores
        """
        # Vector search
        vector_results = self.vector_db.search(query, k=k*2)
        
        # BM25 keyword search
        bm25_results = self.bm25_index.search(query, k=k*2)
        
        # Normalize scores to [0, 1]
        vector_scores = self._normalize_scores(vector_results)
        bm25_scores = self._normalize_scores(bm25_results)
        
        # Combine scores
        combined_scores = {}
        
        for doc_id, score in vector_scores.items():
            combined_scores[doc_id] = alpha * score
        
        for doc_id, score in bm25_scores.items():
            if doc_id in combined_scores:
                combined_scores[doc_id] += (1 - alpha) * score
            else:
                combined_scores[doc_id] = (1 - alpha) * score
        
        # Sort by combined score
        sorted_docs = sorted(
            combined_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )[:k]
        
        return [
            {'doc_id': doc_id, 'score': score}
            for doc_id, score in sorted_docs
        ]
    
    def _normalize_scores(self, results: List[Dict]) -> Dict[str, float]:
        """Normalize scores to [0, 1] range."""
        if not results:
            return {}
        
        scores = [r['score'] for r in results]
        min_score = min(scores)
        max_score = max(scores)
        
        if max_score == min_score:
            return {r['doc_id']: 1.0 for r in results}
        
        return {
            r['doc_id']: (r['score'] - min_score) / (max_score - min_score)
            for r in results
        }
```

**Usage**:
```python
# Initialize hybrid retriever
hybrid_retriever = HybridRetriever(vector_db, bm25_index)

# Retrieve with balanced weights
results = hybrid_retriever.retrieve(
    query="What is machine learning?",
    k=5,
    alpha=0.5  # 50% vector, 50% BM25
)

# More weight on semantic search
results = hybrid_retriever.retrieve(
    query="Explain neural networks",
    k=5,
    alpha=0.7  # 70% vector, 30% BM25
)

# More weight on keyword search
results = hybrid_retriever.retrieve(
    query="Find document ID-12345",
    k=5,
    alpha=0.3  # 30% vector, 70% BM25
)
```

---

## Reciprocal Rank Fusion (RRF)

### What is RRF?

**Reciprocal Rank Fusion** is a method to combine rankings from multiple retrieval systems without needing to normalize scores.

### Why RRF?

**Problem with Score Combination**:
- Different retrieval systems use different scoring scales
- Vector search: cosine similarity (0 to 1)
- BM25: unbounded scores
- Hard to combine directly

**RRF Solution**:
- Uses rank position instead of scores
- Rank-based fusion is scale-independent
- Simple and effective

### RRF Formula

```
RRF_score(doc) = Σ (1 / (k + rank_i(doc)))
```

Where:
- `rank_i(doc)` = rank of document in retrieval system i
- `k` = constant (typically 60)
- Sum over all retrieval systems

### Implementation

```python
from typing import List, Dict
from collections import defaultdict

def reciprocal_rank_fusion(
    rankings: List[List[str]],
    k: int = 60
) -> List[str]:
    """
    Combine multiple rankings using Reciprocal Rank Fusion.
    
    Args:
        rankings: List of ranked document IDs from different retrievers
                 [[doc1, doc2, doc3], [doc2, doc1, doc4], ...]
        k: Constant for RRF formula (default: 60)
    
    Returns:
        Fused ranking of document IDs
    """
    rrf_scores = defaultdict(float)
    
    # Calculate RRF score for each document
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):
            rrf_scores[doc_id] += 1 / (k + rank)
    
    # Sort by RRF score
    sorted_docs = sorted(
        rrf_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    return [doc_id for doc_id, score in sorted_docs]


# Example usage
def hybrid_retrieval_with_rrf(
    query: str,
    vector_db,
    bm25_index,
    k: int = 10
) -> List[str]:
    """Hybrid retrieval using RRF."""
    
    # Get rankings from different retrievers
    vector_results = vector_db.search(query, k=k*2)
    bm25_results = bm25_index.search(query, k=k*2)
    
    # Extract document IDs in rank order
    vector_ranking = [r['doc_id'] for r in vector_results]
    bm25_ranking = [r['doc_id'] for r in bm25_results]
    
    # Apply RRF
    fused_ranking = reciprocal_rank_fusion(
        [vector_ranking, bm25_ranking],
        k=60
    )
    
    return fused_ranking[:k]
```

### Example

```python
# Rankings from 3 different retrievers
retriever1 = ['doc1', 'doc2', 'doc3', 'doc4']
retriever2 = ['doc2', 'doc1', 'doc5', 'doc3']
retriever3 = ['doc3', 'doc2', 'doc1', 'doc6']

# Apply RRF
fused = reciprocal_rank_fusion([retriever1, retriever2, retriever3])

print(fused)
# Output: ['doc2', 'doc1', 'doc3', 'doc4', 'doc5', 'doc6']
```

**Calculation**:
```
doc1: 1/(60+1) + 1/(60+2) + 1/(60+3) = 0.0476
doc2: 1/(60+2) + 1/(60+1) + 1/(60+2) = 0.0478  # Highest
doc3: 1/(60+3) + 1/(60+4) + 1/(60+1) = 0.0473
```

---

## Re-ranking Models

### What is Re-ranking?

**Re-ranking** is a two-stage retrieval process:
1. **First stage**: Fast retrieval to get candidate documents (100-1000 docs)
2. **Second stage**: Slower, more accurate model to re-order top candidates

### Why Re-rank?

**Benefits**:
- Improves precision of top results
- Can use more complex models (too slow for initial retrieval)
- Captures fine-grained relevance signals
- Better than single-stage retrieval

**Trade-offs**:
- Adds latency
- More computational cost
- Requires training data

### Types of Re-ranking Models

#### 1. Cross-Encoders

**How they work**:
- Encode query and document together
- Capture interaction between query and document
- More accurate than bi-encoders

```python
from sentence_transformers import CrossEncoder

class CrossEncoderReranker:
    """Re-rank using cross-encoder model."""
    
    def __init__(self, model_name: str = 'cross-encoder/ms-marco-MiniLM-L-6-v2'):
        self.model = CrossEncoder(model_name)
    
    def rerank(
        self,
        query: str,
        documents: List[str],
        top_k: int = 10
    ) -> List[Dict]:
        """
        Re-rank documents using cross-encoder.
        
        Args:
            query: Search query
            documents: List of candidate documents
            top_k: Number of top documents to return
        
        Returns:
            Re-ranked documents with scores
        """
        # Create query-document pairs
        pairs = [[query, doc] for doc in documents]
        
        # Get relevance scores
        scores = self.model.predict(pairs)
        
        # Sort by score
        doc_scores = list(zip(documents, scores))
        doc_scores.sort(key=lambda x: x[1], reverse=True)
        
        return [
            {'document': doc, 'score': float(score)}
            for doc, score in doc_scores[:top_k]
        ]


# Usage
reranker = CrossEncoderReranker()

# Initial retrieval (fast, less accurate)
candidates = vector_db.search(query, k=100)

# Re-rank top candidates (slow, more accurate)
reranked = reranker.rerank(
    query="What is machine learning?",
    documents=[c['text'] for c in candidates],
    top_k=10
)
```

#### 2. LLM-based Re-ranking

```python
from typing import List, Dict

class LLMReranker:
    """Re-rank using LLM to score relevance."""
    
    def __init__(self, llm):
        self.llm = llm
    
    def rerank(
        self,
        query: str,
        documents: List[str],
        top_k: int = 10
    ) -> List[Dict]:
        """Re-rank documents using LLM."""
        
        scored_docs = []
        
        for doc in documents:
            # Prompt LLM to score relevance
            prompt = f"""
            Query: {query}
            Document: {doc}
            
            On a scale of 1-10, how relevant is this document to the query?
            Respond with only a number.
            """
            
            score = float(self.llm.generate(prompt).strip())
            scored_docs.append({'document': doc, 'score': score})
        
        # Sort by score
        scored_docs.sort(key=lambda x: x['score'], reverse=True)
        
        return scored_docs[:top_k]
```

#### 3. Learning-to-Rank (LTR)

```python
import lightgbm as lgb
import numpy as np

class LTRReranker:
    """Learning-to-Rank re-ranker."""
    
    def __init__(self):
        self.model = None
    
    def train(self, features, labels, queries):
        """
        Train LTR model.
        
        Args:
            features: Feature matrix (n_samples, n_features)
            labels: Relevance labels (n_samples,)
            queries: Query IDs for grouping (n_samples,)
        """
        # Create LightGBM dataset
        train_data = lgb.Dataset(
            features,
            label=labels,
            group=self._get_group_sizes(queries)
        )
        
        # Train model
        params = {
            'objective': 'lambdarank',
            'metric': 'ndcg',
            'ndcg_eval_at': [1, 3, 5, 10]
        }
        
        self.model = lgb.train(params, train_data, num_boost_round=100)
    
    def rerank(
        self,
        features: np.ndarray,
        top_k: int = 10
    ) -> np.ndarray:
        """
        Re-rank documents using trained model.
        
        Args:
            features: Feature matrix for documents
            top_k: Number of top documents
        
        Returns:
            Indices of top-k documents
        """
        scores = self.model.predict(features)
        top_indices = np.argsort(scores)[::-1][:top_k]
        return top_indices
    
    def _get_group_sizes(self, queries):
        """Get group sizes for each query."""
        unique, counts = np.unique(queries, return_counts=True)
        return counts.tolist()
```

### Complete Re-ranking Pipeline

```python
def two_stage_retrieval(
    query: str,
    vector_db,
    reranker,
    initial_k: int = 100,
    final_k: int = 10
) -> List[Dict]:
    """
    Two-stage retrieval with re-ranking.
    
    Args:
        query: Search query
        vector_db: Vector database for initial retrieval
        reranker: Re-ranking model
        initial_k: Number of candidates from initial retrieval
        final_k: Number of final results after re-ranking
    
    Returns:
        Re-ranked top-k documents
    """
    # Stage 1: Fast initial retrieval
    candidates = vector_db.search(query, k=initial_k)
    
    # Stage 2: Re-rank candidates
    reranked = reranker.rerank(
        query=query,
        documents=[c['text'] for c in candidates],
        top_k=final_k
    )
    
    return reranked
```

---

## Chunking Strategies

### Why Chunking Matters

**Problem**: Documents are often too long for LLMs
- LLMs have token limits (4K, 8K, 32K tokens)
- Long documents lose focus
- Retrieval is less precise

**Solution**: Split documents into smaller chunks

### Chunking Methods

#### 1. Fixed-Size Chunking

**Simple approach**: Split by character or token count

```python
def fixed_size_chunking(
    text: str,
    chunk_size: int = 512,
    overlap: int = 50
) -> List[str]:
    """
    Split text into fixed-size chunks with overlap.
    
    Args:
        text: Input text
        chunk_size: Size of each chunk in characters
        overlap: Overlap between chunks
    
    Returns:
        List of text chunks
    """
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap  # Move back by overlap
    
    return chunks


# Example
text = "Long document text..." * 1000
chunks = fixed_size_chunking(text, chunk_size=512, overlap=50)
print(f"Created {len(chunks)} chunks")
```

**Pros**:
- Simple and fast
- Predictable chunk sizes

**Cons**:
- May split sentences or paragraphs
- No semantic awareness

#### 2. Sentence-Based Chunking

**Better approach**: Split by sentences, combine to target size

```python
import nltk
nltk.download('punkt')

def sentence_chunking(
    text: str,
    max_chunk_size: int = 512
) -> List[str]:
    """
    Split text into chunks by sentences.
    
    Args:
        text: Input text
        max_chunk_size: Maximum chunk size in characters
    
    Returns:
        List of text chunks
    """
    # Split into sentences
    sentences = nltk.sent_tokenize(text)
    
    chunks = []
    current_chunk = []
    current_size = 0
    
    for sentence in sentences:
        sentence_size = len(sentence)
        
        if current_size + sentence_size > max_chunk_size:
            # Save current chunk
            if current_chunk:
                chunks.append(' '.join(current_chunk))
            # Start new chunk
            current_chunk = [sentence]
            current_size = sentence_size
        else:
            current_chunk.append(sentence)
            current_size += sentence_size
    
    # Add last chunk
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    
    return chunks
```

**Pros**:
- Preserves sentence boundaries
- More semantically coherent

**Cons**:
- Variable chunk sizes
- May split related sentences

#### 3. Semantic Chunking

**Advanced approach**: Split based on semantic similarity

```python
from sentence_transformers import SentenceTransformer
import numpy as np

class SemanticChunker:
    """Chunk text based on semantic similarity."""
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
    
    def chunk(
        self,
        text: str,
        similarity_threshold: float = 0.5
    ) -> List[str]:
        """
        Create chunks based on semantic similarity.
        
        Args:
            text: Input text
            similarity_threshold: Threshold for splitting
        
        Returns:
            List of semantic chunks
        """
        # Split into sentences
        sentences = nltk.sent_tokenize(text)
        
        # Get embeddings
        embeddings = self.model.encode(sentences)
        
        # Calculate similarities between consecutive sentences
        similarities = []
        for i in range(len(embeddings) - 1):
            sim = np.dot(embeddings[i], embeddings[i+1])
            similarities.append(sim)
        
        # Split where similarity drops below threshold
        chunks = []
        current_chunk = [sentences[0]]
        
        for i, sim in enumerate(similarities):
            if sim < similarity_threshold:
                # Low similarity - start new chunk
                chunks.append(' '.join(current_chunk))
                current_chunk = [sentences[i+1]]
            else:
                # High similarity - continue chunk
                current_chunk.append(sentences[i+1])
        
        # Add last chunk
        if current_chunk:
            chunks.append(' '.join(current_chunk))
        
        return chunks
```

**Pros**:
- Semantically coherent chunks
- Natural topic boundaries

**Cons**:
- Slower (requires embeddings)
- More complex

#### 4. Recursive Chunking

**Hierarchical approach**: Split by paragraphs, then sentences, then words

```python
def recursive_chunking(
    text: str,
    max_chunk_size: int = 512,
    separators: List[str] = ["\n\n", "\n", ". ", " "]
) -> List[str]:
    """
    Recursively split text using different separators.
    
    Args:
        text: Input text
        max_chunk_size: Maximum chunk size
        separators: List of separators to try (in order)
    
    Returns:
        List of chunks
    """
    if len(text) <= max_chunk_size:
        return [text]
    
    # Try each separator
    for separator in separators:
        if separator in text:
            parts = text.split(separator)
            chunks = []
            current_chunk = ""
            
            for part in parts:
                if len(current_chunk) + len(part) <= max_chunk_size:
                    current_chunk += part + separator
                else:
                    if current_chunk:
                        chunks.append(current_chunk.strip())
                    current_chunk = part + separator
            
            if current_chunk:
                chunks.append(current_chunk.strip())
            
            return chunks
    
    # If no separator works, do fixed-size split
    return fixed_size_chunking(text, max_chunk_size)
```

### Best Practices

1. **Chunk Size**: 256-512 tokens is typical
2. **Overlap**: 10-20% overlap prevents context loss
3. **Metadata**: Store chunk metadata (source, page, position)
4. **Evaluation**: Test different strategies on your data

```python
# Complete chunking with metadata
def chunk_with_metadata(
    text: str,
    source: str,
    chunk_size: int = 512,
    overlap: int = 50
) -> List[Dict]:
    """Create chunks with metadata."""
    chunks = fixed_size_chunking(text, chunk_size, overlap)
    
    return [
        {
            'text': chunk,
            'source': source,
            'chunk_id': i,
            'total_chunks': len(chunks)
        }
        for i, chunk in enumerate(chunks)
    ]
```

---

*Continue with remaining sections...*

## Quick Reference

### Hybrid Retrieval
```python
# Combine vector + BM25
results = hybrid_retriever.retrieve(query, alpha=0.5)
```

### RRF
```python
# Fuse multiple rankings
fused = reciprocal_rank_fusion([ranking1, ranking2, ranking3])
```

### Re-ranking
```python
# Two-stage retrieval
candidates = vector_db.search(query, k=100)
final = reranker.rerank(query, candidates, top_k=10)
```

### Chunking
```python
# Semantic chunking
chunks = semantic_chunker.chunk(text, threshold=0.5)
```

---

*Content based on 2025/2026 RAG best practices and interview patterns*
