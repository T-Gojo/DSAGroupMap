# 30-Day RAG Interview Preparation Study Plan

## Overview
This study plan covers all topics from the interview questions with a structured, day-by-day approach.

---

## Week 1: Fundamentals (Days 1-7)

### Day 1: RAG Architecture Basics
**Topics**:
- What is RAG and why use it
- RAG vs Fine-tuning comparison
- Core components (Indexing, Retrieval, Generation)

**Study Materials**:
- Read: RAG_Study_Guide_Part1_Fundamentals.md (Section 1)
- Watch: [Recommended] Search "RAG explained" on YouTube

**Practice**:
- Draw RAG architecture diagram from memory
- List 5 use cases for RAG vs Fine-tuning
- Explain RAG to someone in simple terms

**Time**: 2-3 hours

---

### Day 2: Vector Similarity Metrics
**Topics**:
- Cosine similarity
- Dot product
- Euclidean distance
- When to use each

**Study Materials**:
- Read: RAG_Study_Guide_Part1_Fundamentals.md (Section 2)
- Implement: Cosine similarity from scratch

**Practice**:
```python
# Implement these functions:
def cosine_similarity(vec1, vec2):
    pass

def dot_product(vec1, vec2):
    pass

# Test with examples
vec1 = [1, 2, 3]
vec2 = [4, 5, 6]
```

**Time**: 2-3 hours

---

### Day 3: Embedding Models
**Topics**:
- What are embeddings
- Text-embedding-gecko specifications
- Choosing embedding models
- Vector dimensions

**Study Materials**:
- Read: RAG_Study_Guide_Part1_Fundamentals.md (Section 3)
- Research: Latest embedding models on MTEB leaderboard

**Practice**:
- Compare 3 embedding models (dimensions, performance, cost)
- Explain why dimension size matters
- Calculate storage requirements for 1M vectors at 768 dimensions

**Time**: 2-3 hours

---

### Day 4: Chunking Strategies
**Topics**:
- Why chunking matters
- Fixed-size vs semantic chunking
- Optimal chunk sizes
- Overlap strategies

**Study Materials**:
- Read: RAG_Study_Guide_Part1_Fundamentals.md (Section 4)

**Practice**:
```python
# Implement chunking strategies:
def fixed_size_chunking(text, size, overlap):
    pass

def recursive_chunking(text, separators):
    pass

# Test with sample documents
```

**Time**: 3-4 hours

---

### Day 5: Vector Databases
**Topics**:
- Vector DB vs SQL/NoSQL
- Indexing algorithms (HNSW, IVF)
- PostgreSQL pgvector
- Vertex AI Vector Search

**Study Materials**:
- Read: RAG_Study_Guide_Part2_Vector_Databases.md (Sections 1-2)

**Practice**:
- Explain why SQL is slow for similarity search
- Draw HNSW index structure
- Compare 3 vector databases

**Time**: 3-4 hours

---

### Day 6: Retrieval Strategies
**Topics**:
- Top-K retrieval
- MMR (Maximal Marginal Relevance)
- Threshold-based retrieval
- Retrieval metrics (Recall@K, Precision@K, MRR)

**Study Materials**:
- Read: RAG_Study_Guide_Part2_Vector_Databases.md (Section 3)

**Practice**:
```python
# Implement metrics:
def recall_at_k(retrieved, relevant, k):
    pass

def precision_at_k(retrieved, relevant, k):
    pass

def mrr(queries_results, relevant_docs):
    pass
```

**Time**: 3-4 hours

---

### Day 7: Week 1 Review & Practice
**Activities**:
- Review all Week 1 topics
- Create flashcards for key concepts
- Practice explaining concepts out loud
- Take practice quiz (create your own questions)

**Mock Interview Questions**:
1. Explain RAG architecture
2. When would you use RAG vs fine-tuning?
3. What is cosine similarity and why use it?
4. How do you choose chunk size?
5. Why can't we use SQL for vector search?

**Time**: 3-4 hours

---

## Week 2: Advanced Retrieval & LLM Parameters (Days 8-14)

### Day 8: Hybrid Search
**Topics**:
- BM25 algorithm
- Combining keyword + semantic search
- Reciprocal Rank Fusion (RRF)

**Study Materials**:
- Read: RAG_Study_Guide_Part2_Vector_Databases.md (Section 4)

**Practice**:
```python
# Implement RRF:
def reciprocal_rank_fusion(rankings, k=60):
    pass

# Test with sample rankings
vector_results = ["doc1", "doc2", "doc3"]
bm25_results = ["doc3", "doc1", "doc4"]
```

**Time**: 3-4 hours

---

### Day 9: Re-ranking
**Topics**:
- Two-stage retrieval
- Cross-encoder re-ranking
- Performance vs latency trade-offs

**Study Materials**:
- Read: RAG_Study_Guide_Part2_Vector_Databases.md (Section 4)
- Research: Cross-encoder models

**Practice**:
- Explain two-stage retrieval process
- Calculate latency impact of re-ranking
- When to use re-ranking vs not

