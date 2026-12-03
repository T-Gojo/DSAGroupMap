# AI Developer Coding Challenges

## 📋 Common Coding Problems for AI/ML Interviews

---

## 1. Implement K-Nearest Neighbors (KNN) from Scratch

**Problem**: Implement KNN classifier without using sklearn

```python
import numpy as np
from collections import Counter

class KNNClassifier:
    def __init__(self, k=3):
        self.k = k
        self.X_train = None
        self.y_train = None
    
    def fit(self, X, y):
        """Store training data"""
        self.X_train = np.array(X)
        self.y_train = np.array(y)
    
    def euclidean_distance(self, x1, x2):
        """Calculate Euclidean distance"""
        return np.sqrt(np.sum((x1 - x2) ** 2))
    
    def predict(self, X):
        """Predict labels for test data"""
        predictions = [self._predict_single(x) for x in X]
        return np.array(predictions)
    
    def _predict_single(self, x):
        """Predict label for single sample"""
        # Calculate distances to all training samples
        distances = [self.euclidean_distance(x, x_train) 
                    for x_train in self.X_train]
        
        # Get indices of k nearest neighbors
        k_indices = np.argsort(distances)[:self.k]
        
        # Get labels of k nearest neighbors
        k_nearest_labels = [self.y_train[i] for i in k_indices]
        
        # Return most common label
        most_common = Counter(k_nearest_labels).most_common(1)
        return most_common[0][0]

# Test
X_train = [[1, 2], [2, 3], [3, 4], [6, 7], [7, 8], [8, 9]]
y_train = [0, 0, 0, 1, 1, 1]
X_test = [[4, 5], [1, 1]]

knn = KNNClassifier(k=3)
knn.fit(X_train, y_train)
predictions = knn.predict(X_test)
print(f"Predictions: {predictions}")  # [0, 0] or [1, 0]
```

**Time Complexity**: O(n × d) for each prediction
**Space Complexity**: O(n × d) for storing training data

---

## 2. Implement Linear Regression from Scratch

**Problem**: Implement linear regression using gradient descent

```python
import numpy as np

class LinearRegression:
    def __init__(self, learning_rate=0.01, n_iterations=1000):
        self.lr = learning_rate
        self.n_iterations = n_iterations
        self.weights = None
        self.bias = None
        self.losses = []
    
    def fit(self, X, y):
        """Train the model"""
        n_samples, n_features = X.shape
        
        # Initialize parameters
        self.weights = np.zeros(n_features)
        self.bias = 0
        
        # Gradient descent
        for i in range(self.n_iterations):
            # Forward pass
            y_pred = self.predict(X)
            
            # Calculate loss (MSE)
            loss = np.mean((y - y_pred) ** 2)
            self.losses.append(loss)
            
            # Calculate gradients
            dw = (1 / n_samples) * np.dot(X.T, (y_pred - y))
            db = (1 / n_samples) * np.sum(y_pred - y)
            
            # Update parameters
            self.weights -= self.lr * dw
            self.bias -= self.lr * db
            
            if i % 100 == 0:
                print(f"Iteration {i}, Loss: {loss:.4f}")
    
    def predict(self, X):
        """Make predictions"""
        return np.dot(X, self.weights) + self.bias

# Test
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([2, 4, 6, 8, 10])

model = LinearRegression(learning_rate=0.01, n_iterations=1000)
model.fit(X, y)

# Predict
X_test = np.array([[6], [7]])
predictions = model.predict(X_test)
print(f"Predictions: {predictions}")  # Should be close to [12, 14]
```

---

## 3. Implement Softmax and Cross-Entropy Loss

**Problem**: Implement softmax activation and cross-entropy loss

