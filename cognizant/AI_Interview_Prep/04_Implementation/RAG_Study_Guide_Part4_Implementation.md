# RAG Interview Preparation Study Guide - Part 4: Practical Implementation

## Table of Contents
1. [PDF Data Extraction](#pdf-data-extraction)
2. [Complete RAG Pipeline](#complete-rag-pipeline)
3. [Production Best Practices](#production-best-practices)
4. [Common Interview Coding Problems](#common-interview-coding-problems)

---

## 1. PDF Data Extraction

### Python Libraries for PDF Processing

#### PDFMiner
**Purpose**: Extract text and layout information from PDFs

**Installation**:
```bash
pip install pdfminer.six
```

**Basic Usage**:
```python
from pdfminer.high_level import extract_text

# Extract all text
text = extract_text('document.pdf')
print(text)

# Extract from specific pages
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer

for page_layout in extract_pages('document.pdf'):
    for element in page_layout:
        if isinstance(element, LTTextContainer):
            print(element.get_text())
```

**Pros**:
- Detailed layout information
- Handles complex PDFs
- Extracts coordinates

**Cons**:
- Doesn't understand table structure
- Plain text output
- Requires post-processing

#### Tabula-py
**Purpose**: Extract tables from PDFs

**Installation**:
```bash
pip install tabula-py
# Requires Java
```

**Usage**:
```python
import tabula

# Extract all tables
tables = tabula.read_pdf('document.pdf', pages='all')

# Extract specific table
df = tabula.read_pdf(
    'document.pdf',
    pages='1',
    area=[100, 0, 500, 800],  # [top, left, bottom, right]
    columns=[200, 400, 600]    # Column separators
)

# Save as CSV
tabula.convert_into('document.pdf', 'output.csv', output_format='csv')
```

**Pros**:
- Preserves table structure
- Outputs to DataFrame
- Good for structured data

**Cons**:
- Requires Java
- May struggle with complex layouts
- Needs manual area specification

#### PyPDF2
**Purpose**: Simple PDF manipulation

```python
import PyPDF2

with open('document.pdf', 'rb') as file:
    reader = PyPDF2.PdfReader(file)
    
    # Get number of pages
    num_pages = len(reader.pages)
    
    # Extract text from page
    page = reader.pages[0]
    text = page.extract_text()
```

**Pros**: Simple, lightweight
**Cons**: Basic text extraction only

### Handling Different PDF Types

#### 1. Text-Based PDFs
```python
def extract_text_pdf(pdf_path):
    """Extract text from native PDF"""
    from pdfminer.high_level import extract_text
    return extract_text(pdf_path)
```

#### 2. Scanned PDFs (OCR Required)
```python
def extract_scanned_pdf(pdf_path):
    """Extract text from scanned PDF using OCR"""
    import pytesseract
    from pdf2image import convert_from_path
    
    # Convert PDF to images
    images = convert_from_path(pdf_path)
    
    text = ""
    for image in images:
        # Apply OCR
        text += pytesseract.image_to_string(image)
    
    return text
```

**OCR Setup**:
```bash
# Install Tesseract
# macOS: brew install tesseract
# Ubuntu: sudo apt-get install tesseract-ocr

# Install Python packages
pip install pytesseract pdf2image
```

#### 3. PDFs with Tables
```python
def extract_pdf_with_tables(pdf_path):
    """Extract both text and tables"""
    import tabula
    from pdfminer.high_level import extract_text
    
    # Extract text
    text = extract_text(pdf_path)
    
    # Extract tables
    tables = tabula.read_pdf(pdf_path, pages='all')
    
    # Combine
    result = {
        'text': text,
        'tables': [df.to_dict() for df in tables]
    }
    
    return result
```

#### 4. PDFs with Images
```python
def extract_pdf_with_images(pdf_path):
    """Extract text and images"""
    import fitz  # PyMuPDF
    
    doc = fitz.open(pdf_path)
    
    text = ""
    images = []
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # Extract text
        text += page.get_text()
        
        # Extract images
        image_list = page.get_images()
        for img_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)
            images.append({
                'page': page_num,
                'data': base_image['image'],
                'ext': base_image['ext']
            })
    
    return {'text': text, 'images': images}
```

### Complete PDF Processing Pipeline

```python
class PDFProcessor:
    def __init__(self):
        self.text_extractor = extract_text
        
    def process_pdf(self, pdf_path):
        """Complete PDF processing"""
        
        # 1. Detect PDF type
        pdf_type = self._detect_pdf_type(pdf_path)
        
        # 2. Extract based on type
        if pdf_type == 'scanned':
            text = self._extract_with_ocr(pdf_path)
        else:
            text = self._extract_text(pdf_path)
        
        # 3. Extract tables
        tables = self._extract_tables(pdf_path)
        
        # 4. Clean text
        text = self._clean_text(text)
        
        # 5. Combine results
        return {
            'text': text,
            'tables': tables,
            'metadata': self._extract_metadata(pdf_path)
        }
    
    def _detect_pdf_type(self, pdf_path):
        """Detect if PDF is scanned or native"""
        import PyPDF2
        
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            page = reader.pages[0]
            text = page.extract_text()
            
            # If very little text, likely scanned
            return 'scanned' if len(text.strip()) < 50 else 'native'
    
    def _clean_text(self, text):
        """Clean extracted text"""
        import re
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters
        text = re.sub(r'[^\w\s.,!?-]', '', text)
        
        return text.strip()
```

---

## 2. Complete RAG Pipeline

### End-to-End Implementation

```python
from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI

class RAGPipeline:
    def __init__(self, openai_api_key):
        self.embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)
        self.llm = OpenAI(temperature=0, openai_api_key=openai_api_key)
        self.vector_store = None
        
    def ingest_documents(self, pdf_paths):
        """Step 1: Load and process documents"""
        documents = []
        
        for pdf_path in pdf_paths:
            # Load PDF
            loader = PyPDFLoader(pdf_path)
            docs = loader.load()
            documents.extend(docs)
        
        # Split into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        
        chunks = text_splitter.split_documents(documents)
        
        # Add metadata
        for i, chunk in enumerate(chunks):
            chunk.metadata['chunk_id'] = i
            chunk.metadata['source'] = chunk.metadata.get('source', 'unknown')
        
        return chunks
    
    def create_vector_store(self, chunks):
        """Step 2: Create embeddings and vector store"""
        self.vector_store = FAISS.from_documents(
            chunks,
            self.embeddings
        )
        
        # Save for later use
        self.vector_store.save_local("vector_store")
        
        return self.vector_store
    
    def load_vector_store(self, path="vector_store"):
        """Load existing vector store"""
        self.vector_store = FAISS.load_local(
            path,
            self.embeddings
        )
        return self.vector_store
    
    def create_qa_chain(self, retriever_kwargs=None):
        """Step 3: Create QA chain"""
        if retriever_kwargs is None:
            retriever_kwargs = {"k": 5}
        
        retriever = self.vector_store.as_retriever(
            search_kwargs=retriever_kwargs
        )
        
        qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            return_source_documents=True
        )
        
        return qa_chain
    
    def query(self, question, qa_chain=None):
        """Step 4: Query the system"""
        if qa_chain is None:
            qa_chain = self.create_qa_chain()
        
        result = qa_chain({"query": question})
        
        return {
            'answer': result['result'],
            'sources': [
                {
                    'content': doc.page_content,
                    'metadata': doc.metadata
                }
                for doc in result['source_documents']
            ]
        }

# Usage
pipeline = RAGPipeline(openai_api_key="your-key")

# Ingest documents
chunks = pipeline.ingest_documents(['doc1.pdf', 'doc2.pdf'])

# Create vector store
pipeline.create_vector_store(chunks)

# Query
result = pipeline.query("What is RAG?")
print(result['answer'])
```


### Production-Ready RAG with Error Handling

```python
import logging
from typing import List, Dict, Optional
from dataclasses import dataclass

@dataclass
class RAGConfig:
    chunk_size: int = 1000
    chunk_overlap: int = 200
    top_k: int = 5
    temperature: float = 0.0
    model_name: str = "gpt-3.5-turbo"

class ProductionRAGPipeline:
    def __init__(self, config: RAGConfig):
        self.config = config
        self.logger = logging.getLogger(__name__)
        self._setup_logging()
        
    def _setup_logging(self):
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
    
    def ingest_with_validation(self, pdf_paths: List[str]) -> List[Dict]:
        """Ingest with error handling and validation"""
        chunks = []
        failed_files = []
        
        for pdf_path in pdf_paths:
            try:
                self.logger.info(f"Processing {pdf_path}")
                
                # Validate file exists
                if not os.path.exists(pdf_path):
                    raise FileNotFoundError(f"File not found: {pdf_path}")
                
                # Load and process
                loader = PyPDFLoader(pdf_path)
                docs = loader.load()
                
                # Validate content
                if not docs or len(docs) == 0:
                    raise ValueError(f"No content extracted from {pdf_path}")
                
                # Split
                text_splitter = RecursiveCharacterTextSplitter(
                    chunk_size=self.config.chunk_size,
                    chunk_overlap=self.config.chunk_overlap
                )
                file_chunks = text_splitter.split_documents(docs)
                
                chunks.extend(file_chunks)
                self.logger.info(f"Successfully processed {pdf_path}: {len(file_chunks)} chunks")
                
            except Exception as e:
                self.logger.error(f"Failed to process {pdf_path}: {str(e)}")
                failed_files.append({'file': pdf_path, 'error': str(e)})
        
        return {
            'chunks': chunks,
            'failed_files': failed_files,
            'success_count': len(pdf_paths) - len(failed_files)
        }
    
    def query_with_fallback(self, question: str) -> Dict:
        """Query with fallback and error handling"""
        try:
            # Primary query
            result = self.qa_chain({"query": question})
            
            # Validate response
            if not result.get('result'):
                raise ValueError("Empty response from LLM")
            
            return {
                'success': True,
                'answer': result['result'],
                'sources': result.get('source_documents', []),
                'confidence': self._calculate_confidence(result)
            }
            
        except Exception as e:
            self.logger.error(f"Query failed: {str(e)}")
            
            # Fallback response
            return {
                'success': False,
                'answer': "I apologize, but I encountered an error processing your question.",
                'error': str(e),
                'sources': []
            }
    
    def _calculate_confidence(self, result: Dict) -> float:
        """Calculate confidence score based on retrieval"""
        sources = result.get('source_documents', [])
        
        if not sources:
            return 0.0
        
        # Simple heuristic: more sources = higher confidence
        # In production, use actual similarity scores
        return min(len(sources) / 10.0, 1.0)
```

---

## 3. Production Best Practices

### Monitoring and Logging

```python
import time
from functools import wraps

def monitor_performance(func):
    """Decorator to monitor function performance"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        
        try:
            result = func(*args, **kwargs)
            duration = time.time() - start_time
            
            # Log metrics
            logging.info(f"{func.__name__} completed in {duration:.2f}s")
            
            return result
            
        except Exception as e:
            duration = time.time() - start_time
            logging.error(f"{func.__name__} failed after {duration:.2f}s: {str(e)}")
            raise
    
    return wrapper

class MonitoredRAGPipeline(ProductionRAGPipeline):
    @monitor_performance
    def query(self, question: str) -> Dict:
        """Monitored query execution"""
        return super().query_with_fallback(question)
```

### Caching Strategy

```python
from functools import lru_cache
import hashlib

class CachedRAGPipeline(ProductionRAGPipeline):
    def __init__(self, config: RAGConfig):
        super().__init__(config)
        self.cache = {}
    
    def _get_cache_key(self, question: str) -> str:
        """Generate cache key from question"""
        return hashlib.md5(question.encode()).hexdigest()
    
    def query_with_cache(self, question: str) -> Dict:
        """Query with caching"""
        cache_key = self._get_cache_key(question)
        
        # Check cache
        if cache_key in self.cache:
            self.logger.info(f"Cache hit for question: {question[:50]}...")
            return self.cache[cache_key]
        
        # Query and cache
        result = self.query(question)
        self.cache[cache_key] = result
        
        return result
```

### Rate Limiting

```python
import time
from collections import deque

class RateLimitedRAGPipeline(ProductionRAGPipeline):
    def __init__(self, config: RAGConfig, max_requests_per_minute: int = 60):
        super().__init__(config)
        self.max_requests = max_requests_per_minute
        self.request_times = deque()
    
    def _check_rate_limit(self):
        """Check if rate limit exceeded"""
        now = time.time()
        
        # Remove requests older than 1 minute
        while self.request_times and self.request_times[0] < now - 60:
            self.request_times.popleft()
        
        # Check limit
        if len(self.request_times) >= self.max_requests:
            wait_time = 60 - (now - self.request_times[0])
            raise Exception(f"Rate limit exceeded. Wait {wait_time:.1f}s")
        
        # Record request
        self.request_times.append(now)
    
    def query(self, question: str) -> Dict:
        """Rate-limited query"""
        self._check_rate_limit()
        return super().query(question)
```

### Security Best Practices

```python
import re

class SecureRAGPipeline(ProductionRAGPipeline):
    def sanitize_input(self, text: str) -> str:
        """Sanitize user input"""
        # Remove potential injection attempts
        text = re.sub(r'[<>{}]', '', text)
        
        # Limit length
        max_length = 1000
        if len(text) > max_length:
            text = text[:max_length]
        
        return text.strip()
    
    def mask_pii(self, text: str) -> str:
        """Mask personally identifiable information"""
        # Email
        text = re.sub(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            '[EMAIL]',
            text
        )
        
        # Phone numbers
        text = re.sub(
            r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
            '[PHONE]',
            text
        )
        
        # SSN
        text = re.sub(
            r'\b\d{3}-\d{2}-\d{4}\b',
            '[SSN]',
            text
        )
        
        return text
    
    def query(self, question: str) -> Dict:
        """Secure query with input sanitization"""
        # Sanitize input
        question = self.sanitize_input(question)
        
        # Query
        result = super().query(question)
        
        # Mask PII in response
        if result.get('answer'):
            result['answer'] = self.mask_pii(result['answer'])
        
        return result
```

---

## 4. Common Interview Coding Problems

### Problem 1: Longest Substring Without Repeating Characters

**Problem**: Given a string, find the length of the longest substring without repeating characters.

**Example**:
```
Input: "abcabcbb"
Output: 3 (substring "abc")

Input: "bbbbb"
Output: 1 (substring "b")

Input: "pwwkew"
Output: 3 (substring "wke")
```

**Solution: Sliding Window**

```python
def longest_substring_without_repeating(s: str) -> int:
    """
    Time Complexity: O(n)
    Space Complexity: O(min(n, m)) where m is charset size
    """
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        # If character already in window, shrink from left
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        # Add current character
        char_set.add(s[right])
        
        # Update max length
        max_length = max(max_length, right - left + 1)
    
    return max_length

# Test cases
print(longest_substring_without_repeating("abcabcbb"))  # 3
print(longest_substring_without_repeating("bbbbb"))     # 1
print(longest_substring_without_repeating("pwwkew"))    # 3
```

**Step-by-Step Walkthrough**:
```
String: "abcabcbb"

Step 1: right=0, char='a'
  char_set = {'a'}
  max_length = 1

Step 2: right=1, char='b'
  char_set = {'a', 'b'}
  max_length = 2

Step 3: right=2, char='c'
  char_set = {'a', 'b', 'c'}
  max_length = 3

Step 4: right=3, char='a' (duplicate!)
  Remove 'a' from left: char_set = {'b', 'c'}
  left = 1
  Add 'a': char_set = {'b', 'c', 'a'}
  max_length = 3

... continues
```

**Alternative: Using HashMap**

```python
def longest_substring_hashmap(s: str) -> int:
    """
    Using hashmap to store last seen index
    """
    char_index = {}
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        char = s[right]
        
        # If char seen and in current window
        if char in char_index and char_index[char] >= left:
            left = char_index[char] + 1
        
        # Update last seen index
        char_index[char] = right
        
        # Update max length
        max_length = max(max_length, right - left + 1)
    
    return max_length
```

### Problem 2: Implement Cosine Similarity

```python
import numpy as np

def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """
    Calculate cosine similarity between two vectors
    
    Args:
        vec1: First vector
        vec2: Second vector
    
    Returns:
        Cosine similarity score (-1 to 1)
    """
    # Calculate dot product
    dot_product = np.dot(vec1, vec2)
    
    # Calculate magnitudes
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    # Handle zero vectors
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    # Calculate cosine similarity
    return dot_product / (norm1 * norm2)

# Test
vec1 = np.array([1, 2, 3])
vec2 = np.array([4, 5, 6])
similarity = cosine_similarity(vec1, vec2)
print(f"Cosine Similarity: {similarity:.4f}")
```

### Problem 3: Implement Simple Text Chunker

```python
def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """
    Split text into overlapping chunks
    
    Args:
        text: Input text
        chunk_size: Size of each chunk
        overlap: Overlap between chunks
    
    Returns:
        List of text chunks
    """
    chunks = []
    start = 0
    
    while start < len(text):
        # Get chunk
        end = start + chunk_size
        chunk = text[start:end]
        
        # Add to list
        chunks.append(chunk)
        
        # Move start position (with overlap)
        start += chunk_size - overlap
    
    return chunks

# Test
text = "This is a sample text. " * 100
chunks = chunk_text(text, chunk_size=100, overlap=20)
print(f"Created {len(chunks)} chunks")
print(f"First chunk: {chunks[0][:50]}...")
```

### Problem 4: Implement Top-K Retrieval

```python
from typing import List, Tuple
import heapq

def top_k_similar(
    query_embedding: np.ndarray,
    document_embeddings: List[np.ndarray],
    k: int = 5
) -> List[Tuple[int, float]]:
    """
    Find top K most similar documents
    
    Args:
        query_embedding: Query vector
        document_embeddings: List of document vectors
        k: Number of results to return
    
    Returns:
        List of (index, similarity_score) tuples
    """
    similarities = []
    
    for idx, doc_embedding in enumerate(document_embeddings):
        similarity = cosine_similarity(query_embedding, doc_embedding)
        similarities.append((similarity, idx))
    
    # Get top K using heap (efficient for large datasets)
    top_k = heapq.nlargest(k, similarities)
    
    # Return as (index, score)
    return [(idx, score) for score, idx in top_k]

# Test
query = np.array([1, 2, 3])
docs = [
    np.array([1, 2, 3]),
    np.array([4, 5, 6]),
    np.array([1, 1, 1]),
    np.array([2, 3, 4])
]

results = top_k_similar(query, docs, k=2)
print("Top 2 similar documents:")
for idx, score in results:
    print(f"  Document {idx}: {score:.4f}")
```

**Interview Tips**:
1. Always explain your approach before coding
2. Discuss time and space complexity
3. Handle edge cases (empty strings, zero vectors)
4. Write clean, readable code with comments
5. Test with examples

