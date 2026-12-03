# RAG Interview Quick Reference Cheat Sheet

## 🎯 Core Concepts (1-Minute Answers)

### What is RAG?
"RAG combines retrieval from external knowledge bases with LLM generation. Instead of relying only on training data, it fetches relevant documents first, then generates answers based on that context. This reduces hallucinations and allows dynamic knowledge updates."

### RAG vs Fine-Tuning?
"RAG: Easy updates, explainable, cost-effective. Fine-tuning: Better style/tone, faster inference, static knowledge. Use RAG for frequently changing data, fine-tuning for stable domains."

### Why Cosine Similarity?
"Cosine measures angle between vectors, normalized by magnitude. Perfect for text where document length varies. Dot product considers magnitude too, better when size matters (like popularity)."

---

## 📊 Key Metrics & Formulas

### Cosine Similarity
```
cos(θ) = (A·B) / (||A|| × ||B||)
Range: -1 to 1
```

### Recall@K
```
Recall@K = |Retrieved ∩ Relevant| / |Relevant|
```

### Precision@K
```
Precision@K = |Retrieved ∩ Relevant| / K
```

### MRR (Mean Reciprocal Rank)
```
MRR = (1/|Q|) × Σ(1/rank_i)
```

### RRF (Reciprocal Rank Fusion)
```
RRF(d) = Σ 1/(k + rank_i(d))
k typically = 60
```

---

## 🔧 Optimal Parameters

### Chunking
| Content Type | Chunk Size | Overlap |
|--------------|------------|---------|
| Technical Docs | 512-800 tokens | 20% |
| General Text | 400-512 tokens | 10-20% |
| Conversational | 256-400 tokens | 10-15% |
| Code | Preserve functions | N/A |

### LLM Parameters
| Use Case | Temperature | Top-P | Top-K |
|----------|-------------|-------|-------|
| Code/Math | 0.0-0.2 | 0.1 | 1-10 |
| Q&A/RAG | 0.0-0.3 | 0.5-0.7 | 10-40 |
| Summarization | 0.3-0.5 | 0.7-0.9 | 40-50 |
| Creative | 0.7-1.0 | 0.9-0.95 | 50-100 |

### Retrieval
- **Top-K**: 5-10 documents (standard)
- **Similarity Threshold**: 0.7+ (high quality)
- **MMR Lambda**: 0.5 (balanced relevance/diversity)

---

## 🎨 Architecture Diagrams

### RAG Flow
```
User Query
    ↓
Query Embedding
    ↓
Vector Search (Top-K)
    ↓
Retrieved Documents
    ↓
Prompt Construction (Query + Docs)
    ↓
LLM Generation
    ↓
Response + Sources
```

### Hybrid Search
```
Query
  ├─→ Vector Search (semantic)
  └─→ BM25 Search (keyword)
         ↓
    RRF Fusion
         ↓
    Top-K Results
```

### Two-Stage Retrieval
```
Query → Fast Retrieval (100 docs)
           ↓
       Re-ranking (Cross-Encoder)
           ↓
       Top-10 Final Results
```

---

## 💻 Code Snippets

### Cosine Similarity
```python
import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
```

### Chunking with Overlap
```python
def chunk_text(text, size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start+size])
        start += size - overlap
    return chunks
```

### Top-K Retrieval
```python
def top_k_similar(query_vec, doc_vecs, k=5):
    similarities = [(i, cosine_similarity(query_vec, doc)) 
                    for i, doc in enumerate(doc_vecs)]
    return sorted(similarities, key=lambda x: x[1], reverse=True)[:k]
```

### Sliding Window (Longest Substring)
```python
def longest_substring(s):
    char_set = set()
    left = max_len = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        char_set.add(s[right])
        max_len = max(max_len, right - left + 1)
    
    return max_len
```

---

## 📈 RAGAS Metrics

| Metric | Measures | Stage | Formula |
|--------|----------|-------|---------|
| **Faithfulness** | Answer grounded in context | Generation | Supported Claims / Total Claims |
| **Answer Relevancy** | Answer addresses question | Generation | Cosine(Question, Answer) |
| **Context Precision** | Retrieved docs relevant | Retrieval | Precision@K weighted by relevance |
| **Context Recall** | All needed info retrieved | Retrieval | Attributable Sentences / Total |

**Good Scores**: All > 0.7, Faithfulness > 0.8

---

## 🗄️ Vector Database Comparison