```python
import numpy as np

def softmax(logits):
    """
    Compute softmax values for each set of scores
    
    Args:
        logits: numpy array of shape (n_samples, n_classes)
    
    Returns:
        probabilities: numpy array of same shape
    """
    # Subtract max for numerical stability
    exp_logits = np.exp(logits - np.max(logits, axis=1, keepdims=True))
    return exp_logits / np.sum(exp_logits, axis=1, keepdims=True)

def cross_entropy_loss(y_true, y_pred):
    """
    Compute cross-entropy loss
    
    Args:
        y_true: true labels (one-hot encoded), shape (n_samples, n_classes)
        y_pred: predicted probabilities, shape (n_samples, n_classes)
    
    Returns:
        loss: scalar value
    """
    n_samples = y_true.shape[0]
    
    # Clip predictions to avoid log(0)
    y_pred = np.clip(y_pred, 1e-7, 1 - 1e-7)
    
    # Calculate cross-entropy
    loss = -np.sum(y_true * np.log(y_pred)) / n_samples
    return loss

# Test
logits = np.array([[2.0, 1.0, 0.1],
                   [1.0, 3.0, 0.2],
                   [0.1, 0.2, 3.0]])

probabilities = softmax(logits)
print("Softmax probabilities:")
print(probabilities)
print(f"Sum of each row: {np.sum(probabilities, axis=1)}")  # Should be [1, 1, 1]

# One-hot encoded labels
y_true = np.array([[1, 0, 0],
                   [0, 1, 0],
                   [0, 0, 1]])

loss = cross_entropy_loss(y_true, probabilities)
print(f"Cross-entropy loss: {loss:.4f}")
```

---

## 4. Implement Confusion Matrix and Metrics

**Problem**: Calculate precision, recall, F1-score from scratch

```python
import numpy as np

def confusion_matrix(y_true, y_pred, n_classes):
    """
    Compute confusion matrix
    
    Returns:
        matrix: shape (n_classes, n_classes)
                rows = true labels, cols = predicted labels
    """
    matrix = np.zeros((n_classes, n_classes), dtype=int)
    
    for true, pred in zip(y_true, y_pred):
        matrix[true][pred] += 1
    
    return matrix

def calculate_metrics(y_true, y_pred, n_classes):
    """Calculate precision, recall, F1 for each class"""
    cm = confusion_matrix(y_true, y_pred, n_classes)
    
    metrics = {}
    for class_idx in range(n_classes):
        # True Positives
        tp = cm[class_idx][class_idx]
        
        # False Positives (predicted as class but actually other classes)
        fp = np.sum(cm[:, class_idx]) - tp
        
        # False Negatives (actually class but predicted as other classes)
        fn = np.sum(cm[class_idx, :]) - tp
        
        # True Negatives
        tn = np.sum(cm) - tp - fp - fn
        
        # Calculate metrics
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        accuracy = (tp + tn) / np.sum(cm)
        
        metrics[f'class_{class_idx}'] = {
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'accuracy': accuracy
        }
    
    return cm, metrics

# Test
y_true = np.array([0, 1, 2, 0, 1, 2, 0, 1, 2])
y_pred = np.array([0, 2, 2, 0, 1, 1, 0, 1, 2])

cm, metrics = calculate_metrics(y_true, y_pred, n_classes=3)

print("Confusion Matrix:")
print(cm)
print("\nMetrics:")
for class_name, class_metrics in metrics.items():
    print(f"\n{class_name}:")
    for metric_name, value in class_metrics.items():
        print(f"  {metric_name}: {value:.4f}")
```

---

## 5. Implement Train-Test Split

**Problem**: Split data into train and test sets with stratification

