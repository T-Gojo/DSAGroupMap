# Python Coding Interview Preparation

## 📚 Overview

This folder contains comprehensive Python coding interview preparation materials, focusing on practical coding problems, the typing module, and Python-specific concepts that frequently appear in technical interviews.

---

## 📖 Contents

### 1. **Python_Typing_Module_Complete_Guide.md**
Complete guide to Python's typing system:
- **Introduction to Type Hints**: What they are and why use them
- **Basic Type Annotations**: Built-in types, functions, variables
- **The typing Module**: List, Dict, Optional, Union, Callable, etc.
- **Advanced Type Hints**: Type aliases, NewType, Overload, Protocol
- **Type Checking Tools**: mypy, Pyright, Pyre
- **Common Interview Questions**: Differences, best practices

**Key Topics**:
- `List` vs `list` (typing vs built-in)
- `Optional[str]` vs `str | None`
- `Any` vs `object`
- Generic types with `TypeVar`
- `Protocol` for duck typing
- `TypedDict` for structured dictionaries

### 2. **Python_Coding_Interview_Questions.md**
90+ coding problems with detailed solutions:
- **String Manipulation** (Q1-Q15): Reverse, palindrome, anagrams, compression
- **Lists & Arrays** (Q16-Q30): Max/min, duplicates, rotation, two sum
- **Dictionaries & Sets** (Q31-Q45): Frequency counting, grouping, intersections
- **Algorithms** (Q46-Q60): Sorting, searching, recursion, dynamic programming
- **Object-Oriented Programming** (Q61-Q75): Classes, inheritance, decorators
- **Advanced Topics** (Q76-Q90): Generators, context managers, metaclasses

**Each Problem Includes**:
- Clear problem statement
- Multiple solution approaches
- Time and space complexity analysis
- Detailed explanations
- Test cases
- Common pitfalls

---

## 🎯 Quick Start Guide

### For Beginners (0-1 year Python experience)

**Week 1: Python Basics & Typing**
- Day 1-2: Review Python basics (data types, control flow)
- Day 3-4: Study typing module basics (List, Dict, Optional)
- Day 5-7: Practice string manipulation problems (Q1-Q10)

**Week 2: Data Structures**
- Day 1-3: Lists and arrays problems (Q11-Q20)
- Day 4-5: Dictionaries and sets problems (Q21-Q30)
- Day 6-7: Review and practice

**Week 3: Algorithms**
- Day 1-3: Sorting and searching algorithms
- Day 4-5: Recursion and dynamic programming basics
- Day 6-7: Practice mixed problems

**Week 4: Interview Prep**
- Day 1-3: Object-oriented programming concepts
- Day 4-5: Mock coding interviews
- Day 6-7: Review weak areas

### For Intermediate (1-3 years Python experience)

**Week 1: Advanced Typing & Patterns**
- Day 1-2: Advanced typing (Generic, Protocol, TypedDict)
- Day 3-4: Design patterns in Python
- Day 5-7: Practice medium-difficulty problems

**Week 2: Algorithm Mastery**
- Day 1-3: Advanced algorithms (DP, graphs, trees)
- Day 4-5: Optimize solutions for time/space
- Day 6-7: Practice hard problems

**Week 3: Python-Specific Features**
- Day 1-2: Generators, iterators, decorators
- Day 3-4: Context managers, metaclasses
- Day 5-7: Practice advanced problems

**Week 4: Interview Simulation**
- Day 1-3: Timed coding challenges
- Day 4-5: System design with Python
- Day 6-7: Final review

### For Advanced (3+ years Python experience)

**Week 1-2: Deep Dive**
- Review advanced typing concepts
- Practice hard algorithmic problems
- Focus on optimization techniques
- Study Python internals

**Week 3-4: Interview Ready**
- Mock interviews daily
- Review company-specific patterns
- Practice explaining solutions
- Prepare behavioral stories

---

## 🔑 Key Concepts to Master

### Python Typing (Must Know)

**Basics**:
1. ✅ Type hints syntax (`name: str`, `-> int`)
2. ✅ Built-in types vs typing module (`list` vs `List`)
3. ✅ Optional and Union types
4. ✅ Function annotations
5. ✅ Type aliases

**Intermediate**:
6. ✅ Generic types (`List[int]`, `Dict[str, Any]`)
7. ✅ Callable types
8. ✅ TypedDict for structured data
9. ✅ Literal types
10. ✅ Type checking with mypy

