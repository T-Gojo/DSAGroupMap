# FastAPI Interview Questions - Complete Guide

## 📋 Table of Contents
1. [Basics (Q1-Q15)](#basics)
2. [Async & Performance (Q16-Q25)](#async--performance)
3. [Pydantic & Validation (Q26-Q35)](#pydantic--validation)
4. [Dependency Injection (Q36-Q45)](#dependency-injection)
5. [Authentication & Security (Q46-Q55)](#authentication--security)
6. [Advanced Topics (Q56-Q65)](#advanced-topics)
7. [Production & Deployment (Q66-Q75)](#production--deployment)

---

## Basics

### Q1: What is FastAPI and what makes it fast?

**Answer**:

FastAPI is a modern, high-performance web framework for building APIs with Python 3.7+ based on standard Python type hints.

**What makes it fast**:

1. **ASGI (Asynchronous Server Gateway Interface)**
   - Async/await support
   - Non-blocking I/O operations
   - Handles thousands of concurrent connections

2. **Starlette**
   - High-performance ASGI framework
   - Efficient routing and middleware

3. **Pydantic**
   - Fast data validation using C extensions
   - Type-based serialization/deserialization

4. **uvloop** (optional)
   - Faster event loop implementation
   - 2-4x faster than default asyncio

**Performance comparison**:
```
FastAPI: 20,000-30,000 req/s
Flask: 4,000-6,000 req/s
Django: 2,000-3,000 req/s
```

**Example**:
```python
from fastapi import FastAPI

app = FastAPI()

@app.get('/')
async def root():
    return {'message': 'Hello World'}

# Run with: uvicorn main:app --reload
```

---

### Q2: Explain the difference between `def` and `async def` in FastAPI

**Answer**:

FastAPI supports both synchronous and asynchronous functions.

**async def (Asynchronous)**:
```python
@app.get('/users/{user_id}')
async def get_user(user_id: int):
    # Non-blocking I/O operations
    async with httpx.AsyncClient() as client:
        response = await client.get(f'https://api.example.com/users/{user_id}')
    return response.json()
```

**def (Synchronous)**:
```python
@app.get('/compute')
def compute():
    # CPU-bound operation
    result = expensive_calculation()
    return {'result': result}
```

**When to use which**:

**Use `async def` for**:
- Database queries
- External API calls
- File I/O operations
- Network requests
- Any I/O-bound operations

**Use `def` for**:
- CPU-intensive calculations
- Synchronous libraries (requests, pandas)
- Simple operations without I/O

**Important**: FastAPI runs `def` functions in a thread pool, so they don't block the event loop.

**Example mixing both**:
```python
import httpx
import time

@app.get('/async-example')
async def async_example():
    # This is non-blocking
    async with httpx.AsyncClient() as client:
        response = await client.get('https://api.example.com/data')
    return response.json()

@app.get('/sync-example')
def sync_example():
    # This runs in thread pool
    time.sleep(1)  # Simulating CPU work
    return {'message': 'Done'}
```

---

### Q3: What is Pydantic and how does FastAPI use it?

**Answer**:

Pydantic is a data validation library that uses Python type hints to validate and parse data.

**FastAPI uses Pydantic for**:
1. Request body validation
2. Response serialization
3. Automatic API documentation
4. Type safety

**Basic example**:
```python
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field
from typing import Optional

app = FastAPI()

class User(BaseModel):
    id: int
    name: str = Field(..., min_length=1, max_length=50)
    email: EmailStr
    age: Optional[int] = Field(None, ge=0, le=150)
    is_active: bool = True
    
    class Config:
        schema_extra = {
            'example': {
                'id': 1,
                'name': 'John Doe',
                'email': 'john@example.com',
                'age': 30,
                'is_active': True
            }
        }

@app.post('/users', response_model=User)
async def create_user(user: User):
    # user is automatically validated
    # Invalid data returns 422 with details
    return user
```

**Validation features**:
```python
from pydantic import BaseModel, validator, root_validator
from datetime import datetime

class Event(BaseModel):
    name: str
    start_date: datetime
    end_date: datetime
    participants: int
    
    @validator('participants')
    def validate_participants(cls, v):
        if v < 1:
            raise ValueError('Must have at least 1 participant')
        return v
    
    @root_validator
    def validate_dates(cls, values):
        start = values.get('start_date')
        end = values.get('end_date')
        if start and end and end <= start:
            raise ValueError('end_date must be after start_date')
        return values
```

---

### Q4: How does FastAPI generate automatic API documentation?

**Answer**:

FastAPI automatically generates interactive API documentation using OpenAPI (Swagger) and JSON Schema.

**Accessing documentation**:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`

**How it works**:
```python
from fastapi import FastAPI, Query, Path
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title='My API',
    description='This is my awesome API',
    version='1.0.0'
)

class Item(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    tax: Optional[float] = None

@app.post(
    '/items',
    response_model=Item,
    summary='Create an item',
    description='Create a new item with all the information',
    response_description='The created item'
)
async def create_item(
    item: Item,
    x_token: str = Query(..., description='Security token')
):
    """
    Create an item with:
    
    - **name**: required name of the item
    - **description**: optional description
    - **price**: required price (must be positive)
    - **tax**: optional tax amount
    """
    return item

@app.get('/items/{item_id}')
async def read_item(
    item_id: int = Path(..., title='The ID of the item', ge=1),
    q: Optional[str] = Query(None, max_length=50)
):
    return {'item_id': item_id, 'q': q}
```

**Customizing documentation**:
```python
from fastapi import FastAPI
from fastapi.openapi.utils import get_openapi

app = FastAPI()

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title='Custom API',
        version='2.0.0',
        description='This is a custom OpenAPI schema',
        routes=app.routes,
    )
    
    # Add custom fields
    openapi_schema['info']['x-logo'] = {
        'url': 'https://example.com/logo.png'
    }
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi
```

---

### Q5: What are path parameters and query parameters in FastAPI?

**Answer**:

**Path Parameters** (part of URL path):
```python
from fastapi import Path

@app.get('/users/{user_id}')
async def get_user(
    user_id: int = Path(..., title='The ID of the user', ge=1)
):
    return {'user_id': user_id}

# Multiple path parameters
@app.get('/users/{user_id}/posts/{post_id}')
async def get_user_post(user_id: int, post_id: int):
    return {'user_id': user_id, 'post_id': post_id}

# With validation
@app.get('/items/{item_id}')
async def read_item(
    item_id: int = Path(..., ge=1, le=1000)
):
    return {'item_id': item_id}
```

**Query Parameters** (after `?` in URL):
```python
from fastapi import Query
from typing import Optional, List

@app.get('/items')
async def read_items(
    skip: int = 0,
    limit: int = 10,
    q: Optional[str] = None
):
    # /items?skip=0&limit=10&q=search
    return {'skip': skip, 'limit': limit, 'q': q}

# With validation
@app.get('/search')
async def search(
    q: str = Query(..., min_length=3, max_length=50),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100)
):
    return {'q': q, 'page': page, 'size': size}

# List query parameters
@app.get('/items')
async def read_items(
    tags: List[str] = Query([])
):
    # /items?tags=python&tags=fastapi&tags=web
    return {'tags': tags}

# Required vs Optional
@app.get('/users')
async def get_users(
    token: str = Query(...),  # Required
    limit: int = Query(10)     # Optional with default
):
    return {'token': token, 'limit': limit}
```

**Request Body** (JSON payload):
```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float

@app.post('/items')
async def create_item(item: Item):
    return item

# Multiple body parameters
@app.post('/items/{item_id}')
async def update_item(
    item_id: int,
    item: Item,
    user: User,
    importance: int = Body(...)
):
    return {'item_id': item_id, 'item': item, 'user': user, 'importance': importance}
```

---

### Q6: How do you handle request headers in FastAPI?

**Answer**:

**Reading headers**:
```python
from fastapi import Header
from typing import Optional

@app.get('/items')
async def read_items(
    user_agent: Optional[str] = Header(None),
    x_token: str = Header(...),
    x_request_id: Optional[str] = Header(None)
):
    return {
        'User-Agent': user_agent,
        'X-Token': x_token,
        'X-Request-ID': x_request_id
    }

# Note: FastAPI converts header names
# X-Token → x_token (underscores replace hyphens)
```

**Custom header validation**:
```python
from fastapi import Header, HTTPException

@app.get('/secure')
async def secure_endpoint(
    authorization: str = Header(..., regex='^Bearer .+$')
):
    if not authorization.startswith('Bearer '):
        raise HTTPException(status_code=401, detail='Invalid authorization header')
    
    token = authorization.split(' ')[1]
    return {'token': token}
```

**Setting response headers**:
```python
from fastapi import Response

@app.get('/items')
async def read_items(response: Response):
    response.headers['X-Custom-Header'] = 'Custom Value'
    response.headers['X-Request-ID'] = generate_request_id()
    return {'items': []}

# Or using Response class
from fastapi.responses import JSONResponse

@app.get('/items')
async def read_items():
    content = {'items': []}
    headers = {
        'X-Custom-Header': 'Custom Value',
        'X-Request-ID': generate_request_id()
    }
    return JSONResponse(content=content, headers=headers)
```

---

### Q7: What are response models in FastAPI?

**Answer**:

Response models define the structure of API responses and enable automatic validation, serialization, and documentation.

**Basic response model**:
```python
from pydantic import BaseModel
from typing import Optional

class UserIn(BaseModel):
    username: str
    password: str
    email: str
    full_name: Optional[str] = None

class UserOut(BaseModel):
    username: str
    email: str
    full_name: Optional[str] = None
    # Note: password is excluded

@app.post('/users', response_model=UserOut)
async def create_user(user: UserIn):
    # Save user to database
    # Return user (password will be automatically excluded)
    return user
```

**Response model features**:
```python
from typing import List

# List response
@app.get('/users', response_model=List[UserOut])
async def get_users():
    return get_all_users()

# Exclude unset values
@app.get('/users/{user_id}', response_model=UserOut, response_model_exclude_unset=True)
async def get_user(user_id: int):
    return get_user_by_id(user_id)

# Exclude None values
@app.get('/users/{user_id}', response_model=UserOut, response_model_exclude_none=True)
async def get_user(user_id: int):
    return get_user_by_id(user_id)

# Include/exclude specific fields
@app.get('/users/{user_id}', response_model=UserOut, response_model_include={'username', 'email'})
async def get_user(user_id: int):
    return get_user_by_id(user_id)
```

**Multiple response models**:
```python
from fastapi import status
from fastapi.responses import JSONResponse

class ErrorResponse(BaseModel):
    error: str
    detail: str

@app.get(
    '/users/{user_id}',
    response_model=UserOut,
    responses={
        200: {'model': UserOut},
        404: {'model': ErrorResponse},
        500: {'model': ErrorResponse}
    }
)
async def get_user(user_id: int):
    user = get_user_by_id(user_id)
    if not user:
        return JSONResponse(
            status_code=404,
            content={'error': 'Not Found', 'detail': 'User not found'}
        )
    return user
```

---

### Q8: How do you handle file uploads in FastAPI?

**Answer**:

**Single file upload**:
```python
from fastapi import File, UploadFile

@app.post('/upload')
async def upload_file(file: UploadFile = File(...)):
    # Read file
    contents = await file.read()
    
    # Save file
    with open(f'uploads/{file.filename}', 'wb') as f:
        f.write(contents)
    
    return {
        'filename': file.filename,
        'content_type': file.content_type,
        'size': len(contents)
    }
```

**Multiple files**:
```python
from typing import List

@app.post('/upload-multiple')
async def upload_multiple(files: List[UploadFile] = File(...)):
    results = []
    
    for file in files:
        contents = await file.read()
        
        # Save file
        with open(f'uploads/{file.filename}', 'wb') as f:
            f.write(contents)
        
        results.append({
            'filename': file.filename,
            'size': len(contents)
        })
    
    return {'files': results}
```

**Streaming large files**:
```python
import aiofiles

@app.post('/upload-large')
async def upload_large_file(file: UploadFile = File(...)):
    async with aiofiles.open(f'uploads/{file.filename}', 'wb') as f:
        while chunk := await file.read(1024 * 1024):  # 1MB chunks
            await f.write(chunk)
    
    return {'filename': file.filename}
```

**File with form data**:
```python
from fastapi import Form

@app.post('/upload-with-metadata')
async def upload_with_metadata(
    file: UploadFile = File(...),
    description: str = Form(...),
    tags: List[str] = Form([])
):
    contents = await file.read()
    
    return {
        'filename': file.filename,
        'description': description,
        'tags': tags,
        'size': len(contents)
    }
```

**File validation**:
```python
from fastapi import HTTPException

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB

@app.post('/upload-validated')
async def upload_validated(file: UploadFile = File(...)):
    # Check extension
    ext = file.filename.split('.')[-1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail='Invalid file type')
    
    # Check size
    contents = await file.read()
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail='File too large')
    
    # Save file
    with open(f'uploads/{file.filename}', 'wb') as f:
        f.write(contents)
    
    return {'filename': file.filename}
```

---

### Q9: What is dependency injection in FastAPI?

**Answer**:

Dependency injection is a design pattern where FastAPI automatically provides required dependencies to path operations.

**Basic dependency**:
```python
from fastapi import Depends

def get_db():
    db = Database()
    try:
        yield db
    finally:
        db.close()

@app.get('/users')
async def get_users(db = Depends(get_db)):
    return db.query(User).all()
```

**Dependency with parameters**:
```python
from typing import Optional

def pagination(skip: int = 0, limit: int = 10):
    return {'skip': skip, 'limit': limit}

@app.get('/items')
async def get_items(pagination: dict = Depends(pagination)):
    skip = pagination['skip']
    limit = pagination['limit']
    return get_items_from_db(skip, limit)
```

**Class-based dependencies**:
```python
class CommonQueryParams:
    def __init__(self, q: Optional[str] = None, skip: int = 0, limit: int = 10):
        self.q = q
        self.skip = skip
        self.limit = limit

@app.get('/items')
async def get_items(commons: CommonQueryParams = Depends()):
    return {
        'q': commons.q,
        'skip': commons.skip,
        'limit': commons.limit
    }
```

**Nested dependencies**:
```python
def get_token(x_token: str = Header(...)):
    if x_token != 'secret-token':
        raise HTTPException(status_code=401, detail='Invalid token')
    return x_token

def get_current_user(token: str = Depends(get_token)):
    # Decode token and get user
    user = decode_token(token)
    if not user:
        raise HTTPException(status_code=401, detail='Invalid user')
    return user

@app.get('/users/me')
async def read_users_me(current_user: User = Depends(get_current_user)):
    return current_user
```

**Global dependencies**:
```python
app = FastAPI(dependencies=[Depends(verify_token)])

# Now all routes require token verification
```

---

### Q10: How do you handle errors and exceptions in FastAPI?

**Answer**:

**HTTPException**:
```python
from fastapi import HTTPException

@app.get('/users/{user_id}')
async def get_user(user_id: int):
    user = get_user_by_id(user_id)
    if not user:
        raise HTTPException(
            status_code=404,
            detail='User not found',
            headers={'X-Error': 'User-Not-Found'}
        )
    return user
```

**Custom exception handlers**:
```python
from fastapi import Request
from fastapi.responses import JSONResponse

class UserNotFoundException(Exception):
    def __init__(self, user_id: int):
        self.user_id = user_id

@app.exception_handler(UserNotFoundException)
async def user_not_found_handler(request: Request, exc: UserNotFoundException):
    return JSONResponse(
        status_code=404,
        content={
            'error': 'User not found',
            'user_id': exc.user_id,
            'path': request.url.path
        }
    )

@app.get('/users/{user_id}')
async def get_user(user_id: int):
    user = get_user_by_id(user_id)
    if not user:
        raise UserNotFoundException(user_id)
    return user
```

**Override default exception handlers**:
```python
from fastapi.exceptions import RequestValidationError
from fastapi.responses import PlainTextResponse

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return PlainTextResponse(str(exc), status_code=400)
```

**Global exception handler**:
```python
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            'error': 'Internal server error',
            'detail': str(exc),
            'path': request.url.path
        }
    )
```

---

## Async & Performance

### Q11: Explain async/await in FastAPI

**Answer**:

Async/await enables non-blocking I/O operations, allowing FastAPI to handle thousands of concurrent requests.

**How it works**:
```python
import asyncio
import httpx

# Synchronous (blocking)
def sync_fetch():
    response = requests.get('https://api.example.com/data')
    # Thread is blocked while waiting for response
    return response.json()

# Asynchronous (non-blocking)
async def async_fetch():
    async with httpx.AsyncClient() as client:
        response = await client.get('https://api.example.com/data')
        # Event loop can handle other requests while waiting
        return response.json()
```

**Multiple concurrent requests**:
```python
@app.get('/aggregate')
async def aggregate_data():
    # These run concurrently
    async with httpx.AsyncClient() as client:
        users_task = client.get('https://api.example.com/users')
        posts_task = client.get('https://api.example.com/posts')
        comments_task = client.get('https://api.example.com/comments')
        
        # Wait for all to complete
        users, posts, comments = await asyncio.gather(
            users_task,
            posts_task,
            comments_task
        )
    
    return {
        'users': users.json(),
        'posts': posts.json(),
        'comments': comments.json()
    }
```

**Async database operations**:
```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

engine = create_async_engine('postgresql+asyncpg://user:pass@localhost/db')
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    async with async_session() as session:
        yield session

@app.get('/users/{user_id}')
async def get_user(user_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail='User not found')
    return user
```

---

### Q12: What are background tasks in FastAPI?

**Answer**:

Background tasks allow you to run operations after returning a response, without making the client wait.

**Basic usage**:
```python
from fastapi import BackgroundTasks

def send_email(email: str, message: str):
    # Simulate sending email
    time.sleep(5)
    print(f'Email sent to {email}: {message}')

@app.post('/send-notification')
async def send_notification(
    email: str,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(send_email, email, 'Welcome!')
    return {'message': 'Notification will be sent'}
```

**Multiple background tasks**:
```python
def log_activity(user_id: int, action: str):
    # Log to database
    pass

def update_analytics(user_id: int):
    # Update analytics
    pass

@app.post('/users/{user_id}/action')
async def perform_action(
    user_id: int,
    action: str,
    background_tasks: BackgroundTasks
):
    # Perform main action
    result = execute_action(user_id, action)
    
    # Add background tasks
    background_tasks.add_task(log_activity, user_id, action)
    background_tasks.add_task(update_analytics, user_id)
    
    return {'result': result}
```

**Async background tasks**:
```python
async def send_email_async(email: str, message: str):
    async with httpx.AsyncClient() as client:
        await client.post(
            'https://api.emailservice.com/send',
            json={'to': email, 'message': message}
        )

@app.post('/register')
async def register(
    email: str,
    background_tasks: BackgroundTasks
):
    # Create user
    user = create_user(email)
    
    # Send welcome email in background
    background_tasks.add_task(send_email_async, email, 'Welcome!')
    
    return {'user_id': user.id}
```

---

### Q13: How do you optimize FastAPI performance?

**Answer**:

**1. Use async for I/O operations**:
```python
# Bad: Blocking
@app.get('/data')
def get_data():
    response = requests.get('https://api.example.com/data')
    return response.json()

# Good: Non-blocking
@app.get('/data')
async def get_data():
    async with httpx.AsyncClient() as client:
        response = await client.get('https://api.example.com/data')
    return response.json()
```

**2. Use response models to optimize serialization**:
```python
from pydantic import BaseModel

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    
    class Config:
        orm_mode = True

@app.get('/users', response_model=List[UserResponse])
async def get_users():
    # Only serialize specified fields
    return get_all_users()
```

**3. Enable compression**:
```python
from fastapi.middleware.gzip import GZipMiddleware

app.add_middleware(GZipMiddleware, minimum_size=1000)
```

**4. Use ORJSONResponse for faster JSON**:
```python
from fastapi.responses import ORJSONResponse

app = FastAPI(default_response_class=ORJSONResponse)

# Or per endpoint
@app.get('/data', response_class=ORJSONResponse)
async def get_data():
    return {'large': 'data'}
```

**5. Implement caching**:
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_expensive_data(key: str):
    # Expensive operation
    return compute_result(key)

@app.get('/data/{key}')
async def get_data(key: str):
    return get_expensive_data(key)
```

**6. Use connection pooling**:
```python
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine(
    'postgresql+asyncpg://user:pass@localhost/db',
    pool_size=20,
    max_overflow=10
)
```

**7. Run with uvloop**:
```bash
pip install uvloop
uvicorn main:app --loop uvloop
```

**8. Use multiple workers**:
```bash
uvicorn main:app --workers 4
# Or with Gunicorn
gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
```

---

*Continue with remaining sections...*

## Quick Reference

### Common Patterns

**Application Structure**:
```
myapp/
├── main.py
├── models.py
├── schemas.py
├── crud.py
├── database.py
├── dependencies.py
└── routers/
    ├── users.py
    ├── items.py
    └── auth.py
```

**Router Example**:
```python
from fastapi import APIRouter

router = APIRouter(
    prefix='/users',
    tags=['users'],
    responses={404: {'description': 'Not found'}}
)

@router.get('/')
async def get_users():
    return []

@router.get('/{user_id}')
async def get_user(user_id: int):
    return {'user_id': user_id}

# In main.py
app.include_router(router)
```

---

*Content based on FastAPI 0.124.x documentation and 2025/2026 best practices*