**Time**: 2-3 hours

---

### Day 10: LLM Parameters (Temperature, Top-P, Top-K)
**Topics**:
- Temperature and randomness
- Top-P (nucleus sampling)
- Top-K sampling
- When to use each parameter

**Study Materials**:
- Read: RAG_Study_Guide_Part3_LLM_Evaluation.md (Section 1)

**Practice**:
- Experiment with different temperature values
- Explain parameter interaction
- Create parameter configuration table for different use cases

**Time**: 3-4 hours

---

### Day 11: Prompt Engineering
**Topics**:
- Zero-shot, few-shot, chain-of-thought
- Structured output (JSON)
- Best practices

**Study Materials**:
- Read: RAG_Study_Guide_Part3_LLM_Evaluation.md (Section 2)

**Practice**:
```python
# Create prompts for:
# 1. Zero-shot classification
# 2. Few-shot extraction
# 3. Chain-of-thought reasoning
# 4. JSON output
```

**Time**: 3-4 hours

---

### Day 12: RAGAS Evaluation
**Topics**:
- Faithfulness
- Answer relevancy
- Context precision
- Context recall

**Study Materials**:
- Read: RAG_Study_Guide_Part3_LLM_Evaluation.md (Section 3)

**Practice**:
```python
# Install and test RAGAS:
pip install ragas

# Create evaluation dataset
# Run RAGAS metrics
```

**Time**: 3-4 hours

---

### Day 13: LLM-as-a-Judge
**Topics**:
- Evaluation modes (binary, Likert, pairwise)
- Implementation
- Biases and mitigation

**Study Materials**:
- Read: RAG_Study_Guide_Part3_LLM_Evaluation.md (Section 4)

**Practice**:
```python
# Implement LLM judge:
def llm_as_judge(question, answer, context):
    pass

# Test with examples
```

**Time**: 3-4 hours

---

### Day 14: Week 2 Review
**Activities**:
- Review all Week 2 topics
- Practice explaining advanced concepts
- Create comparison tables

**Mock Interview Questions**:
1. Explain hybrid search and RRF
2. What's the difference between temperature and top-p?
3. How do you evaluate RAG systems?
4. What are RAGAS metrics?
5. Explain LLM-as-a-judge approach

**Time**: 3-4 hours

---

## Week 3: Implementation & Practice (Days 15-21)

### Day 15: PDF Data Extraction
**Topics**:
- PDFMiner, Tabula, PyPDF2
- Handling tables and images
- OCR for scanned PDFs

**Study Materials**:
- Read: RAG_Study_Guide_Part4_Implementation.md (Section 1)

**Practice**:
```python
# Install libraries:
pip install pdfminer.six tabula-py pytesseract

# Extract text from sample PDFs
# Handle tables
# Process scanned documents
```

**Time**: 4-5 hours

---

### Day 16: Complete RAG Pipeline
**Topics**:
- End-to-end implementation
- LangChain integration
- Document loading and processing

**Study Materials**:
- Read: RAG_Study_Guide_Part4_Implementation.md (Section 2)

**Practice**:
```python
# Build complete pipeline:
# 1. Load documents
# 2. Chunk text
# 3. Create embeddings
# 4. Store in vector DB
# 5. Query and retrieve
```

**Time**: 4-5 hours

---

### Day 17: Production Best Practices
**Topics**:
- Error handling
- Monitoring and logging
- Caching strategies
- Rate limiting
- Security (PII masking)

**Study Materials**:
- Read: RAG_Study_Guide_Part4_Implementation.md (Section 3)

**Practice**:
```python
# Add to your pipeline:
# - Error handling
# - Logging
# - Caching
# - Input sanitization
```

**Time**: 4-5 hours

---

### Day 18: Coding Problem - Sliding Window
**Topics**:
- Longest substring without repeating characters
- Sliding window technique
- Time/space complexity

**Study Materials**:
- Read: RAG_Study_Guide_Part4_Implementation.md (Section 4)

**Practice**:
```python
# Implement from scratch:
def longest_substring(s):
    pass

# Test cases:
# "abcabcbb" -> 3
# "bbbbb" -> 1
# "pwwkew" -> 3

# Explain approach
# Analyze complexity
```

**Time**: 3-4 hours

---

### Day 19: Coding Problems - Vector Operations
**Topics**:
- Cosine similarity implementation
- Top-K retrieval
- Text chunking

**Study Materials**:
- Read: RAG_Study_Guide_Part4_Implementation.md (Section 4)

**Practice**:
```python
# Implement:
# 1. Cosine similarity
# 2. Top-K similar documents
# 3. Text chunker with overlap

# Test all implementations
```

**Time**: 3-4 hours

---

### Day 20: Build Mini RAG Project
**Project**: Create a simple RAG system

**Requirements**:
1. Load 3-5 PDF documents
2. Chunk and embed
3. Store in FAISS
4. Create query interface
5. Return answers with sources