**Advanced**:
11. ✅ Protocol for structural subtyping
12. ✅ Generic classes with TypeVar
13. ✅ Overload for multiple signatures
14. ✅ NewType for distinct types
15. ✅ Final and ClassVar

### Coding Problems (Must Know)

**String Manipulation**:
1. ✅ Reverse string (slicing, two pointers)
2. ✅ Palindrome check
3. ✅ Anagram detection
4. ✅ String compression
5. ✅ Valid parentheses

**Lists & Arrays**:
6. ✅ Two sum problem
7. ✅ Remove duplicates
8. ✅ Rotate array
9. ✅ Find missing number
10. ✅ Merge sorted arrays

**Dictionaries & Sets**:
11. ✅ Frequency counting
12. ✅ Group anagrams
13. ✅ First non-repeating character
14. ✅ Intersection of arrays
15. ✅ Subarray sum equals k

**Algorithms**:
16. ✅ Binary search
17. ✅ Quick sort / Merge sort
18. ✅ BFS / DFS
19. ✅ Dynamic programming basics
20. ✅ Sliding window technique

---

## 💡 Study Tips

### Understanding Type Hints

**1. Start Simple**:
```python
# Begin with basic types
def greet(name: str) -> str:
    return f"Hello, {name}!"

# Gradually add complexity
def process_data(
    data: list[dict[str, int]],
    threshold: float = 0.5
) -> tuple[list[str], int]:
    pass
```

**2. Use Type Checkers**:
```bash
# Install mypy
pip install mypy

# Check your code
mypy script.py

# See errors and fix them
```

**3. Read Error Messages**:
```python
def add(a: int, b: int) -> int:
    return a + b

result = add("5", "10")  # Type error

# mypy will show:
# error: Argument 1 to "add" has incompatible type "str"; expected "int"
```

### Solving Coding Problems

**1. Understand the Problem**:
- Read carefully
- Identify inputs and outputs
- Consider edge cases
- Ask clarifying questions

**2. Plan Your Approach**:
- Think of brute force solution first
- Consider time/space complexity
- Think of optimizations
- Choose appropriate data structures

**3. Write Clean Code**:
```python
def two_sum(nums: list[int], target: int) -> list[int] | None:
    """
    Find two numbers that add up to target.
    
    Args:
        nums: List of integers
        target: Target sum
    
    Returns:
        Indices of two numbers, or None if not found
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    seen = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    
    return None
```

**4. Test Your Solution**:
```python
# Test cases
assert two_sum([2, 7, 11, 15], 9) == [0, 1]
assert two_sum([3, 2, 4], 6) == [1, 2]
assert two_sum([3, 3], 6) == [0, 1]
assert two_sum([1, 2, 3], 10) is None
```

**5. Analyze Complexity**:
- Time complexity: How does runtime scale with input size?
- Space complexity: How much extra memory is used?
- Can you optimize further?

---

## 📊 Common Interview Patterns

### 1. Two Pointers

```python
def is_palindrome(s: str) -> bool:
    """Check palindrome using two pointers."""
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    
    return True
```

**When to use**: Arrays, strings, linked lists

### 2. Sliding Window

```python
def max_sum_subarray(nums: list[int], k: int) -> int:
    """Find maximum sum of subarray of size k."""
    window_sum = sum(nums[:k])
    max_sum = window_sum
    
    for i in range(k, len(nums)):
        window_sum = window_sum - nums[i-k] + nums[i]
        max_sum = max(max_sum, window_sum)
    
    return max_sum
```

**When to use**: Subarray/substring problems

### 3. Hash Map

```python
def two_sum(nums: list[int], target: int) -> list[int]:
    """Find two numbers that sum to target."""
    seen = {}
    
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
```

**When to use**: Fast lookups, counting, grouping

### 4. Stack

```python
def is_valid_parentheses(s: str) -> bool:
    """Check if parentheses are balanced."""
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:
            stack.append(char)
    
    return len(stack) == 0
```

**When to use**: Matching, parsing, backtracking

### 5. Recursion

```python
def fibonacci(n: int) -> int:
    """Calculate nth Fibonacci number."""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# With memoization
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_memo(n: int) -> int:
    if n <= 1:
        return n
    return fibonacci_memo(n-1) + fibonacci_memo(n-2)
```

**When to use**: Tree/graph traversal, divide and conquer

---

## 🎓 Learning Resources