| Database | Scale | Managed | Cost | Best For |
|----------|-------|---------|------|----------|
| **Vertex AI** | Billions | Yes | Medium | GCP users |
| **Pinecone** | Billions | Yes | High | Ease of use |
| **Weaviate** | Millions | Optional | Low-Med | Flexibility |
| **pgvector** | Millions | No | Low | PostgreSQL users |

**Key Difference**: Vector DBs use ANN algorithms (HNSW, IVF) for O(log n) search vs SQL's O(n) full scan.

---

## 🎤 Common Interview Questions

### Technical

**Q: Where do you define Top-K?**
A: "In the retriever (number of documents), NOT in the LLM. LLM has Top-K for token sampling, which is different."

**Q: Why not store vectors in SQL?**
A: "SQL uses B-tree indexes for exact matches (O(log n)). Vector search needs similarity search across all vectors (O(n) without specialized indexes). Vector DBs use ANN algorithms like HNSW for sub-linear search."

**Q: How do you handle large documents?**
A: "Chunk into 400-512 tokens with 10-20% overlap. Use recursive splitting to respect boundaries. Add metadata for source tracking."

**Q: What if retrieval returns irrelevant docs?**
A: "1) Improve chunking strategy, 2) Try hybrid search (BM25 + vector), 3) Add re-ranking, 4) Tune embedding model, 5) Adjust similarity threshold."

### Behavioral

**Q: Describe your RAG project**
Structure:
1. Problem (2 sentences)
2. Solution approach (3 sentences)
3. Technical details (4 sentences)
4. Results/Impact (2 sentences)

**Q: Biggest challenge?**
Use STAR:
- Situation: Context
- Task: Your responsibility
- Action: What you did
- Result: Outcome

---

## 🚨 Common Mistakes to Avoid

### Technical
- ❌ Confusing retrieval Top-K with LLM Top-K
- ❌ Not handling PII in prompts
- ❌ Ignoring chunk overlap
- ❌ Using wrong similarity metric
- ❌ No error handling in production

### Interview
- ❌ Jumping to code without explaining approach
- ❌ Not asking clarifying questions
- ❌ Claiming to know everything
- ❌ Not showing thought process
- ❌ Forgetting to test edge cases

---

## ✅ Pre-Interview Checklist

### 1 Hour Before
- [ ] Review this cheat sheet
- [ ] Practice 30-second self-intro
- [ ] Prepare 3 questions to ask
- [ ] Test tech setup (if virtual)

### During Interview
- [ ] Listen carefully to full question
- [ ] Repeat/clarify if needed
- [ ] Think out loud
- [ ] Start with high-level approach
- [ ] Code cleanly with comments
- [ ] Test with examples
- [ ] Discuss trade-offs

### Key Phrases to Use
- "Let me clarify the requirements..."
- "I'll start with a high-level approach..."
- "The time complexity is O(n) because..."
- "In production, I would also consider..."
- "A trade-off here is..."
- "I'm not familiar with X, but I know Y which is similar..."

---

## 🎯 Last-Minute Tips

### 5 Minutes Before
1. Deep breath
2. Smile (even on video)
3. Positive self-talk
4. Review your project notes
5. Be yourself

### Remember
- It's okay to think before answering
- Ask questions - shows engagement
- Admit gaps honestly
- Show enthusiasm
- Focus on what you DO know

### If Stuck
1. "Let me think through this..."
2. Start with brute force approach
3. Optimize iteratively
4. Draw diagrams
5. Use examples

---

## 📱 Quick Lookup

### Python Libraries
```bash
# RAG essentials
pip install langchain openai faiss-cpu

# PDF processing
pip install pdfminer.six tabula-py

# Evaluation
pip install ragas

# Embeddings
pip install sentence-transformers
```

### Import Statements
```python
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy
```

---

## 🌟 Confidence Boosters

### You Know This!
- ✅ RAG architecture
- ✅ Vector similarity
- ✅ Chunking strategies
- ✅ LLM parameters
- ✅ Evaluation metrics
- ✅ Implementation basics

### You've Got This!
- 💪 You've studied hard
- 💪 You've built projects
- 💪 You understand the concepts
- 💪 You can explain clearly
- 💪 You're prepared

### Final Thought
"The interview is a conversation, not an interrogation. Show your knowledge, admit your gaps, and demonstrate your ability to learn. You've got this! 🚀"

---

**Print this sheet and keep it handy for quick review!**