**Time**: 5-6 hours

---

### Day 21: Week 3 Review & Testing
**Activities**:
- Review all implementations
- Test your mini RAG project
- Debug and improve
- Document your code

**Time**: 3-4 hours

---

## Week 4: Interview Preparation (Days 22-30)

### Day 22-24: Mock Interviews
**Day 22**: Fundamentals
- RAG architecture
- Vector similarity
- Embeddings
- Chunking

**Day 23**: Advanced Topics
- Hybrid search
- LLM parameters
- Evaluation metrics
- RAGAS

**Day 24**: Implementation
- Code a simple retriever
- Explain your RAG pipeline
- Discuss production considerations

**Time**: 2-3 hours per day

---

### Day 25-27: Project Experience Preparation
**Prepare to discuss**:
- Your Nevada DETR project (or similar)
- Technical decisions made
- Challenges faced
- Solutions implemented
- Results achieved

**Practice**:
- 5-minute project overview
- Deep dive into architecture
- Explain specific components
- Discuss trade-offs

**Time**: 2-3 hours per day

---

### Day 28: System Design Practice
**Topics**:
- Design a production RAG system
- Scalability considerations
- Cost optimization
- Monitoring and maintenance

**Practice Questions**:
1. Design a RAG system for 1M documents
2. How would you handle real-time updates?
3. Optimize for cost vs performance
4. Design monitoring dashboard

**Time**: 3-4 hours

---

### Day 29: Behavioral & Situational Questions
**Prepare answers for**:
- Tell me about yourself
- Why this role?
- Biggest challenge in RAG project
- How do you handle disagreements?
- Where do you see yourself in 5 years?

**STAR Method**:
- Situation
- Task
- Action
- Result

**Time**: 2-3 hours

---

### Day 30: Final Review & Confidence Building
**Activities**:
1. Quick review of all topics (1 hour)
2. Practice explaining 10 key concepts (1 hour)
3. Review your project notes (30 min)
4. Relax and visualize success (30 min)

**Final Checklist**:
- [ ] Can explain RAG architecture
- [ ] Understand vector similarity metrics
- [ ] Know chunking strategies
- [ ] Familiar with vector databases
- [ ] Can implement basic retrieval
- [ ] Understand LLM parameters
- [ ] Know evaluation metrics
- [ ] Can code sliding window problem
- [ ] Prepared project discussion
- [ ] Ready for behavioral questions

**Time**: 3 hours

---

## Daily Study Tips

### Morning Routine (30 min)
- Review previous day's notes
- Quick quiz (5 questions)
- Set today's goals

### Study Session (2-4 hours)
- Read study materials
- Take notes
- Implement code examples
- Practice problems

### Evening Review (30 min)
- Summarize what you learned
- Create flashcards
- Identify gaps
- Plan next day

### Weekend Practice
- Build projects
- Mock interviews
- Review weak areas
- Relax and recharge

---

## Resources Checklist

### Required Tools
- [ ] Python 3.8+
- [ ] Jupyter Notebook
- [ ] OpenAI API key (or alternative)
- [ ] Git for version control

### Libraries to Install
```bash
pip install langchain
pip install openai
pip install faiss-cpu
pip install sentence-transformers
pip install ragas
pip install pdfminer.six
pip install tabula-py
pip install pytesseract
```

### Recommended Reading
- LangChain documentation
- RAGAS documentation
- OpenAI API documentation
- Vector database comparisons

### Practice Platforms
- LeetCode (for coding problems)
- GitHub (for projects)
- Medium (for articles)
- YouTube (for tutorials)

---

## Success Metrics

### Week 1
- [ ] Can explain RAG to non-technical person
- [ ] Implemented cosine similarity
- [ ] Understand chunking strategies

### Week 2
- [ ] Can explain hybrid search
- [ ] Know all LLM parameters
- [ ] Familiar with RAGAS metrics

### Week 3
- [ ] Built complete RAG pipeline
- [ ] Solved coding problems
- [ ] Created mini project

### Week 4
- [ ] Confident in mock interviews
- [ ] Project story polished
- [ ] Ready for real interview

---

## Interview Day Checklist

### Day Before
- [ ] Review key concepts (1 hour)
- [ ] Prepare questions to ask
- [ ] Get good sleep
- [ ] Prepare clothes/setup

### Interview Day
- [ ] Arrive/login 10 min early
- [ ] Have water nearby
- [ ] Paper and pen ready
- [ ] Calm and confident mindset

### During Interview
- [ ] Listen carefully
- [ ] Think before answering
- [ ] Ask clarifying questions
- [ ] Show enthusiasm
- [ ] Be honest about gaps

### After Interview
- [ ] Send thank you email
- [ ] Note questions asked
- [ ] Reflect on performance
- [ ] Identify improvement areas

---

## Good Luck! 🚀

Remember:
- Consistency is key
- Practice makes perfect
- It's okay to say "I don't know"
- Show your thought process
- Be confident in what you know
- Stay curious and keep learning