### Official Documentation
- [Python Typing Documentation](https://docs.python.org/3/library/typing.html)
- [PEP 484 - Type Hints](https://peps.python.org/pep-0484/)
- [mypy Documentation](https://mypy.readthedocs.io/)

### Practice Platforms
- [LeetCode](https://leetcode.com/) - 2000+ problems
- [HackerRank](https://www.hackerrank.com/) - Python track
- [CodeWars](https://www.codewars.com/) - Python katas
- [Project Euler](https://projecteuler.net/) - Math problems

### Books
- "Python Cookbook" by David Beazley
- "Fluent Python" by Luciano Ramalho
- "Cracking the Coding Interview" (Python solutions)

### Video Tutorials
- Real Python tutorials
- Corey Schafer's Python series
- Tech With Tim coding interviews

---

## 📝 Interview Day Checklist

### Day Before
- [ ] Review typing module basics
- [ ] Practice 3-5 medium problems
- [ ] Review common patterns (two pointers, sliding window, etc.)
- [ ] Prepare questions for interviewer
- [ ] Get good sleep

### Morning Of
- [ ] Review quick reference sections
- [ ] Do 1-2 warm-up problems
- [ ] Review time/space complexity notation
- [ ] Test your coding environment

### During Interview
- [ ] Listen carefully to problem
- [ ] Ask clarifying questions
- [ ] Explain your approach before coding
- [ ] Write clean, readable code
- [ ] Test with examples
- [ ] Discuss time/space complexity
- [ ] Mention optimizations

---

## 🚀 Common Interview Questions

### About Typing

**Q: "What's the difference between List and list?"**
- `List` from typing module (Python 3.5-3.8)
- `list` built-in type (Python 3.9+)
- Use lowercase in modern Python

**Q: "When should you use type hints?"**
- Large codebases
- Team collaboration
- Public APIs/libraries
- When you want better IDE support
- When you want to catch bugs early

**Q: "Do type hints affect performance?"**
- No, they're ignored at runtime
- Only used by static type checkers
- No performance overhead

### About Coding

**Q: "What's your approach to solving coding problems?"**
1. Understand the problem
2. Think of brute force solution
3. Optimize if needed
4. Write clean code
5. Test thoroughly
6. Analyze complexity

**Q: "How do you handle edge cases?"**
- Empty inputs
- Single element
- Duplicates
- Negative numbers
- Very large inputs
- Invalid inputs

**Q: "What's the difference between O(n) and O(n²)?"**
- O(n): Linear time - scales proportionally
- O(n²): Quadratic time - nested loops
- Always aim for better complexity

---

## 📈 Success Metrics

### After Week 1
- [ ] Understand basic type hints
- [ ] Can solve 10+ string problems
- [ ] Know common list operations
- [ ] Comfortable with basic patterns

### After Week 2
- [ ] Understand advanced typing
- [ ] Can solve 20+ problems
- [ ] Know all common patterns
- [ ] Can analyze complexity

### After Week 3
- [ ] Can solve medium problems in 20-30 minutes
- [ ] Write clean, typed code
- [ ] Explain solutions clearly
- [ ] Optimize for time/space

### After Week 4
- [ ] Ready for technical interviews
- [ ] Confident in Python knowledge
- [ ] Can handle hard problems
- [ ] Ace the interview!

---

## 🌟 Final Tips

### For Typing Module
- Start with basic types, add complexity gradually
- Use type checkers (mypy) to catch errors
- Read error messages carefully
- Don't overuse `Any` - be specific when possible
- Use modern syntax (Python 3.9+) when available

### For Coding Problems
- Practice regularly (1-2 problems daily)
- Focus on understanding, not memorization
- Learn common patterns
- Write clean, readable code
- Always test your solutions
- Explain your thought process

### For Interviews
- Stay calm and think out loud
- Ask clarifying questions
- Start with brute force, then optimize
- Write clean code with good variable names
- Test with examples
- Discuss trade-offs
- Be honest about what you don't know

---

## 📞 Quick Links

### Within This Folder
- [Python Typing Module Guide](Python_Typing_Module_Complete_Guide.md)
- [Python Coding Questions](Python_Coding_Interview_Questions.md)

### Related Materials
- [AI Developer Role](../05_AI_Developer_Role/) - ML with Python
- [FastAPI & Flask](../08_FastAPI_Flask/) - Web frameworks
- [Main README](../README.md) - All materials

---

**Good luck with your Python coding interviews! 🐍🚀**

---

*Content based on Python 3.9+ and 2025/2026 interview trends*