```python
import numpy as np

def train_test_split(X, y, test_size=0.2, random_state=None, stratify=False):
    """
    Split data into train and test sets
    
    Args:
        X: features array
        y: labels array
        test_size: proportion of test set
        random_state: random seed
        stratify: whether to maintain class distribution
    
    Returns:
        X_train, X_test, y_train, y_test
    """
    if random_state is not None:
        np.random.seed(random_state)
    
    n_samples = len(X)
    n_test = int(n_samples * test_size)
    
    if stratify:
        # Stratified split
        X_train, X_test = [], []
        y_train, y_test = [], []
        
        unique_classes = np.unique(y)
        for class_label in unique_classes:
            # Get indices for this class
            class_indices = np.where(y == class_label)[0]
            n_class_samples = len(class_indices)
            n_class_test = int(n_class_samples * test_size)
            
            # Shuffle and split
            np.random.shuffle(class_indices)
            test_indices = class_indices[:n_class_test]
            train_indices = class_indices[n_class_test:]
            
            X_train.extend(X[train_indices])
            X_test.extend(X[test_indices])
            y_train.extend(y[train_indices])
            y_test.extend(y[test_indices])
        
        return (np.array(X_train), np.array(X_test), 
                np.array(y_train), np.array(y_test))
    else:
        # Random split
        indices = np.arange(n_samples)
        np.random.shuffle(indices)
        
        test_indices = indices[:n_test]
        train_indices = indices[n_test:]
        
        return (X[train_indices], X[test_indices],
                y[train_indices], y[test_indices])

# Test
X = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], 
              [11, 12], [13, 14], [15, 16], [17, 18], [19, 20]])
y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=True
)

print(f"Train set size: {len(X_train)}")
print(f"Test set size: {len(X_test)}")
print(f"Train labels distribution: {np.bincount(y_train)}")
print(f"Test labels distribution: {np.bincount(y_test)}")
```

---

## 6. Implement Batch Normalization

**Problem**: Implement batch normalization layer

```python
import numpy as np

class BatchNormalization:
    def __init__(self, epsilon=1e-5, momentum=0.9):
        self.epsilon = epsilon
        self.momentum = momentum
        self.running_mean = None
        self.running_var = None
        self.gamma = None  # Scale parameter
        self.beta = None   # Shift parameter
    
    def forward(self, X, training=True):
        """
        Forward pass
        
        Args:
            X: input of shape (batch_size, features)
            training: whether in training mode
        
        Returns:
            normalized output
        """
        if self.gamma is None:
            # Initialize parameters
            n_features = X.shape[1]
            self.gamma = np.ones(n_features)
            self.beta = np.zeros(n_features)
            self.running_mean = np.zeros(n_features)
            self.running_var = np.ones(n_features)
        
        if training:
            # Calculate batch statistics
            batch_mean = np.mean(X, axis=0)
            batch_var = np.var(X, axis=0)
            
            # Update running statistics
            self.running_mean = (self.momentum * self.running_mean + 
                               (1 - self.momentum) * batch_mean)
            self.running_var = (self.momentum * self.running_var + 
                              (1 - self.momentum) * batch_var)
            
            # Normalize
            X_normalized = (X - batch_mean) / np.sqrt(batch_var + self.epsilon)
        else:
            # Use running statistics
            X_normalized = ((X - self.running_mean) / 
                          np.sqrt(self.running_var + self.epsilon))
        
        # Scale and shift
        output = self.gamma * X_normalized + self.beta
        
        return output

# Test
bn = BatchNormalization()

# Training
X_train = np.random.randn(32, 10)  # batch_size=32, features=10
output_train = bn.forward(X_train, training=True)

print(f"Training output mean: {np.mean(output_train, axis=0)}")
print(f"Training output std: {np.std(output_train, axis=0)}")

# Inference
X_test = np.random.randn(16, 10)
output_test = bn.forward(X_test, training=False)

print(f"\nTest output shape: {output_test.shape}")
```

---

## 7. Implement Attention Mechanism

**Problem**: Implement scaled dot-product attention

