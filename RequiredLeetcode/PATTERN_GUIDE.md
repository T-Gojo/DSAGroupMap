# 🧩 LeetCode Pattern Recognition Guide

> Master these patterns to solve 80% of interview problems

---

## 📚 Table of Contents
1. [Arrays](#arrays-patterns)
2. [Strings](#strings-patterns)
3. [Linked Lists](#linked-list-patterns)
4. [Binary Search](#binary-search-patterns)
5. [Trees](#tree-patterns)
6. [Stack/Queue](#stackqueue-patterns)
7. [Recursion](#recursion-patterns)

---

## Arrays Patterns

### 1. Two Pointers
**When to use:** Array is sorted, need to find pairs/triplets, or work from both ends

**Key indicators:**
- "Find two numbers that..."
- "Remove duplicates"
- "Reverse array"
- Sorted array problems

**Template:**
```python
left, right = 0, len(arr) - 1
while left < right:
    if condition:
        # Process
        left += 1
        right -= 1
    elif some_case:
        left += 1
    else:
        right -= 1
```

**Problems in your plan:**
- Two Sum (with sorting)
- 3Sum
- 4Sum
- Valid Palindrome
- Sort Colors

---

### 2. Sliding Window
**When to use:** Contiguous subarray/substring problems

**Key indicators:**
- "Maximum/minimum subarray"
- "Longest/shortest substring with..."
- "Contiguous elements"

**Template:**
```python
left = 0
for right in range(len(arr)):
    # Add arr[right] to window
    
    while window_invalid:
        # Remove arr[left] from window
        left += 1
    
    # Update result
```

**Problems in your plan:**
- Maximum Subarray (Kadane's variant)

---

### 3. Prefix Sum
**When to use:** Need sum of ranges quickly

**Key indicators:**
- "Sum of subarray"
- "Range sum queries"

**Template:**
```python
prefix = [0]
for num in arr:
    prefix.append(prefix[-1] + num)

# Sum from i to j: prefix[j+1] - prefix[i]
```

**Problems in your plan:**
- Running Sum of 1d Array
- Product of Array Except Self (variant)

---

### 4. In-place Modification
**When to use:** Space constraint O(1), need to modify array

**Key indicators:**
- "Without extra space"
- "In-place"
- "Constant space"

**Problems in your plan:**
- Rotate Array
- Set Matrix Zeroes

---

## Strings Patterns

### 1. Character Frequency (HashMap)
**When to use:** Counting characters, anagrams, pattern matching

**Key indicators:**
- "Anagram"
- "Character count"
- "Substring with..."

**Template:**
```python
from collections import Counter
freq = Counter(string)
# or
freq = {}
for char in string:
    freq[char] = freq.get(char, 0) + 1
```

**Problems in your plan:**
- Valid Palindrome
- Group Anagrams

---

### 2. String Manipulation
**When to use:** Building, reversing, transforming strings

**Template:**
```python
# Build string efficiently
result = []
for char in string:
    result.append(process(char))
return ''.join(result)
```

**Problems in your plan:**
- Longest Common Prefix
- Reverse Prefix of Word
- Merge Strings Alternately

---

### 3. Stack-based String Processing
**When to use:** Matching brackets, nested structures

**Key indicators:**
- "Valid parentheses"
- "Nested"
- "Matching"

**Problems in your plan:**
- Valid Parentheses
- Decode String

---

## Linked List Patterns

### 1. Fast & Slow Pointers (Floyd's Cycle)
**When to use:** Cycle detection, finding middle, kth from end

**Key indicators:**
- "Cycle"
- "Middle of linked list"
- "Kth node from end"

**Template:**
```python
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    
    if slow == fast:  # Cycle detected
        break
```

**Problems in your plan:**
- Linked List Cycle
- Linked List Cycle II
- Middle of the Linked List
- Palindrome Linked List

---

### 2. Dummy Node
**When to use:** Simplify head manipulation

**Template:**
```python
dummy = ListNode(0)
dummy.next = head
current = dummy

# Process list

return dummy.next
```

**Problems in your plan:**
- Merge Two Sorted Lists
- Add Two Numbers
- Remove Nth Node From End

---

### 3. Reverse LinkedList
**When to use:** Reversing nodes or sections

**Template:**
```python
prev = None
current = head
while current:
    next_node = current.next
    current.next = prev
    prev = current
    current = next_node
return prev
```

**Problems in your plan:**
- Reverse Linked List
- Reorder List
- Swap Nodes in Pairs

---

## Binary Search Patterns

### 1. Classic Binary Search
**When to use:** Find target in sorted array

**Template:**
```python
left, right = 0, len(arr) - 1
while left <= right:
    mid = left + (right - left) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
return -1
```

**Problems in your plan:**
- Binary Search
- Search Insert Position
- First Bad Version

---

### 2. Find Boundary
**When to use:** Find first/last occurrence, boundaries

**Template:**
```python
# Find leftmost/rightmost position
left, right = 0, len(arr)
while left < right:
    mid = left + (right - left) // 2
    if condition:
        right = mid
    else:
        left = mid + 1
return left
```

**Problems in your plan:**
- Find First and Last Position
- Search in Rotated Sorted Array

---

### 3. Binary Search on Answer
**When to use:** Minimize/maximize something with condition check

**Key indicators:**
- "Minimum capacity"
- "Maximum minimum"
- "Can we do X?"

**Template:**
```python
def is_valid(mid):
    # Check if 'mid' is a valid answer
    pass

left, right = min_value, max_value
while left < right:
    mid = left + (right - left) // 2
    if is_valid(mid):
        right = mid
    else:
        left = mid + 1
return left
```

**Problems in your plan:**
- Koko Eating Bananas
- Capacity To Ship Packages

---

## Tree Patterns

### 1. DFS - Recursive
**When to use:** Most tree problems, path finding

**Template:**
```python
def dfs(node):
    if not node:
        return base_case
    
    left = dfs(node.left)
    right = dfs(node.right)
    
    return combine(node.val, left, right)
```

**Problems in your plan:**
- Maximum Depth of Binary Tree
- Symmetric Tree
- Diameter of Binary Tree
- Path Sum III

---

### 2. BFS - Level Order
**When to use:** Level-wise processing, shortest path

**Template:**
```python
from collections import deque

queue = deque([root])
while queue:
    level_size = len(queue)
    for _ in range(level_size):
        node = queue.popleft()
        # Process node
        
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
```

**Problems in your plan:**
- Binary Tree Right Side View
- Maximum Width of Binary Tree

---

### 3. BST Properties
**When to use:** Binary Search Tree specific problems

**Key properties:**
- Left subtree < node < Right subtree
- Inorder traversal gives sorted order

**Problems in your plan:**
- Validate Binary Search Tree

---

## Stack/Queue Patterns

### 1. Monotonic Stack
**When to use:** Next greater/smaller element

**Template:**
```python
stack = []
result = []

for i, num in enumerate(arr):
    while stack and arr[stack[-1]] < num:
        idx = stack.pop()
        result[idx] = num
    stack.append(i)
```

**Problems in your plan:**
- Next Greater Element I

---

### 2. Stack for Matching
**When to use:** Balanced parentheses, valid expressions

**Template:**
```python
stack = []
for char in string:
    if is_opening(char):
        stack.append(char)
    else:
        if not stack or not matches(stack[-1], char):
            return False
        stack.pop()
return len(stack) == 0
```

**Problems in your plan:**
- Valid Parentheses
- Minimum Add to Make Parentheses Valid

---

### 3. Queue for Simulation
**When to use:** Process in order, scheduling

**Template:**
```python
from collections import deque
queue = deque()

while queue:
    current = queue.popleft()
    # Process
    # Add new items to queue
```

**Problems in your plan:**
- Implement Queue using Stacks
- Design Circular Queue

---

## Recursion Patterns

### 1. Backtracking
**When to use:** Find all solutions, combinations, permutations

**Template:**
```python
def backtrack(path, choices):
    if is_solution(path):
        result.append(path[:])
        return
    
    for choice in choices:
        # Make choice
        path.append(choice)
        
        # Explore
        backtrack(path, new_choices)
        
        # Undo choice
        path.pop()
```

**Problems in your plan:**
- Combination Sum
- Letter Combinations of a Phone Number
- Word Search
- Sudoku Solver
- N Queens

---

### 2. Divide & Conquer
**When to use:** Problem can be split into smaller subproblems

**Template:**
```python
def divide_conquer(problem):
    if is_base_case(problem):
        return solution
    
    left_result = divide_conquer(left_half)
    right_result = divide_conquer(right_half)
    
    return combine(left_result, right_result)
```

**Problems in your plan:**
- Merge k Sorted Lists
- Pow(x, n)

---

### 3. Memoization (Top-Down DP)
**When to use:** Overlapping subproblems

**Template:**
```python
memo = {}

def helper(state):
    if state in memo:
        return memo[state]
    
    if base_case:
        return base_value
    
    result = compute(helper(new_state))
    memo[state] = result
    return result
```

**Problems in your plan:**
- Fibonacci Number
- Target Sum

---

## 🎯 How to Identify Patterns Quickly

### Step-by-Step Pattern Recognition

1. **Read the problem carefully**
   - Identify input type (array, string, tree, etc.)
   - Note constraints (sorted? unique? size limits?)
   
2. **Look for keywords**
   - "Sorted array" → Binary Search
   - "Parentheses/brackets" → Stack
   - "All combinations" → Backtracking
   - "Cycle" → Floyd's algorithm
   - "Two numbers that sum" → Two pointers
   - "Contiguous subarray" → Sliding window
   - "Tree path" → DFS

3. **Check the examples**
   - Do they show a pattern?
   - What's the relationship between input and output?

4. **Consider time/space constraints**
   - O(n log n) → Sorting or Binary Search
   - O(n) → Single pass, HashMap, Two pointers
   - O(1) space → In-place modification, Two pointers

---

## 📝 Quick Pattern Cheatsheet

| Problem Type | Likely Pattern |
|-------------|----------------|
| Sorted array search | Binary Search |
| Find pairs/triplets | Two Pointers |
| Subarray sum/length | Sliding Window / Prefix Sum |
| Character count | HashMap |
| Valid parentheses | Stack |
| Linked list cycle | Fast & Slow Pointers |
| Tree paths | DFS Recursion |
| Level-wise tree | BFS Queue |
| All combinations | Backtracking |
| Overlapping subproblems | Dynamic Programming |
| Next greater element | Monotonic Stack |
| Range queries | Prefix Sum / Segment Tree |

---

## 💡 Practice Tips

1. **After solving a problem:**
   - Identify which pattern(s) it used
   - Write down the pattern name in your notes
   - Think of similar problems

2. **Before solving a problem:**
   - Spend 5 minutes identifying potential patterns
   - Don't code immediately - plan first

3. **Review weekly:**
   - Group problems by pattern
   - Notice which patterns appear most frequently
   - Strengthen weak patterns

---

**Remember: Pattern recognition is a skill that improves with practice!** 🚀

By the end of 30 days, you'll automatically recognize these patterns in new problems.
