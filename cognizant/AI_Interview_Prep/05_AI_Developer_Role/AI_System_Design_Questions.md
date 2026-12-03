# AI System Design Interview Questions

## 📋 Complete Guide to ML System Design

---

## Overview

System design interviews assess your ability to design production-ready ML systems from end to end. These interviews typically last 45-60 minutes and focus on:
- Problem definition and requirements
- System architecture and components
- Scalability and performance
- Trade-offs and constraints
- Monitoring and maintenance

---

## 1. Design a Recommendation System

### Problem Statement
Design a recommendation system for an e-commerce platform with 10M users and 1M products.

### Solution Approach

**1. Requirements Clarification**
```
Functional Requirements:
- Recommend 10 products per user
- Real-time recommendations on homepage
- Personalized based on user history
- Handle cold start (new users/products)

Non-Functional Requirements:
- Latency: < 100ms for recommendations
- Availability: 99.9% uptime
- Scale: 10M users, 1M products
- Freshness: Update daily
```

**2. High-Level Architecture**
```
User Request
    ↓
API Gateway
    ↓
Recommendation Service
    ├─ Candidate Generation (retrieve 1000 items)
    │   ├─ Collaborative Filtering
    │   ├─ Content-Based Filtering
    │   └─ Popular Items
    ↓
Ranking Model (rank top 10)
    ↓
Business Logic (filters, diversity)
    ↓
Response
```

**3. Data Pipeline**
```python
# Offline Training Pipeline
User Events → Feature Engineering → Model Training → Model Registry

# Online Serving Pipeline
User Request → Feature Store → Model Inference → Cache → Response
```

**4. Models**

**Collaborative Filtering**:
```python
# Matrix Factorization
User-Item Matrix (10M × 1M) → Embeddings (10M × 128, 1M × 128)

# Similar users/items
similarity = cosine_similarity(user_embedding, all_user_embeddings)
```

**Two-Tower Model**:
```python
User Tower: user_id, demographics, history → user_embedding (128)
Item Tower: item_id, category, price → item_embedding (128)

Score = dot_product(user_embedding, item_embedding)
```

**5. Candidate Generation**
```python
def generate_candidates(user_id):
    candidates = []
    
    # Collaborative filtering (500 items)
    candidates += get_similar_users_items(user_id, k=500)
    
    # Content-based (300 items)
    candidates += get_similar_items(user_history, k=300)
    
    # Popular items (200 items)
    candidates += get_trending_items(k=200)
    
    return deduplicate(candidates)  # ~1000 unique items
```

**6. Ranking Model**
```python
# Features
features = {
    'user_features': [age, location, purchase_history],
    'item_features': [category, price, rating],
    'interaction_features': [user_item_affinity, recency]
}

# Model: Gradient Boosting or Neural Network
score = ranking_model.predict(features)

# Sort and return top 10
recommendations = sorted(candidates, key=lambda x: score[x])[:10]
```

**7. Scalability Considerations**

```
Storage:
- User embeddings: 10M × 128 × 4 bytes = 5GB
- Item embeddings: 1M × 128 × 4 bytes = 512MB
- Use Redis for fast lookup

Compute:
- Candidate generation: 1000 items × 10K QPS = 10M ops/sec
- Use approximate nearest neighbor (ANN) search
- FAISS or ScaNN for vector similarity

Caching:
- Cache popular user recommendations (80/20 rule)
- TTL: 1 hour
- Reduces load by 80%
```

**8. Cold Start Problem**
```python
def handle_cold_start(user_id):
    if is_new_user(user_id):
        # Use popular items + demographic-based
        return get_popular_items() + get_demographic_recommendations()
    
    if is_new_item(item_id):
        # Use content-based features
        return get_similar_items_by_content(item_id)
```

**9. Monitoring**
```python
# Business Metrics
- Click-through rate (CTR)
- Conversion rate
- Revenue per user

# Technical Metrics
- Latency (p50, p95, p99)
- Cache hit rate
- Model prediction time

# Model Metrics
- Precision@10, Recall@10
- NDCG (Normalized Discounted Cumulative Gain)
- Diversity score
```

---

## 2. Design a Search Ranking System

### Problem Statement
Design a search ranking system for a job search platform with 1M jobs and 10M users.

### Solution Approach

**1. Requirements**
```
Functional:
- Return top 20 relevant jobs for query
- Personalized based on user profile
- Support filters (location, salary, etc.)

Non-Functional:
- Latency: < 200ms
- Relevance: High precision
- Freshness: Real-time job postings
```

**2. Architecture**
```
Query
    ↓
Query Understanding
    ├─ Spell correction
    ├─ Query expansion
    └─ Intent classification
    ↓
Candidate Retrieval (1000 jobs)
    ├─ BM25 (keyword matching)
    └─ Vector search (semantic)
    ↓
Ranking Model (top 20)
    ↓
Re-ranking & Diversification
    ↓
Results
```

