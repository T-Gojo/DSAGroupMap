# Python Coding Interview Questions - Complete Guide

## 📋 Table of Contents
1. [String Manipulation (Q1-Q15)](#string-manipulation)
2. [Lists & Arrays (Q16-Q30)](#lists--arrays)
3. [Dictionaries & Sets (Q31-Q45)](#dictionaries--sets)
4. [Algorithms (Q46-Q60)](#algorithms)
5. [Object-Oriented Programming (Q61-Q75)](#object-oriented-programming)
6. [Advanced Topics (Q76-Q90)](#advanced-topics)

---

## String Manipulation

### Q1: Reverse a String

**Problem**: Write a function to reverse a string.

**Solution 1: Using Slicing** (Most Pythonic)
```python
def reverse_string(s: str) -> str:
    """
    Reverse a string using slicing.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    return s[::-1]

# Test
print(reverse_string("hello"))  # "olleh"
print(reverse_string("Python")) # "nohtyP"
```

**Explanation**:
- `s[::-1]` means: start at the end, go to the beginning, step by -1
- `[start:stop:step]` - when step is negative, it reverses
- This creates a new string (strings are immutable in Python)

**Solution 2: Using reversed()**
```python
def reverse_string(s: str) -> str:
    """Using reversed() function."""
    return ''.join(reversed(s))

# Test
print(reverse_string("hello"))  # "olleh"
```

**Solution 3: Manual Reversal**
```python
def reverse_string(s: str) -> str:
    """Manual reversal using loop."""
    result = ""
    for char in s:
        result = char + result  # Prepend each character
    return result

# Or using list
def reverse_string_list(s: str) -> str:
    chars = list(s)
    left, right = 0, len(chars) - 1
    
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    
    return ''.join(chars)
```

---

### Q2: Check if String is Palindrome

**Problem**: Check if a string reads the same forwards and backwards.

**Solution**:
```python
def is_palindrome(s: str) -> bool:
    """
    Check if string is palindrome.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    # Method 1: Using slicing
    return s == s[::-1]

# Method 2: Two pointers
def is_palindrome_two_pointers(s: str) -> bool:
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    
    return True

# Test
print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False
print(is_palindrome("A man a plan a canal Panama"))  # False (case-sensitive)
```

**Case-Insensitive Palindrome**:
```python
def is_palindrome_ignore_case(s: str) -> bool:
    """Check palindrome ignoring case and spaces."""
    # Remove spaces and convert to lowercase
    s = s.replace(" ", "").lower()
    return s == s[::-1]

# Test
print(is_palindrome_ignore_case("A man a plan a canal Panama"))  # True
print(is_palindrome_ignore_case("race a car"))  # False
```

**Alphanumeric Only**:
```python
def is_palindrome_alphanumeric(s: str) -> bool:
    """Check palindrome with only alphanumeric characters."""
    # Keep only alphanumeric, convert to lowercase
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]

# Test
print(is_palindrome_alphanumeric("A man, a plan, a canal: Panama"))  # True
```

---

### Q3: Count Vowels and Consonants

**Problem**: Count the number of vowels and consonants in a string.

**Solution**:
```python
def count_vowels_consonants(s: str) -> tuple[int, int]:
    """
    Count vowels and consonants.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0
    
    for char in s:
        if char.isalpha():  # Only count letters
            if char in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
    
    return vowel_count, consonant_count

# Test
v, c = count_vowels_consonants("Hello World")
print(f"Vowels: {v}, Consonants: {c}")  # Vowels: 3, Consonants: 7
```

**Using Counter**:
```python
from collections import Counter

def count_vowels_consonants_counter(s: str) -> tuple[int, int]:
    """Using Counter for efficiency."""
    vowels = set("aeiouAEIOU")
    letters = [c for c in s if c.isalpha()]
    
    vowel_count = sum(1 for c in letters if c in vowels)
    consonant_count = len(letters) - vowel_count
    
    return vowel_count, consonant_count
```

---

### Q4: Find First Non-Repeating Character

**Problem**: Find the first character that appears only once in a string.

**Solution**:
```python
from collections import Counter

def first_non_repeating(s: str) -> str | None:
    """
    Find first non-repeating character.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    # Count frequency of each character
    char_count = Counter(s)
    
    # Find first character with count 1
    for char in s:
        if char_count[char] == 1:
            return char
    
    return None

# Test
print(first_non_repeating("leetcode"))    # "l"
print(first_non_repeating("loveleetcode")) # "v"
print(first_non_repeating("aabb"))        # None
```

**Explanation**:
1. `Counter(s)` creates a dictionary with character frequencies
2. Iterate through original string (preserves order)
3. Return first character with count == 1
4. Return None if all characters repeat

**Without Counter**:
```python
def first_non_repeating_manual(s: str) -> str | None:
    """Without using Counter."""
    char_count = {}
    
    # Count frequencies
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Find first non-repeating
    for char in s:
        if char_count[char] == 1:
            return char
    
    return None
```

---

### Q5: Check if Two Strings are Anagrams

**Problem**: Check if two strings are anagrams (contain same characters in different order).

**Solution 1: Using Sorting**
```python
def are_anagrams(s1: str, s2: str) -> bool:
    """
    Check if strings are anagrams using sorting.
    
    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    # Remove spaces and convert to lowercase
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()
    
    # Sort and compare
    return sorted(s1) == sorted(s2)

# Test
print(are_anagrams("listen", "silent"))  # True
print(are_anagrams("hello", "world"))    # False
```

**Solution 2: Using Counter**
```python
from collections import Counter

def are_anagrams_counter(s1: str, s2: str) -> bool:
    """
    Using Counter - more efficient.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()
    
    return Counter(s1) == Counter(s2)

# Test
print(are_anagrams_counter("anagram", "nagaram"))  # True
```

**Solution 3: Manual Character Count**
```python
def are_anagrams_manual(s1: str, s2: str) -> bool:
    """Manual character counting."""
    s1 = s1.replace(" ", "").lower()
    s2 = s2.replace(" ", "").lower()
    
    if len(s1) != len(s2):
        return False
    
    char_count = {}
    
    # Count characters in s1
    for char in s1:
        char_count[char] = char_count.get(char, 0) + 1
    
    # Subtract characters in s2
    for char in s2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] < 0:
            return False
    
    return all(count == 0 for count in char_count.values())
```

---

### Q6: Remove Duplicates from String

**Problem**: Remove duplicate characters from a string, keeping first occurrence.

**Solution 1: Using Set (Order Not Preserved)**
```python
def remove_duplicates_unordered(s: str) -> str:
    """
    Remove duplicates (order not preserved).
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    return ''.join(set(s))

# Test
print(remove_duplicates_unordered("hello"))  # "helo" or "leho" (random order)
```

**Solution 2: Preserving Order**
```python
def remove_duplicates(s: str) -> str:
    """
    Remove duplicates preserving order.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    seen = set()
    result = []
    
    for char in s:
        if char not in seen:
            seen.add(char)
            result.append(char)
    
    return ''.join(result)

# Test
print(remove_duplicates("hello"))      # "helo"
print(remove_duplicates("programming")) # "progamin"
```

**Solution 3: Using dict.fromkeys() (Python 3.7+)**
```python
def remove_duplicates_dict(s: str) -> str:
    """Using dict to preserve order."""
    return ''.join(dict.fromkeys(s))

# Test
print(remove_duplicates_dict("hello"))  # "helo"
```

**Explanation**:
- `dict.fromkeys(s)` creates a dictionary with characters as keys
- Dictionaries maintain insertion order (Python 3.7+)
- Duplicate keys are automatically removed
- `''.join()` converts back to string

---

### Q7: Find All Substrings

**Problem**: Generate all possible substrings of a string.

**Solution**:
```python
def all_substrings(s: str) -> list[str]:
    """
    Generate all substrings.
    
    Time Complexity: O(n³) - n² substrings, each takes O(n) to create
    Space Complexity: O(n³)
    """
    substrings = []
    n = len(s)
    
    for i in range(n):
        for j in range(i + 1, n + 1):
            substrings.append(s[i:j])
    
    return substrings

# Test
print(all_substrings("abc"))
# ['a', 'ab', 'abc', 'b', 'bc', 'c']
```

**Explanation**:
- Outer loop: starting position (i)
- Inner loop: ending position (j)
- `s[i:j]` extracts substring from i to j-1
- For string of length n, there are n*(n+1)/2 substrings

**With Length Limit**:
```python
def substrings_of_length(s: str, length: int) -> list[str]:
    """Get all substrings of specific length."""
    return [s[i:i+length] for i in range(len(s) - length + 1)]

# Test
print(substrings_of_length("hello", 3))  # ['hel', 'ell', 'llo']
```

---

### Q8: Longest Common Prefix

**Problem**: Find the longest common prefix among an array of strings.

**Solution**:
```python
def longest_common_prefix(strs: list[str]) -> str:
    """
    Find longest common prefix.
    
    Time Complexity: O(n * m) where n = number of strings, m = length of shortest string
    Space Complexity: O(1)
    """
    if not strs:
        return ""
    
    # Start with first string as prefix
    prefix = strs[0]
    
    for string in strs[1:]:
        # Reduce prefix until it matches
        while not string.startswith(prefix):
            prefix = prefix[:-1]  # Remove last character
            if not prefix:
                return ""
    
    return prefix

# Test
print(longest_common_prefix(["flower", "flow", "flight"]))  # "fl"
print(longest_common_prefix(["dog", "racecar", "car"]))     # ""
```

**Solution 2: Vertical Scanning**
```python
def longest_common_prefix_vertical(strs: list[str]) -> str:
    """Compare characters column by column."""
    if not strs:
        return ""
    
    for i in range(len(strs[0])):
        char = strs[0][i]
        
        # Check if this character exists in all strings at position i
        for string in strs[1:]:
            if i >= len(string) or string[i] != char:
                return strs[0][:i]
    
    return strs[0]

# Test
print(longest_common_prefix_vertical(["flower", "flow", "flight"]))  # "fl"
```

---

### Q9: String Compression

**Problem**: Compress a string by replacing consecutive characters with character + count.

**Solution**:
```python
def compress_string(s: str) -> str:
    """
    Compress string (e.g., "aaabbc" -> "a3b2c1").
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if not s:
        return ""
    
    compressed = []
    count = 1
    
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count += 1
        else:
            compressed.append(s[i-1] + str(count))
            count = 1
    
    # Add last group
    compressed.append(s[-1] + str(count))
    
    result = ''.join(compressed)
    
    # Return original if compressed is not shorter
    return result if len(result) < len(s) else s

# Test
print(compress_string("aaabbc"))     # "a3b2c1"
print(compress_string("abc"))        # "abc" (not shorter)
print(compress_string("aabbccdd"))   # "a2b2c2d2"
```

**Explanation**:
1. Iterate through string comparing adjacent characters
2. Count consecutive occurrences
3. When character changes, add to result
4. Return compressed only if shorter than original

---

### Q10: Valid Parentheses

**Problem**: Check if string has valid parentheses (balanced and properly nested).

**Solution**:
```python
def is_valid_parentheses(s: str) -> bool:
    """
    Check if parentheses are valid.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:  # Closing bracket
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:  # Opening bracket
            stack.append(char)
    
    return len(stack) == 0

# Test
print(is_valid_parentheses("()"))        # True
print(is_valid_parentheses("()[]{}"))    # True
print(is_valid_parentheses("(]"))        # False
print(is_valid_parentheses("([)]"))      # False
print(is_valid_parentheses("{[]}"))      # True
```

**Explanation**:
1. Use stack to track opening brackets
2. For closing bracket, check if it matches top of stack
3. If stack is empty at end, all brackets matched

---

## Lists & Arrays

### Q11: Find Maximum and Minimum in List

**Problem**: Find the maximum and minimum values in a list.

**Solution 1: Using Built-in Functions**
```python
def find_max_min(nums: list[int]) -> tuple[int, int]:
    """
    Find max and min.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    return max(nums), min(nums)

# Test
print(find_max_min([3, 1, 4, 1, 5, 9, 2, 6]))  # (9, 1)
```

**Solution 2: Manual Iteration**
```python
def find_max_min_manual(nums: list[int]) -> tuple[int, int]:
    """Find max and min manually."""
    if not nums:
        raise ValueError("List is empty")
    
    max_val = nums[0]
    min_val = nums[0]
    
    for num in nums[1:]:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num
    
    return max_val, min_val

# Test
print(find_max_min_manual([3, 1, 4, 1, 5, 9, 2, 6]))  # (9, 1)
```

---

### Q12: Remove Duplicates from List

**Problem**: Remove duplicates from a list while preserving order.

**Solution 1: Using Set (Order Not Preserved)**
```python
def remove_duplicates_unordered(nums: list[int]) -> list[int]:
    """Remove duplicates (order not preserved)."""
    return list(set(nums))

# Test
print(remove_duplicates_unordered([1, 2, 2, 3, 4, 4, 5]))  # [1, 2, 3, 4, 5] (random order)
```

**Solution 2: Preserving Order**
```python
def remove_duplicates(nums: list[int]) -> list[int]:
    """
    Remove duplicates preserving order.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    seen = set()
    result = []
    
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    
    return result

# Test
print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))  # [1, 2, 3, 4, 5]
```

**Solution 3: Using dict.fromkeys()**
```python
def remove_duplicates_dict(nums: list[int]) -> list[int]:
    """Using dict to preserve order."""
    return list(dict.fromkeys(nums))

# Test
print(remove_duplicates_dict([1, 2, 2, 3, 4, 4, 5]))  # [1, 2, 3, 4, 5]
```

---

### Q13: Rotate List

**Problem**: Rotate a list to the right by k positions.

**Solution**:
```python
def rotate_list(nums: list[int], k: int) -> list[int]:
    """
    Rotate list to the right by k positions.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if not nums or k == 0:
        return nums
    
    n = len(nums)
    k = k % n  # Handle k > n
    
    # Rotate using slicing
    return nums[-k:] + nums[:-k]

# Test
print(rotate_list([1, 2, 3, 4, 5], 2))  # [4, 5, 1, 2, 3]
print(rotate_list([1, 2, 3, 4, 5], 7))  # [4, 5, 1, 2, 3] (7 % 5 = 2)
```

**In-Place Rotation**:
```python
def rotate_list_inplace(nums: list[int], k: int) -> None:
    """Rotate in-place."""
    n = len(nums)
    k = k % n
    
    # Reverse entire list
    nums.reverse()
    # Reverse first k elements
    nums[:k] = reversed(nums[:k])
    # Reverse remaining elements
    nums[k:] = reversed(nums[k:])

# Test
nums = [1, 2, 3, 4, 5]
rotate_list_inplace(nums, 2)
print(nums)  # [4, 5, 1, 2, 3]
```

---

### Q14: Find Missing Number

**Problem**: Find the missing number in a list containing n distinct numbers from 0 to n.

**Solution 1: Using Sum Formula**
```python
def find_missing_number(nums: list[int]) -> int:
    """
    Find missing number using sum formula.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    n = len(nums)
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum

# Test
print(find_missing_number([0, 1, 3]))        # 2
print(find_missing_number([0, 1, 2, 4, 5]))  # 3
```

**Explanation**:
- Sum of 0 to n = n * (n + 1) / 2
- Missing number = expected sum - actual sum

**Solution 2: Using XOR**
```python
def find_missing_number_xor(nums: list[int]) -> int:
    """Using XOR (a ^ a = 0, a ^ 0 = a)."""
    n = len(nums)
    result = n
    
    for i, num in enumerate(nums):
        result ^= i ^ num
    
    return result

# Test
print(find_missing_number_xor([0, 1, 3]))  # 2
```

---

### Q15: Two Sum Problem

**Problem**: Find two numbers in a list that add up to a target sum.

**Solution**:
```python
def two_sum(nums: list[int], target: int) -> list[int] | None:
    """
    Find indices of two numbers that add up to target.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    seen = {}  # value -> index
    
    for i, num in enumerate(nums):
        complement = target - num
        
        if complement in seen:
            return [seen[complement], i]
        
        seen[num] = i
    
    return None

# Test
print(two_sum([2, 7, 11, 15], 9))   # [0, 1]
print(two_sum([3, 2, 4], 6))        # [1, 2]
print(two_sum([3, 3], 6))           # [0, 1]
```

**Explanation**:
1. Use dictionary to store seen numbers and their indices
2. For each number, calculate complement (target - num)
3. If complement exists in dictionary, we found the pair
4. Otherwise, add current number to dictionary

---

*Continue with more sections...*

## Quick Reference

### Common List Operations

```python
# Create list
nums = [1, 2, 3, 4, 5]

# Access elements
first = nums[0]
last = nums[-1]

# Slicing
subset = nums[1:4]  # [2, 3, 4]
reversed_list = nums[::-1]  # [5, 4, 3, 2, 1]

# Modify
nums.append(6)
nums.insert(0, 0)
nums.remove(3)
popped = nums.pop()

# Search
index = nums.index(4)
exists = 4 in nums

# Sort
nums.sort()  # In-place
sorted_nums = sorted(nums)  # New list

# Comprehensions
squares = [x**2 for x in nums]
evens = [x for x in nums if x % 2 == 0]
```

---

*Content based on Python 3.9+ and common interview patterns (2025/2026)*
