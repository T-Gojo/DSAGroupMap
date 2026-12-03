# Python Typing Module - Complete Guide

## 📋 Table of Contents
1. [Introduction to Type Hints](#introduction-to-type-hints)
2. [Basic Type Annotations](#basic-type-annotations)
3. [The typing Module](#the-typing-module)
4. [Advanced Type Hints](#advanced-type-hints)
5. [Type Checking Tools](#type-checking-tools)
6. [Common Interview Questions](#common-interview-questions)

---

## Introduction to Type Hints

### What are Type Hints?

Type hints (also called type annotations) are a way to explicitly declare the expected types of variables, function parameters, and return values in Python. They were introduced in Python 3.5 (PEP 484).

**Key Points**:
- Type hints are **optional** - Python doesn't enforce them at runtime
- They improve code **readability** and **maintainability**
- They enable **static type checking** with tools like mypy
- They provide better **IDE support** (autocomplete, error detection)
- They serve as **documentation** for your code

**Example**:
```python
# Without type hints
def greet(name):
    return f"Hello, {name}!"

# With type hints
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

### Why Use Type Hints?

**1. Catch Bugs Early**:
```python
def add_numbers(a: int, b: int) -> int:
    return a + b

# Type checker will catch this error
result = add_numbers("5", "10")  # Error: Expected int, got str
```

**2. Better IDE Support**:
```python
def get_user_name(user_id: int) -> str:
    # IDE knows this returns a string
    return database.get_user(user_id).name

# IDE can autocomplete string methods
name = get_user_name(123)
print(name.upper())  # IDE suggests .upper(), .lower(), etc.
```

**3. Self-Documenting Code**:
```python
# Clear what types are expected
def process_data(
    data: list[dict[str, int]],
    threshold: float = 0.5
) -> tuple[list[str], int]:
    """Process data and return results."""
    # Implementation
    pass
```

---

## Basic Type Annotations

### Built-in Types

```python
# Basic types
age: int = 25
price: float = 19.99
name: str = "John"
is_active: bool = True

# Collections
numbers: list = [1, 2, 3]
coordinates: tuple = (10, 20)
unique_ids: set = {1, 2, 3}
user_data: dict = {"name": "John", "age": 25}
```

### Function Annotations

```python
# Function with type hints
def calculate_total(price: float, quantity: int) -> float:
    """Calculate total price."""
    return price * quantity

# Function with no return value
def print_message(message: str) -> None:
    print(message)

# Function with multiple return types (use Union)
from typing import Union

def divide(a: float, b: float) -> Union[float, str]:
    if b == 0:
        return "Cannot divide by zero"
    return a / b
```

### Variable Annotations

```python
# Explicit type annotation
count: int = 0
name: str = "Alice"

# Type annotation without initial value
age: int
age = 25

# Multiple variables
x: int
y: int
z: int
x, y, z = 1, 2, 3
```

---

## The typing Module

### Overview

The `typing` module provides advanced type hints for complex data structures and patterns.

```python
from typing import (
    List, Dict, Set, Tuple,  # Generic types
    Optional, Union,          # Type combinations
    Any, Callable,            # Special types
    TypeVar, Generic          # Generic programming
)
```

### Common typing Types

#### 1. List, Dict, Set, Tuple

```python
from typing import List, Dict, Set, Tuple

# List of integers
numbers: List[int] = [1, 2, 3, 4, 5]

# Dictionary with string keys and int values
scores: Dict[str, int] = {"Alice": 95, "Bob": 87}

# Set of strings
tags: Set[str] = {"python", "coding", "tutorial"}

# Tuple with specific types
coordinates: Tuple[float, float] = (10.5, 20.3)

# Tuple with variable length (all same type)
numbers: Tuple[int, ...] = (1, 2, 3, 4, 5)
```

**Modern Python (3.9+)** - Use built-in types:
```python
# Python 3.9+ - lowercase, no import needed
numbers: list[int] = [1, 2, 3]
scores: dict[str, int] = {"Alice": 95}
tags: set[str] = {"python"}
coordinates: tuple[float, float] = (10.5, 20.3)
```

#### 2. Optional

`Optional[X]` is equivalent to `Union[X, None]` - means the value can be X or None.

```python
from typing import Optional

def find_user(user_id: int) -> Optional[str]:
    """Return username or None if not found."""
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)  # Returns str or None

# Usage
username = find_user(1)
if username is not None:
    print(f"Found: {username}")
else:
    print("User not found")

# Modern Python (3.10+)
def find_user(user_id: int) -> str | None:
    return users.get(user_id)
```

#### 3. Union

`Union` allows multiple possible types.

```python
from typing import Union

def process_id(id_value: Union[int, str]) -> str:
    """Accept int or str, return str."""
    return str(id_value)

# Usage
process_id(123)      # OK
process_id("ABC")    # OK
process_id(12.5)     # Type error

# Modern Python (3.10+) - Use | operator
def process_id(id_value: int | str) -> str:
    return str(id_value)
```

#### 4. Any

`Any` accepts any type - use sparingly as it defeats the purpose of type hints.

```python
from typing import Any

def process_data(data: Any) -> Any:
    """Accept and return any type."""
    # Can do anything with data
    return data

# Better: Be specific when possible
def process_data(data: dict[str, Any]) -> list[Any]:
    """More specific - dict with any values, returns list."""
    return list(data.values())
```

#### 5. Callable

`Callable` represents a function or callable object.

```python
from typing import Callable

# Callable[[arg_types], return_type]
def apply_operation(
    x: int,
    y: int,
    operation: Callable[[int, int], int]
) -> int:
    """Apply operation to x and y."""
    return operation(x, y)

# Usage
def add(a: int, b: int) -> int:
    return a + b

def multiply(a: int, b: int) -> int:
    return a * b

result1 = apply_operation(5, 3, add)       # 8
result2 = apply_operation(5, 3, multiply)  # 15

# Callable with no arguments
def execute_task(task: Callable[[], None]) -> None:
    """Execute a task that takes no args and returns None."""
    task()
```

#### 6. Literal

`Literal` restricts values to specific literals.

```python
from typing import Literal

def set_mode(mode: Literal["read", "write", "append"]) -> None:
    """Mode must be exactly one of these strings."""
    print(f"Mode set to: {mode}")

# Usage
set_mode("read")    # OK
set_mode("write")   # OK
set_mode("delete")  # Type error

# With multiple types
def process_flag(flag: Literal[0, 1, True, False]) -> None:
    pass
```

#### 7. TypedDict

`TypedDict` defines dictionaries with specific keys and value types.

```python
from typing import TypedDict

class User(TypedDict):
    name: str
    age: int
    email: str

# Usage
user: User = {
    "name": "Alice",
    "age": 30,
    "email": "alice@example.com"
}

# Optional keys
class UserOptional(TypedDict, total=False):
    name: str      # Required
    age: int       # Required
    phone: str     # Optional

# Accessing
def greet_user(user: User) -> str:
    return f"Hello, {user['name']}!"
```

#### 8. Generic Types

Create reusable generic types.

```python
from typing import TypeVar, Generic, List

T = TypeVar('T')  # Type variable

class Stack(Generic[T]):
    """Generic stack that works with any type."""
    
    def __init__(self) -> None:
        self.items: List[T] = []
    
    def push(self, item: T) -> None:
        self.items.append(item)
    
    def pop(self) -> T:
        return self.items.pop()
    
    def is_empty(self) -> bool:
        return len(self.items) == 0

# Usage
int_stack: Stack[int] = Stack()
int_stack.push(1)
int_stack.push(2)
print(int_stack.pop())  # 2

str_stack: Stack[str] = Stack()
str_stack.push("hello")
str_stack.push("world")
print(str_stack.pop())  # "world"
```

#### 9. Protocol

`Protocol` defines structural subtyping (duck typing with types).

```python
from typing import Protocol

class Drawable(Protocol):
    """Any class with a draw method is Drawable."""
    def draw(self) -> None:
        ...

class Circle:
    def draw(self) -> None:
        print("Drawing circle")

class Square:
    def draw(self) -> None:
        print("Drawing square")

def render(shape: Drawable) -> None:
    """Accept any object with a draw method."""
    shape.draw()

# Usage
render(Circle())  # OK
render(Square())  # OK
```

---

## Advanced Type Hints

### 1. Type Aliases

Create readable names for complex types.

```python
from typing import List, Dict, Tuple

# Type alias
UserId = int
UserName = str
UserData = Dict[str, Union[str, int]]

def get_user(user_id: UserId) -> UserData:
    return {"name": "Alice", "age": 30}

# Complex type alias
Coordinate = Tuple[float, float]
Path = List[Coordinate]

def calculate_distance(path: Path) -> float:
    # Calculate total distance
    pass
```

### 2. NewType

Create distinct types for type checking.

```python
from typing import NewType

# Create new types
UserId = NewType('UserId', int)
ProductId = NewType('ProductId', int)

def get_user(user_id: UserId) -> str:
    return f"User {user_id}"

def get_product(product_id: ProductId) -> str:
    return f"Product {product_id}"

# Usage
user_id = UserId(123)
product_id = ProductId(456)

get_user(user_id)        # OK
get_product(product_id)  # OK
get_user(product_id)     # Type error - wrong type!
```

### 3. Overload

Define multiple function signatures.

```python
from typing import overload, Union

@overload
def process(value: int) -> int:
    ...

@overload
def process(value: str) -> str:
    ...

def process(value: Union[int, str]) -> Union[int, str]:
    """Process int or str, return same type."""
    if isinstance(value, int):
        return value * 2
    else:
        return value.upper()

# Type checker knows:
result1 = process(5)      # Type: int
result2 = process("hi")   # Type: str
```

### 4. Final

Indicate that a variable or method should not be overridden.

```python
from typing import Final

# Constant
MAX_SIZE: Final = 100
MAX_SIZE = 200  # Type error

# Final method
class Base:
    def method(self) -> None:
        pass

class Derived(Base):
    def method(self) -> None:  # Type error - cannot override
        pass
```

---

## Type Checking Tools

### 1. mypy

The most popular static type checker for Python.

**Installation**:
```bash
pip install mypy
```

**Usage**:
```bash
# Check a single file
mypy script.py

# Check a directory
mypy src/

# With configuration
mypy --strict script.py
```

**Example**:
```python
# script.py
def add(a: int, b: int) -> int:
    return a + b

result = add("5", "10")  # Type error
```

```bash
$ mypy script.py
script.py:4: error: Argument 1 to "add" has incompatible type "str"; expected "int"
script.py:4: error: Argument 2 to "add" has incompatible type "str"; expected "int"
```

### 2. Pyright

Fast type checker from Microsoft, used in VS Code.

**Installation**:
```bash
pip install pyright
```

**Usage**:
```bash
pyright script.py
```

### 3. Pyre

Type checker from Facebook.

**Installation**:
```bash
pip install pyre-check
```

---

## Common Interview Questions

### Q1: What's the difference between List and list?

**Answer**:

```python
from typing import List

# Old way (Python 3.5-3.8)
numbers: List[int] = [1, 2, 3]

# New way (Python 3.9+)
numbers: list[int] = [1, 2, 3]
```

**Explanation**:
- `List` (capital L) is from the `typing` module - used in Python 3.5-3.8
- `list` (lowercase) is the built-in type - can be used for type hints in Python 3.9+
- They're functionally equivalent in modern Python
- Use lowercase `list` in Python 3.9+ (no import needed)

### Q2: What's the difference between Optional[str] and str | None?

**Answer**:

```python
from typing import Optional

# Old way
def find_user(id: int) -> Optional[str]:
    pass

# New way (Python 3.10+)
def find_user(id: int) -> str | None:
    pass
```

**Explanation**:
- `Optional[str]` is equivalent to `Union[str, None]`
- `str | None` is the modern syntax (Python 3.10+)
- Both mean "can be str or None"
- Use `|` operator in Python 3.10+ (cleaner syntax)

### Q3: When should I use Any vs object?

**Answer**:

```python
from typing import Any

# Any - disables type checking
def process_any(value: Any) -> Any:
    value.anything()  # No type error
    return value + 1  # No type error

# object - most general type, but still type-checked
def process_object(value: object) -> object:
    value.anything()  # Type error - object has no method 'anything'
    return value + 1  # Type error - cannot add object and int
```

**When to use**:
- `Any`: When you truly don't know the type (e.g., JSON data)
- `object`: When you want to accept any type but still have type safety

### Q4: How do you type a function that accepts variable arguments?

**Answer**:

```python
from typing import Any

# *args
def sum_numbers(*args: int) -> int:
    return sum(args)

# **kwargs
def print_info(**kwargs: str) -> None:
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Mixed
def process(
    required: str,
    *args: int,
    **kwargs: Any
) -> None:
    pass

# Usage
sum_numbers(1, 2, 3, 4)
print_info(name="Alice", city="NYC")
```

### Q5: How do you type a decorator?

**Answer**:

```python
from typing import Callable, TypeVar, Any
from functools import wraps

F = TypeVar('F', bound=Callable[..., Any])

def my_decorator(func: F) -> F:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper  # type: ignore

# Usage
@my_decorator
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

---

## Best Practices

### 1. Start Gradually

```python
# Don't do this all at once
def process_data(data, config, options):
    pass

# Add types gradually
def process_data(
    data: list[dict[str, Any]],
    config: dict[str, str],
    options: dict[str, bool]
) -> list[str]:
    pass
```

### 2. Use Type Aliases for Complex Types

```python
# Bad - hard to read
def process(data: Dict[str, List[Tuple[int, str, float]]]) -> List[Dict[str, Any]]:
    pass

# Good - use type alias
DataRecord = Tuple[int, str, float]
DataDict = Dict[str, List[DataRecord]]
Result = List[Dict[str, Any]]

def process(data: DataDict) -> Result:
    pass
```

### 3. Be Specific When Possible

```python
# Too general
def get_config() -> dict:
    pass

# Better - specific types
def get_config() -> dict[str, str | int]:
    pass

# Best - use TypedDict
from typing import TypedDict

class Config(TypedDict):
    host: str
    port: int
    debug: bool

def get_config() -> Config:
    pass
```

### 4. Use Protocol for Duck Typing

```python
from typing import Protocol

# Instead of abstract base class
class Drawable(Protocol):
    def draw(self) -> None:
        ...

# Any class with draw() method works
def render(shape: Drawable) -> None:
    shape.draw()
```

---

## Quick Reference

### Common Type Hints

```python
# Basic types
x: int = 5
y: float = 3.14
s: str = "hello"
b: bool = True

# Collections (Python 3.9+)
numbers: list[int] = [1, 2, 3]
mapping: dict[str, int] = {"a": 1}
unique: set[str] = {"a", "b"}
pair: tuple[int, str] = (1, "a")

# Optional
name: str | None = None

# Union
value: int | str = 5

# Callable
func: Callable[[int, int], int]

# Any
data: Any = anything
```

---

*Content based on Python 3.9+ and typing module best practices (2025/2026)*