```python
import numpy as np

def scaled_dot_product_attention(Q, K, V, mask=None):
    """
    Compute scaled dot-product attention
    
    Args:
        Q: Query matrix (batch_size, seq_len, d_k)
        K: Key matrix (batch_size, seq_len, d_k)
        V: Value matrix (batch_size, seq_len, d_v)
        mask: Optional mask (batch_size, seq_len, seq_len)
    
    Returns:
        output: Attention output (batch_size, seq_len, d_v)
        attention_weights: Attention weights (batch_size, seq_len, seq_len)
    """
    d_k = Q.shape[-1]
    
    # Calculate attention scores
    scores = np.matmul(Q, K.transpose(0, 2, 1)) / np.sqrt(d_k)
    
    # Apply mask if provided
    if mask is not None:
        scores = np.where(mask == 0, -1e9, scores)
    
    # Apply softmax
    attention_weights = softmax(scores, axis=-1)
    
    # Calculate output
    output = np.matmul(attention_weights, V)
    
    return output, attention_weights

def softmax(x, axis=-1):
    """Numerically stable softmax"""
    exp_x = np.exp(x - np.max(x, axis=axis, keepdims=True))
    return exp_x / np.sum(exp_x, axis=axis, keepdims=True)

# Test
batch_size, seq_len, d_k, d_v = 2, 4, 8, 8

Q = np.random.randn(batch_size, seq_len, d_k)
K = np.random.randn(batch_size, seq_len, d_k)
V = np.random.randn(batch_size, seq_len, d_v)

output, attention_weights = scaled_dot_product_attention(Q, K, V)

print(f"Output shape: {output.shape}")
print(f"Attention weights shape: {attention_weights.shape}")
print(f"Attention weights sum (should be 1): {np.sum(attention_weights[0, 0, :]):.4f}")
```

---

## 8. Implement Data Augmentation

**Problem**: Implement common data augmentation techniques

```python
import numpy as np

class DataAugmentation:
    @staticmethod
    def add_noise(X, noise_factor=0.1):
        """Add Gaussian noise"""
        noise = np.random.normal(0, noise_factor, X.shape)
        return X + noise
    
    @staticmethod
    def random_rotation(X, max_angle=15):
        """Rotate data (for 2D data)"""
        angle = np.random.uniform(-max_angle, max_angle)
        theta = np.radians(angle)
        
        rotation_matrix = np.array([
            [np.cos(theta), -np.sin(theta)],
            [np.sin(theta), np.cos(theta)]
        ])
        
        return np.dot(X, rotation_matrix.T)
    
    @staticmethod
    def random_scale(X, scale_range=(0.8, 1.2)):
        """Random scaling"""
        scale = np.random.uniform(*scale_range)
        return X * scale
    
    @staticmethod
    def mixup(X1, X2, y1, y2, alpha=0.2):
        """Mixup augmentation"""
        lambda_param = np.random.beta(alpha, alpha)
        X_mixed = lambda_param * X1 + (1 - lambda_param) * X2
        y_mixed = lambda_param * y1 + (1 - lambda_param) * y2
        return X_mixed, y_mixed

# Test
X = np.random.randn(100, 2)

aug = DataAugmentation()

# Add noise
X_noisy = aug.add_noise(X, noise_factor=0.1)

# Rotate
X_rotated = aug.random_rotation(X, max_angle=15)

# Scale
X_scaled = aug.random_scale(X, scale_range=(0.9, 1.1))

print(f"Original shape: {X.shape}")
print(f"Augmented shapes: {X_noisy.shape}, {X_rotated.shape}, {X_scaled.shape}")
```

---

## Interview Tips

### When Solving Coding Problems:

1. **Clarify Requirements**
   - Ask about input/output formats
   - Confirm edge cases
   - Understand constraints

2. **Explain Your Approach**
   - Start with brute force
   - Discuss optimization
   - Mention trade-offs

3. **Write Clean Code**
   - Use meaningful variable names
   - Add comments
   - Handle edge cases

4. **Test Your Solution**
   - Create test cases
   - Test edge cases
   - Verify correctness

5. **Analyze Complexity**
   - Time complexity
   - Space complexity
   - Discuss improvements

### Common Patterns:
- **Sliding Window**: Sequence problems
- **Two Pointers**: Array problems
- **Dynamic Programming**: Optimization problems
- **Backtracking**: Combinatorial problems
- **Divide and Conquer**: Recursive problems

