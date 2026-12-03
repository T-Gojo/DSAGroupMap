# Production ML Best Practices

## 🚀 Complete Guide to Deploying ML Models in Production

---

## Overview

Production ML is 10% data science and 90% software engineering. This guide covers best practices for deploying, monitoring, and maintaining ML models in production environments.

---

## 1. Model Deployment Strategies

### A. Deployment Patterns

**1. Shadow Deployment**
```python
# Run new model alongside old model without affecting users
def predict(features):
    # Production model
    prod_prediction = prod_model.predict(features)
    
    # Shadow model (log only, don't serve)
    shadow_prediction = shadow_model.predict(features)
    log_prediction(shadow_prediction, model='shadow')
    
    return prod_prediction  # Only serve production model
```

**Benefits**: Test new model with real traffic, no user impact
**Use case**: Initial validation before full deployment

**2. Canary Deployment**
```python
def route_traffic(user_id):
    # Route 5% traffic to new model
    if hash(user_id) % 100 < 5:
        return new_model.predict(features)
    else:
        return old_model.predict(features)
```

**Benefits**: Gradual rollout, easy rollback
**Use case**: Incremental deployment (5% → 25% → 50% → 100%)

**3. Blue-Green Deployment**
```
Blue (Current): 100% traffic
Green (New): 0% traffic

Switch:
Blue: 0% traffic
Green: 100% traffic
```

**Benefits**: Instant rollback, zero downtime
**Use case**: Major model updates

**4. Multi-Armed Bandit**
```python
def select_model(context):
    # Thompson Sampling
    models = ['model_a', 'model_b', 'model_c']
    
    # Sample from posterior distributions
    samples = [beta.rvs(successes[m], failures[m]) for m in models]
    
    # Select model with highest sample
    selected = models[np.argmax(samples)]
    return selected
```

**Benefits**: Automatic optimization, continuous learning
**Use case**: Multiple model variants

---

## 2. Model Serving Architecture

### A. Serving Patterns

**1. Online Serving (Real-time)**
```python
# REST API with FastAPI
from fastapi import FastAPI
import joblib

app = FastAPI()
model = joblib.load('model.pkl')

@app.post("/predict")
async def predict(features: dict):
    # Feature preprocessing
    X = preprocess(features)
    
    # Prediction
    prediction = model.predict(X)
    confidence = model.predict_proba(X).max()
    
    return {
        'prediction': prediction.tolist(),
        'confidence': float(confidence),
        'model_version': '1.2.0'
    }
```

**Characteristics**:
- Latency: < 100ms
- Use case: Real-time recommendations, fraud detection
- Infrastructure: Load balancer + multiple instances

**2. Batch Serving (Offline)**
