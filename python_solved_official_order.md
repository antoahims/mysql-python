# Python 44 Solved Interview Programs — Official Curriculum Order

> **Runnable companion:** [`python_44_programs.py`](./python_44_programs.py) (182 assertions covering normal & edge cases — run `python3 python_44_programs.py`)  
> **Study plan & tracker:** [`mysql_python_timetable.md`](./mysql_python_timetable.md) · [`study_tracker.html`](./study_tracker.html)  
> **Scope:** All **9 Priority items** (`*`) + **Batch 3 (16)** + **Batch 1 (18)** + **Batch 2 (17)** = **44 unique programs (`P01`–`P44`)**, ordered strictly by the official Python curriculum rather than photo batch order.

---

## Module 0 — Fast 1-Year-Gap Python Syntax Refresher

Read this in **20–25 minutes** before touching `P01`. It restores muscle memory for every construct used in `P01`–`P44`.

### 1. Variables, Types & Truthiness
```python
x = 10            # int
pi = 3.14         # float
name = "Alice"    # str (immutable!)
ok = True         # bool (subclass of int: True == 1, False == 0)
nothing = None    # NoneType — always check with `is None` / `is not None`

# Swapping without temp
a, b = 1, 2
a, b = b, a       # (2, 1)

# Falsy values in Python:
# False, None, 0, 0.0, "", [], {}, set(), ()
```

### 2. Slicing (`seq[start:stop:step]`)
- `start` is **inclusive**, `stop` is **exclusive**, `step` defaults to `1`.
```python
s = "Python"
s[0]       # 'P' (first)
s[-1]      # 'n' (last)
s[1:4]     # 'yth'
s[:3]      # 'Pyt'
s[3:]      # 'hon'
s[::-1]    # 'nohtyP' (reverse — shortcut only; interviewers often ban this!)
s[::2]     # 'Pto' (every 2nd char)
```

### 3. Loops & `range()`
```python
range(5)          # 0, 1, 2, 3, 4
range(2, 6)       # 2, 3, 4, 5
range(10, 0, -2)  # 10, 8, 6, 4, 2

for i, ch in enumerate("abc"):   # (0,'a'), (1,'b'), (2,'c')
    pass

# while loop with two pointers (strings/lists)
left, right = 0, len(arr) - 1
while left < right:
    left += 1
    right -= 1
```

### 4. Strings & f-Strings
```python
age = 24
print(f"Name: {name}, next year: {age + 1}")
s.strip()          # remove outer whitespace
s.split()          # split on ANY run of whitespace -> list[str]
",".join(["a","b"])  # "a,b"
# Strings are IMMUTABLE: s[0] = "X" raises TypeError!
```

### 5. `ord()` & `chr()` — ASCII Map to Memorize
| Character Range | ASCII Codes | Conversion Trick |
|---|---|---|
| `'0'` – `'9'` | `48` – `57` | `ord(ch) - ord('0')` gives digit value |
| `'A'` – `'Z'` | `65` – `90` | **Upper → Lower:** `chr(ord(ch) + 32)` |
| `'a'` – `'z'` | `97` – `122` | **Lower → Upper:** `chr(ord(ch) - 32)` |
| Difference | **`32`** | `ord('a') - ord('A') == 32` |

### 6. Dict & Set Idioms
```python
# Frequency map (manual pattern)
freq = {}
for ch in "swiss":
    freq[ch] = freq.get(ch, 0) + 1   # {'s': 3, 'w': 1, 'i': 1}

# Dicts preserve insertion order in Python 3.7+!
list(dict.fromkeys([3, 1, 2, 1, 3]))  # [3, 1, 2]

# Set lookup is O(1) average (vs list O(n))
seen = {1, 2, 3}
2 in seen   # True in O(1)
# Note: {} is an EMPTY DICT, not a set! Use set() for an empty set.
```

### 7. List Comprehensions & Generator Expressions
```python
squares = [x * x for x in range(5)]                    # [0, 1, 4, 9, 16]
evens   = [x for x in range(10) if x % 2 == 0]         # [0, 2, 4, 6, 8]
vowels  = sum(1 for ch in "hello" if ch in "aeiou")    # 2 (no intermediate list)
```

### 8. Functions & Recursion Base Cases
```python
def greet(name="World"):
    return f"Hello, {name}"

# Every recursive function needs:
# 1. A BASE CASE that stops recursion (otherwise RecursionError).
# 2. A RECURSIVE STEP moving strictly closer to the base case.
# 3. A guard for invalid inputs (e.g., negative n in factorial/Fibonacci).
```

### 9. Top 7 Python Interview Gotchas
1. **`/` vs `//` vs `%`:** `7 / 2 == 3.5` (float), `7 // 2 == 3` (floor div), `-3 % 2 == 1` (always matches divisor sign in Python).
2. **Mutable default arguments:** never write `def f(lst=[]):`; use `def f(lst=None):` and initialize inside.
3. **Aliasing vs copying:** `b = a` shares the same list! Use `b = a.copy()` or `b = list(a)` to avoid mutating the caller's list.
4. **`list.sort()` vs `sorted()`:** `lst.sort()` mutates in place and returns `None`; `sorted(lst)` returns a new list.
5. **String concatenation in tight loops:** `result += ch` can be $O(n^2)$ conceptually; appending to a list and joining once is preferred in production.
6. **Integer division in Gauss formula:** use `n * (n + 1) // 2` (NOT `/`), so the result stays an exact `int`.
7. **Empty-input edge cases:** always test `""`, `[]`, single element, ties, negative numbers, mixed case, and punctuation.

---

## Complete Traceability Matrix

Every requested item is accounted for with **zero omissions**. Items marked `*` are the **9 User Priority items**.

### A. User's 9 Priority Items (`*`)
| # | Priority Item | Program ID | Module |
|---|---|---|---|
| 1 | Greatest of 3 numbers `*` | `P02` | Module 2 — Conditionals |
| 2 | Reverse string `*` | `P07` | Module 4 — Strings |
| 3 | Remove spaces `*` | `P09` | Module 4 — Strings |
| 4 | Uppercase / lowercase `*` | `P10` | Module 4 — Strings |
| 5 | Capital to small manually via ASCII `ord`/`chr` `*` | `P11` | Module 4 — Strings |
| 6 | Count vowels `*` | `P13` | Module 4 — Strings |
| 7 | Count words `*` | `P15` | Module 4 — Strings |
| 8 | Sum without `sum()` `*` | `P25` | Module 5 — Lists |
| 9 | Sort ascending & descending `*` | `P31` | Module 5 — Lists |

### B. Batch 3 — 16 Items (SDET-QA)
| Batch Ref | Original Topic | Program ID | Notes |
|---|---|---|---|
| B3 #1 | Swap 2 numbers | `P01` | Temp, arithmetic & tuple-unpacking |
| B3 #2 | Prime check | `P03` | Trial division up to $\sqrt{n}$ |
| B3 #3 | Factorial (loop) | `P04` | Iterative; recursive counterpart in `P42` |
| B3 #4 | Fibonacci (loop) | `P05` | Iterative; recursive counterpart in `P43` |
| B3 #5 | Sum of elements in list | `P25` | Combined with multiply in `P25` |
| B3 #6 | Min & max (list) | `P27` | Single-pass pair (covers B3 #6 & #12) |
| B3 #7 | Length of list without `len()` | `P24` | Counter loop |
| B3 #8 | Swap 1st & last element | `P29` | Non-mutating copy |
| B3 #9 | Reverse list | `P30` | Two-pointer swap |
| B3 #10 | Count occurrences in list | `P34` | Manual loop without `.count()` |
| B3 #11 | Multiply all numbers in list | `P25` | Combined with sum in `P25` |
| B3 #12 | Smallest & largest in list | `P27` | Same canonical algorithm as B3 #6 |
| B3 #13 | Palindrome string | `P08` | Two-pointer check + phrase option |
| B3 #14 | Reverse string | `P07` | Two-pointer without `[::-1]` |
| B3 #15 | Length of string | `P06` | Counter loop without `len()` |
| B3 #16 | Check special characters | `P22` | Returns `(found, special_chars)` |

### C. Batch 1 — 18 Items
| Batch Ref | Original Topic | Program ID | Notes |
|---|---|---|---|
| B1 #1 | Count vowels | `P13` | Priority `*` |
| B1 #2 | Count words | `P15` | Priority `*` |
| B1 #3 | Count characters | `P16` | With & without spaces |
| B1 #4 | Character exists | `P18` | Exact & case-insensitive |
| B1 #5 | Count occurrence of char / substring | `P19` | Non-overlapping & overlapping |
| B1 #6 | Remove spaces | `P09` | Priority `*` |
| B1 #7 | Uppercase / lowercase | `P10` | Priority `*` |
| B1 #8 | Replace word | `P20` | Whole-word boundary safe |
| B1 #9 | Count uppercase & lowercase | `P17` | ASCII ranges |
| B1 #10 | Remove duplicates preserving order | `P36` | Dict/seen order-preserving |
| B1 #11 | Anagram check | `P38` | $O(n)$ frequency dict |
| B1 #12 | Char frequency, repeated & non-repeated | `P37` | Dict + first repeated/unique |
| B1 #13 | Print only alphabets | `P21` | ASCII letter filter |
| B1 #14 | Capitalize first letter | `P12` | Mirrors `str.capitalize()` |
| B1 #15 | Longest word | `P23` | Outer punctuation stripped |
| B1 #16 | Greatest of 3 numbers | `P02` | Priority `*` |
| B1 #17 | Largest / smallest & second largest | `P27`, `P28` | Split cleanly into two programs |
| B1 #18 | Average of list | `P26` | Without `sum()` or `len()` |

### D. Batch 2 — 17 Items (5 String + 7 List + 5 Functions)
> **Source-note transparency:** On the handwritten sheet for Batch 2, list items **#3–#6** contain a handwritten `"string"` typo (they are list problems: common elements, missing number, even/odd count, min/max). Additionally, the **right edge of `photo-2.png` is cropped**; all topics below reflect the verified curriculum specification mapped directly to `P01`–`P44`.

| Batch Ref | Category | Original Topic | Program ID | Notes |
|---|---|---|---|---|
| B2 Str #1 | String | Count consonants | `P14` | ASCII letters excluding vowels |
| B2 Str #2 | String | Count words | `P15` | Priority `*` |
| B2 Str #3 | String | Count characters | `P16` | With & without spaces |
| B2 Str #4 | String | Replace word | `P20` | Shared with B1 #8 |
| B2 Str #5 | String | Char frequency, repeated & non-repeated | `P37` | Shared with B1 #12 |
| B2 List #1 | List | Sort ascending & descending | `P31` | Priority `*` |
| B2 List #2 | List | Merge two lists | `P32` | Without `+` or `.extend()` |
| B2 List #3 | List *(note: handwritten "string" typo)* | Common elements between lists / strings | `P39` | Works for lists & strings |
| B2 List #4 | List *(note: handwritten "string" typo)* | Missing number | `P35` | Gauss sum $1..n$ |
| B2 List #5 | List *(note: handwritten "string" typo)* | Count even & odd | `P33` | Handles `0` & negatives |
| B2 List #6 | List *(note: handwritten "string" typo)* | Min & max | `P27` | Shared with B1 #17, B3 #6/#12 |
| B2 List #7 | List | Reverse list | `P30` | Shared with B3 #9 |
| B2 Fn #1 | Functions | Square function | `P40` | Int & float |
| B2 Fn #2 | Functions | Prime function | `P41` | Reusable $O(\sqrt{n})$ fn |
| B2 Fn #3 | Functions | Recursive factorial | `P42` | Base case + negative guard |
| B2 Fn #4 | Functions | Recursive Fibonacci | `P43` | Pure & `@lru_cache` memoized |
| B2 Fn #5 | Functions | Count vowels function | `P44` | Reusable fn |

### E. Module Reconciliation (`P01`–`P44`)
| Module | Programs | Count |
|---|---|---:|
| Module 1 — Variables & Swapping | `P01` | 1 |
| Module 2 — Conditionals | `P02` | 1 |
| Module 3 — Loops & Math | `P03`–`P05` | 3 |
| Module 4 — Strings | `P06`–`P23` | 18 |
| Module 5 — Lists | `P24`–`P36` | 13 |
| Module 6 — Dicts & Sets | `P37`–`P39` | 3 |
| Module 7 — Functions & Recursion | `P40`–`P44` | 5 |
| **Total Unique Programs** | **`P01`–`P44`** | **44** |

---

## Module 1 — Variables & Swapping (`P01`)

### P01 — Swap Two Numbers
- **Source tags:** `B3 #1`
- **Problem:** Given two values `a` and `b`, swap their values and return `(a, b)`.
- **Manual interview logic (temp variable + arithmetic):**
```python
def p01_swap_manual(a, b):
    temp = a
    a = b
    b = temp
    return a, b

def p01_swap_arithmetic(a, b):
    a = a + b
    b = a - b
    a = a - b
    return a, b
```
- **Pythonic shortcut:**
```python
def p01_swap_pythonic(a, b):
    a, b = b, a
    return a, b
```
- **Sample I/O:** `(3, 7) -> (7, 3)` | `(-5, 10) -> (10, -5)`
- **Complexity:** Time $O(1)$ | Space $O(1)$
- **Edge-case note:** Tuple unpacking and temp variable work on **any** type (strings, lists, objects). Arithmetic swap only works on numbers (and can lose float precision or overflow in fixed-width languages like C/Java).

---

## Module 2 — Conditionals (`P02`)

### P02 — Greatest of Three Numbers `*`
- **Source tags:** `Priority`, `B1 #16`
- **Problem:** Return the largest among three numbers `a`, `b`, `c`.
- **Manual interview logic:**
```python
def p02_greatest_of_three_manual(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
```
- **Pythonic shortcut:**
```python
def p02_greatest_of_three_pythonic(a, b, c):
    return max(a, b, c)
```
- **Sample I/O:** `(10, 25, 15) -> 25` | `(-10, -2, -5) -> -2` | `(7, 7, 3) -> 7`
- **Complexity:** Time $O(1)$ | Space $O(1)$
- **Edge-case note:** Always use `>=` (not `>`) so ties like `(7, 7, 3)` return `7` instead of falling through to the `else` branch (`3`!).

---

## Module 3 — Loops & Math (`P03`–`P05`)

### P03 — Prime Number Check
- **Source tags:** `B3 #2`
- **Problem:** Determine whether integer `n` is a prime number.
- **Manual interview logic:**
```python
def p03_is_prime_manual(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True
```
- **Pythonic shortcut:**
```python
def p03_is_prime_pythonic(n):
    return n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))
```
- **Sample I/O:** `29 -> True` | `1 -> False` | `2 -> True` | `-7 -> False`
- **Complexity:** Time $O(\sqrt{n})$ | Space $O(1)$
- **Edge-case note:** `n <= 1` (including `0`, `1`, negatives) is **not** prime; `2` is the only even prime. Checking `divisor * divisor <= n` avoids floating-point rounding issues of `n ** 0.5`.

### P04 — Factorial (Iterative Loop)
- **Source tags:** `B3 #3`
- **Problem:** Compute $n!$ for non-negative integer $n$ using a loop.
- **Manual interview logic:**
```python
def p04_factorial_loop_manual(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```
- **Pythonic shortcut:**
```python
import math
def p04_factorial_pythonic(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)
```
- **Sample I/O:** `0 -> 1` | `1 -> 1` | `5 -> 120` | `7 -> 5040`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** By definition $0! = 1$ and $1! = 1$. Negative inputs raise `ValueError`. Iterative avoids Python's recursion stack limit (`~1000`).

### P05 — Fibonacci Series (Iterative Loop)
- **Source tags:** `B3 #4`
- **Problem:** Generate the first `terms` numbers of the Fibonacci sequence starting at `0, 1`.
- **Manual interview logic:**
```python
def p05_fibonacci_loop_manual(terms):
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")
    series = []
    a, b = 0, 1
    for _ in range(terms):
        series.append(a)
        nxt = a + b
        a = b
        b = nxt
    return series
```
- **Pythonic shortcut:**
```python
def p05_fibonacci_loop_pythonic(terms):
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")
    series = []
    a, b = 0, 1
    for _ in range(terms):
        series.append(a)
        a, b = b, a + b
    return series
```
- **Sample I/O:** `0 -> []` | `1 -> [0]` | `7 -> [0, 1, 1, 2, 3, 5, 8]`
- **Complexity:** Time $O(n)$ | Space $O(n)$ for output list ($O(1)$ auxiliary)
- **Edge-case note:** Guard `terms < 0`, `terms == 0 -> []`, `terms == 1 -> [0]`. Ask the interviewer whether series starts at `0, 1` or `1, 1`.

---

## Module 4 — Strings (`P06`–`P23`)

### P06 — Length of a String (Without `len()`)
- **Source tags:** `B3 #15`
- **Problem:** Return the number of characters in string `s` without using `len()`.
- **Manual interview logic:**
```python
def p06_string_length_manual(s):
    count = 0
    for _ in s:
        count += 1
    return count
```
- **Pythonic shortcut:**
```python
def p06_string_length_pythonic(s):
    return len(s)
```
- **Sample I/O:** `"" -> 0` | `"hello world" -> 11`
- **Complexity:** Time $O(n)$ | Space $O(1)$ (Pythonic `len()` is $O(1)$)
- **Edge-case note:** Spaces, digits, and punctuation all count as characters.

### P07 — Reverse a String `*`
- **Source tags:** `Priority`, `B3 #14`
- **Problem:** Reverse string `s` without `[::-1]` or `reversed()`.
- **Manual interview logic:**
```python
def p07_reverse_string_manual(s):
    chars = list(s)
    left = 0
    right = p06_string_length_manual(s) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    result = ""
    for ch in chars:
        result += ch
    return result
```
- **Pythonic shortcut:**
```python
def p07_reverse_string_pythonic(s):
    return s[::-1]
```
- **Sample I/O:** `"Python" -> "nohtyP"` | `"" -> ""` | `"a b!c" -> "c!b a"`
- **Complexity:** Time $O(n)$ (with `"".join(chars)`) | Space $O(n)$
- **Edge-case note:** Because Python strings are immutable, you must convert to a list (or prepend/append into a new structure). Two-pointer swap is also preferred over `rev = ch + rev` (which creates a new string every iteration).

### P08 — Palindrome String Check
- **Source tags:** `B3 #13`
- **Problem:** Check whether `s` reads the same forward and backward.
- **Manual interview logic:**
```python
def p08_is_palindrome_manual(s, ignore_case=True, ignore_non_alnum=False):
    cleaned = []
    for ch in s:
        if ignore_non_alnum and not (
            ("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9")
        ):
            continue
        if ignore_case and "A" <= ch <= "Z":
            ch = chr(ord(ch) + 32)
        cleaned.append(ch)
    left, right = 0, p24_list_length_manual(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True
```
- **Pythonic shortcut:**
```python
def p08_is_palindrome_pythonic(s, ignore_case=True, ignore_non_alnum=False):
    t = "".join(ch for ch in s if ch.isalnum()) if ignore_non_alnum else s
    if ignore_case:
        t = t.lower()
    return t == t[::-1]
```
- **Sample I/O:** `"Madam" -> True` | `"hello" -> False` | `"A man, a plan, a canal: Panama!" (ignore_non_alnum=True) -> True`
- **Complexity:** Time $O(n)$ | Space $O(n)$ (can be $O(1)$ if skipping in place)
- **Edge-case note:** Empty string and single character are palindromes. Clarify case sensitivity and punctuation handling with the interviewer.

### P09 — Remove Spaces from a String `*`
- **Source tags:** `Priority`, `B1 #6`
- **Problem:** Remove all space characters (`" "`) from `s` without `.replace()`.
- **Manual interview logic:**
```python
def p09_remove_spaces_manual(s):
    result_chars = []
    for ch in s:
        if ch != " ":
            result_chars.append(ch)
    out = ""
    for ch in result_chars:
        out += ch
    return out
```
- **Pythonic shortcut:**
```python
def p09_remove_spaces_pythonic(s):
    return s.replace(" ", "")
```
- **Sample I/O:** `" a  b c " -> "abc"` | `"   " -> ""`
- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** To remove **all** whitespace (`\t`, `\n`, `\r`), check `ch not in " \t\n\r\v\f"` (or Pythonic `"".join(s.split())`).

### P10 — Convert to Uppercase and Lowercase `*`
- **Source tags:** `Priority`, `B1 #7`
- **Problem:** Return both the uppercase and lowercase forms of string `s`.
- **Manual interview logic:**
```python
def p10_to_upper_and_lower_manual(s):
    upper_out = ""
    lower_out = ""
    for ch in s:
        code = ord(ch)
        if 97 <= code <= 122:
            upper_out += chr(code - 32)
            lower_out += ch
        elif 65 <= code <= 90:
            upper_out += ch
            lower_out += chr(code + 32)
        else:
            upper_out += ch
            lower_out += ch
    return upper_out, lower_out
```
- **Pythonic shortcut:**
```python
def p10_to_upper_and_lower_pythonic(s):
    return s.upper(), s.lower()
```
- **Sample I/O:** `"Hello World!" -> ("HELLO WORLD!", "hello world!")`
- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Manual ASCII handles `'A'–'Z'` and `'a'–'z'` and leaves digits/punctuation untouched. For Unicode accented letters, built-in `.upper()` / `.lower()` is required.

### P11 — Capital to Small Manually via ASCII `ord`/`chr` `*`
- **Source tags:** `Priority`
- **Problem:** Convert only uppercase ASCII letters (`'A'–'Z'`) to lowercase (`'a'–'z'`) manually without `.lower()`.
- **Manual interview logic:**
```python
def p11_upper_to_lower_ascii_manual(s):
    result = ""
    for ch in s:
        code = ord(ch)
        if 65 <= code <= 90:       # 'A'..'Z'
            result += chr(code + 32)  # 'a'..'z'
        else:
            result += ch
    return result
```
- **Pythonic shortcut:**
```python
def p11_upper_to_lower_ascii_pythonic(s):
    return "".join(chr(ord(ch) + 32) if "A" <= ch <= "Z" else ch for ch in s)
```
- **Sample I/O:** `"PyThOn 3.12!" -> "python 3.12!"` | `"HELLO" -> "hello"`
- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Memorize **`ord('A')=65`, `ord('Z')=90`, `ord('a')=97`, `ord('z')=122`, offset `+32`**. Never shift blindly without the range check, or spaces/digits get corrupted (`' ' -> '@'`, `'0' -> 'P'`).

### P12 — Capitalize First Letter
- **Source tags:** `B1 #14`
- **Problem:** Uppercase the first character of a string and lowercase the remaining characters (matching `str.capitalize()`).
- **Manual interview logic:**
```python
def p12_capitalize_first_manual(s):
    if p06_string_length_manual(s) == 0:
        return ""
    result = ""
    index = 0
    for ch in s:
        code = ord(ch)
        if index == 0:
            result += chr(code - 32) if 97 <= code <= 122 else ch
        else:
            result += chr(code + 32) if 65 <= code <= 90 else ch
        index += 1
    return result
```
- **Pythonic shortcut:**
```python
def p12_capitalize_first_pythonic(s):
    return s.capitalize()
```
- **Sample I/O:** `"hELLO world" -> "Hello world"` | `"" -> ""` | `" hello" -> " hello"`
- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** If the interviewer means "capitalize the first letter of **every** word", use `.title()` (or track word starts manually). If index `0` is a space or digit, `.capitalize()` leaves it unchanged and lowercases the rest.

### P13 — Count Vowels `*`
- **Source tags:** `Priority`, `B1 #1`
- **Problem:** Count all vowels (`a, e, i, o, u`, case-insensitive) in string `s`.
- **Manual interview logic:**
```python
def p13_count_vowels_manual(s):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        for v in vowels:
            if ch == v:
                count += 1
                break
    return count
```
- **Pythonic shortcut:**
```python
def p13_count_vowels_pythonic(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")
```
- **Sample I/O:** `"Hello, World!" -> 3` | `"rhythm" -> 0` | `"AEIOUaeiou" -> 10`
- **Complexity:** Time $O(n)$ (inner loop is constant size 10) | Space $O(1)$
- **Edge-case note:** Uppercase vowels (`A, E, I, O, U`) must be included; `y` is conventionally excluded unless stated.

### P14 — Count Consonants
- **Source tags:** `B2 Str #1`
- **Problem:** Count alphabetic consonants in string `s` (ignore vowels, digits, spaces, punctuation).
- **Manual interview logic:**
```python
def p14_count_consonants_manual(s):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        is_alpha = ("a" <= ch <= "z") or ("A" <= ch <= "Z")
        if is_alpha:
            is_vowel = False
            for v in vowels:
                if ch == v:
                    is_vowel = True
                    break
            if not is_vowel:
                count += 1
    return count
```
- **Pythonic shortcut:**
```python
def p14_count_consonants_pythonic(s):
    return sum(1 for ch in s.lower() if ch.isascii() and ch.isalpha() and ch not in "aeiou")
```
- **Sample I/O:** `"Hello, World!" -> 7` | `"AEIOU" -> 0` | `"123 !@#" -> 0`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Classic trap: forgetting to check `is_alpha` counts spaces, digits, and punctuation as consonants!

### P15 — Count Words `*`
- **Source tags:** `Priority`, `B1 #2`, `B2 Str #2`
- **Problem:** Count the number of whitespace-separated words in string `s`.
- **Manual interview logic (state machine):**
```python
def p15_count_words_manual(s):
    count = 0
    in_word = False
    for ch in s:
        is_ws = ch in (" ", "\t", "\n", "\r", "\v", "\f")
        if is_ws:
            in_word = False
        elif not in_word:
            count += 1
            in_word = True
    return count
```
- **Pythonic shortcut:**
```python
def p15_count_words_pythonic(s):
    return len(s.split())
```
- **Sample I/O:** `"  one   two\tthree\nfour  " -> 4` | `"" -> 0` | `"   \t\n " -> 0`
- **Complexity:** Time $O(n)$ | Space $O(1)$ manual ($O(n)$ for `s.split()`)
- **Edge-case note:** **Never** count `spaces + 1`! That breaks on empty strings, leading/trailing spaces, multiple consecutive spaces, and tabs/newlines.

### P16 — Count Characters
- **Source tags:** `B1 #3`, `B2 Str #3`
- **Problem:** Count characters in `s`, supporting both total length and excluding spaces.
- **Manual interview logic:**
```python
def p16_count_characters_manual(s, include_spaces=True):
    count = 0
    for ch in s:
        if include_spaces or ch != " ":
            count += 1
    return count
```
- **Pythonic shortcut:**
```python
def p16_count_characters_pythonic(s, include_spaces=True):
    return len(s) if include_spaces else len(s.replace(" ", ""))
```
- **Sample I/O:** `("a b c", True) -> 5` | `("a b c", False) -> 3`
- **Complexity:** Time $O(n)$ | Space $O(1)$ manual
- **Edge-case note:** Always clarify whether spaces are included or excluded — interviewers frequently expect you to ask.

### P17 — Count Uppercase & Lowercase Letters
- **Source tags:** `B1 #9`
- **Problem:** Count uppercase and lowercase ASCII letters separately in `s`.
- **Manual interview logic:**
```python
def p17_count_upper_lower_manual(s):
    upper = 0
    lower = 0
    for ch in s:
        code = ord(ch)
        if 65 <= code <= 90:
            upper += 1
        elif 97 <= code <= 122:
            lower += 1
    return upper, lower
```
- **Pythonic shortcut:**
```python
def p17_count_upper_lower_pythonic(s):
    return (
        sum(1 for ch in s if ch.isascii() and ch.isupper()),
        sum(1 for ch in s if ch.isascii() and ch.islower()),
    )
```
- **Sample I/O:** `"AbCdeF!" -> (3, 3)` | `"123!@#" -> (0, 0)`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Digits, spaces, and punctuation increment neither counter.

### P18 — Check If Character Exists in String
- **Source tags:** `B1 #4`
- **Problem:** Check whether single character `target` exists in string `s` without using `in`.
- **Manual interview logic:**
```python
def p18_char_exists_manual(s, target, ignore_case=False):
    if p06_string_length_manual(target) != 1:
        raise ValueError("target must be a single character.")
    t = chr(ord(target) + 32) if (ignore_case and "A" <= target <= "Z") else target
    for ch in s:
        c = chr(ord(ch) + 32) if (ignore_case and "A" <= ch <= "Z") else ch
        if c == t:
            return True
    return False
```
- **Pythonic shortcut:**
```python
def p18_char_exists_pythonic(s, target, ignore_case=False):
    if len(target) != 1:
        raise ValueError("target must be a single character.")
    return (target.lower() in s.lower()) if ignore_case else (target in s)
```
- **Sample I/O:** `("Python", "y") -> True` | `("Python", "p", ignore_case=True) -> True` | `("", "a") -> False`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Validate `len(target) == 1` so accidental multi-char inputs fail loudly instead of always returning `False`.

### P19 — Count Occurrence of Char / Substring
- **Source tags:** `B1 #5`
- **Problem:** Count occurrences of `sub` in `s` (non-overlapping by default, optional overlapping mode).
- **Manual interview logic:**
```python
def p19_count_occurrence_manual(s, sub, overlapping=False):
    m = p06_string_length_manual(sub)
    n = p06_string_length_manual(s)
    if m == 0:
        raise ValueError("sub must be non-empty.")
    count = 0
    i = 0
    while i <= n - m:
        matched = True
        for j in range(m):
            if s[i + j] != sub[j]:
                matched = False
                break
        if matched:
            count += 1
            i += 1 if overlapping else m
        else:
            i += 1
    return count
```
- **Pythonic shortcut:**
```python
import re
def p19_count_occurrence_pythonic(s, sub, overlapping=False):
    if not sub:
        raise ValueError("sub must be non-empty.")
    if not overlapping:
        return s.count(sub)
    return len(re.findall(f"(?={re.escape(sub)})", s))
```
- **Sample I/O:** `("banana", "a") -> 3` | `("aaaa", "aa", False) -> 2` | `("aaaa", "aa", True) -> 3`
- **Complexity:** Time $O(n \cdot m)$ manual | Space $O(1)$
- **Edge-case note:** Guard empty `sub` (`"".count` returns `len(s)+1` in Python, which surprises candidates). Advancing by `m` matches `str.count()`.

### P20 — Replace a Word
- **Source tags:** `B1 #8`, `B2 Str #4`
- **Problem:** Replace whole-word occurrences of `old_word` with `new_word` while preserving punctuation and spacing.
- **Manual interview logic:**
```python
def _is_word_char(ch):
    return ("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9") or ch == "_"

def p20_replace_word_manual(text, old_word, new_word):
    m = p06_string_length_manual(old_word)
    n = p06_string_length_manual(text)
    if m == 0:
        raise ValueError("old_word must be non-empty.")
    out = ""
    i = 0
    while i < n:
        if i <= n - m:
            matched = True
            for j in range(m):
                if text[i + j] != old_word[j]:
                    matched = False
                    break
            if matched:
                before_ok = (i == 0) or (not _is_word_char(text[i - 1]))
                after_ok = (i + m == n) or (not _is_word_char(text[i + m]))
                if before_ok and after_ok:
                    out += new_word
                    i += m
                    continue
        out += text[i]
        i += 1
    return out
```
- **Pythonic shortcut:**
```python
import re
def p20_replace_word_pythonic(text, old_word, new_word):
    if not old_word:
        raise ValueError("old_word must be non-empty.")
    return re.sub(rf"\b{re.escape(old_word)}\b", lambda _: new_word, text)
```
- **Sample I/O:** `("cat scatter, cat!", "cat", "dog") -> "dog scatter, dog!"`
- **Complexity:** Time $O(n \cdot m)$ | Space $O(n)$
- **Edge-case note:** Plain `text.replace("cat", "dog")` corrupts `"scatter"` into `"sdogter"`. Wrapping `new_word` in `lambda _: new_word` also prevents `re.sub` from interpreting `\1` backreferences!

### P21 — Print Only Alphabets
- **Source tags:** `B1 #13`
- **Problem:** Extract and return only ASCII alphabetic characters from `s`.
- **Manual interview logic:**
```python
def p21_only_alphabets_manual(s):
    result = ""
    for ch in s:
        if ("a" <= ch <= "z") or ("A" <= ch <= "Z"):
            result += ch
    return result
```
- **Pythonic shortcut:**
```python
def p21_only_alphabets_pythonic(s):
    return "".join(ch for ch in s if ch.isascii() and ch.isalpha())
```
- **Sample I/O:** `"Py3th0n_Rocks!" -> "PythnRocks"` | `"123!@#" -> ""`
- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Note that `"_"` is considered a word char in regex (`\w`) but is **not** an alphabet.

### P22 — Check Special Characters
- **Source tags:** `B3 #16`
- **Problem:** Determine whether `s` contains any special character (non-letter, non-digit, non-whitespace) and return those characters.
- **Manual interview logic:**
```python
def p22_check_special_chars_manual(s):
    specials = ""
    for ch in s:
        is_alpha = ("a" <= ch <= "z") or ("A" <= ch <= "Z")
        is_digit = "0" <= ch <= "9"
        is_ws = ch in (" ", "\t", "\n", "\r", "\v", "\f")
        if not (is_alpha or is_digit or is_ws):
            specials += ch
    return (p06_string_length_manual(specials) > 0, specials)
```
- **Pythonic shortcut:**
```python
def p22_check_special_chars_pythonic(s):
    specials = "".join(ch for ch in s if not (ch.isalnum() or ch.isspace()))
    return (bool(specials), specials)
```
- **Sample I/O:** `"a@b#c!" -> (True, "@#!")` | `"Hello 123\n" -> (False, "")`
- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Explicitly decide whether spaces/newlines count as special characters (usually **no**).

### P23 — Longest Word in a Sentence
- **Source tags:** `B1 #15`
- **Problem:** Find the longest word in a sentence (strip outer punctuation; first longest wins ties).
- **Manual interview logic:**
```python
def p23_longest_word_manual(sentence):
    punct = ".,!?;:'\"()[]{}"
    best, best_len, current = "", 0, ""
    for ch in sentence + " ":
        if ch in (" ", "\t", "\n", "\r", "\v", "\f"):
            if current != "":
                start, end = 0, p06_string_length_manual(current) - 1
                while start <= end and current[start] in punct:
                    start += 1
                while end >= start and current[end] in punct:
                    end -= 1
                word = ""
                for k in range(start, end + 1):
                    word += current[k]
                wlen = p06_string_length_manual(word)
                if wlen > best_len:
                    best, best_len = word, wlen
                current = ""
        else:
            current += ch
    return best
```
- **Pythonic shortcut:**
```python
def p23_longest_word_pythonic(sentence):
    punct = ".,!?;:'\"()[]{}"
    words = [w.strip(punct) for w in sentence.split()]
    words = [w for w in words if w]
    return max(words, key=len, default="")
```
- **Sample I/O:** `"Hello, extraordinary! world." -> "extraordinary"` | `"code java ruby" -> "code"` | `"!!! ..." -> ""`
- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Appending a sentinel `" "` ensures the final word is flushed without duplicating code. Strict `>` keeps the first word on ties.

---

## Module 5 — Lists (`P24`–`P36`)

### P24 — Length of a List (Without `len()`)
- **Source tags:** `B3 #7`
- **Problem:** Count elements in a list without calling `len()`.
- **Manual interview logic:**
```python
def p24_list_length_manual(items):
    count = 0
    for _ in items:
        count += 1
    return count
```
- **Pythonic shortcut:**
```python
def p24_list_length_pythonic(items):
    return len(items)
```
- **Sample I/O:** `[10, 20, 30, 40] -> 4` | `[] -> 0`
- **Complexity:** Time $O(n)$ manual ($O(1)$ Pythonic `len()`) | Space $O(1)$
- **Edge-case note:** Works on empty lists, nested lists (counts top-level elements only), and any iterable.

### P25 — Sum Without `sum()` `*` & Multiply All Elements
- **Source tags:** `Priority`, `B3 #5`, `B3 #11`
- **Problem:** Return `(sum_of_elements, product_of_elements)` without calling `sum()` or `math.prod()`.
- **Manual interview logic:**
```python
def p25_sum_and_product_manual(nums):
    total_sum = 0
    total_prod = 1
    for x in nums:
        total_sum += x
        total_prod *= x
    return total_sum, total_prod
```
- **Pythonic shortcut:**
```python
import math
def p25_sum_and_product_pythonic(nums):
    return sum(nums), math.prod(nums)
```
- **Sample I/O:** `[2, 3, 4] -> (9, 24)` | `[-2, 3, 0, 5] -> (6, 0)` | `[] -> (0, 1)`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Classic bug: initializing `total_prod = 0` makes every product `0`! Initialize `total_sum = 0` (additive identity) and `total_prod = 1` (multiplicative identity).

### P26 — Average of List Elements
- **Source tags:** `B1 #18`
- **Problem:** Compute the arithmetic mean without `sum()` or `len()`.
- **Manual interview logic:**
```python
def p26_average_manual(nums):
    total = 0
    count = 0
    for x in nums:
        total += x
        count += 1
    if count == 0:
        return None
    return total / count
```
- **Pythonic shortcut:**
```python
def p26_average_pythonic(nums):
    return (sum(nums) / len(nums)) if nums else None
```
- **Sample I/O:** `[-4, 0, 4, 8] -> 2.0` | `[] -> None`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Guard `count == 0` to avoid `ZeroDivisionError`.

### P27 — Minimum & Maximum in a List
- **Source tags:** `B1 #17`, `B2 List #6`, `B3 #6`, `B3 #12`
- **Problem:** Find `(minimum, maximum)` in one pass without `min()` or `max()`.
- **Manual interview logic:**
```python
def p27_min_and_max_manual(nums):
    if p24_list_length_manual(nums) == 0:
        return None
    lo = nums[0]
    hi = nums[0]
    for x in nums:
        if x < lo:
            lo = x
        if x > hi:
            hi = x
    return lo, hi
```
- **Pythonic shortcut:**
```python
def p27_min_and_max_pythonic(nums):
    return (min(nums), max(nums)) if nums else None
```
- **Sample I/O:** `[-3, 7, -10, 7, 0] -> (-10, 7)` | `[42] -> (42, 42)` | `[] -> None`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Never initialize `hi = 0` or `lo = 9999` — initialize both to `nums[0]` so all-negative or huge numbers work cleanly.

### P28 — Second Largest Element (Distinct)
- **Source tags:** `B1 #17`
- **Problem:** Return the second largest **distinct** element in one pass (or `None` if fewer than 2 distinct values).
- **Manual interview logic:**
```python
def p28_second_largest_manual(nums):
    largest = None
    second = None
    for x in nums:
        if largest is None or x > largest:
            if largest is not None and x != largest:
                second = largest
            largest = x
        elif x != largest and (second is None or x > second):
            second = x
    return second
```
- **Pythonic shortcut:**
```python
def p28_second_largest_pythonic(nums):
    unique_sorted = sorted(set(nums), reverse=True)
    return unique_sorted[1] if len(unique_sorted) >= 2 else None
```
- **Sample I/O:** `[10, 10, 5] -> 5` | `[5, 5, 5] -> None` | `[-10, -2, -5] -> -5`
- **Complexity:** Time $O(n)$ manual vs $O(n \log n)$ sorted | Space $O(1)$ manual
- **Edge-case note:** Interviewers love testing duplicates (`[10, 10, 5]`) and all-negative lists (`[-10, -2, -5]`). Using `None` instead of `0` handles negatives effortlessly.

### P29 — Swap First & Last Elements
- **Source tags:** `B3 #8`
- **Problem:** Swap the first and last items of a list without mutating the caller's list.
- **Manual interview logic:**
```python
def p29_swap_first_last_manual(items):
    out = []
    for x in items:
        out.append(x)
    n = p24_list_length_manual(out)
    if n >= 2:
        temp = out[0]
        out[0] = out[n - 1]
        out[n - 1] = temp
    return out
```
- **Pythonic shortcut:**
```python
def p29_swap_first_last_pythonic(items):
    out = list(items)
    if len(out) >= 2:
        out[0], out[-1] = out[-1], out[0]
    return out
```
- **Sample I/O:** `[10, 20, 30, 40] -> [40, 20, 30, 10]` | `[9] -> [9]` | `[] -> []`
- **Complexity:** Time $O(n)$ copy ($O(1)$ if in-place) | Space $O(n)$ copy
- **Edge-case note:** Guard `n >= 2` so empty lists don't raise `IndexError`.

### P30 — Reverse a List
- **Source tags:** `B2 List #7`, `B3 #9`
- **Problem:** Reverse a list without `[::-1]`, `.reverse()`, or `reversed()`.
- **Manual interview logic:**
```python
def p30_reverse_list_manual(items):
    out = []
    for x in items:
        out.append(x)
    left, right = 0, p24_list_length_manual(out) - 1
    while left < right:
        out[left], out[right] = out[right], out[left]
        left += 1
        right -= 1
    return out
```
- **Pythonic shortcut:**
```python
def p30_reverse_list_pythonic(items):
    return list(items)[::-1]
```
- **Sample I/O:** `[1, 2, 3, 4] -> [4, 3, 2, 1]` | `[] -> []`
- **Complexity:** Time $O(n)$ | Space $O(n)$ copy ($O(1)$ if in-place)
- **Edge-case note:** Remember `lst.reverse()` mutates in place and returns `None`!

### P31 — Sort Ascending & Descending `*`
- **Source tags:** `Priority`, `B2 List #1`
- **Problem:** Return `(ascending_list, descending_list)` without `.sort()` or `sorted()`.
- **Manual interview logic (Bubble Sort with early exit):**
```python
def p31_sort_asc_desc_manual(nums):
    asc = []
    for x in nums:
        asc.append(x)
    n = p24_list_length_manual(asc)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if asc[j] > asc[j + 1]:
                asc[j], asc[j + 1] = asc[j + 1], asc[j]
                swapped = True
        if not swapped:
            break
    desc = p30_reverse_list_manual(asc)
    return asc, desc
```
- **Pythonic shortcut:**
```python
def p31_sort_asc_desc_pythonic(nums):
    return sorted(nums), sorted(nums, reverse=True)
```
- **Sample I/O:** `[3, -1, 4, 1, 5, -9, 2] -> ([-9, -1, 1, 2, 3, 4, 5], [5, 4, 3, 2, 1, -1, -9])`
- **Complexity:** Bubble sort: Time $O(n^2)$ worst / $O(n)$ already sorted (early exit) | Space $O(n)$ copy. Python's Timsort (`sorted()`): $O(n \log n)$ worst / $O(n)$ best.
- **Edge-case note:** Reusing `p30_reverse_list_manual(asc)` avoids running a second $O(n^2)$ sort! Mention Merge Sort ($O(n \log n)$) as the faster manual upgrade if asked.

### P32 — Merge Two Lists
- **Source tags:** `B2 List #2`
- **Problem:** Combine two lists into one new list preserving order without `+` or `.extend()`.
- **Manual interview logic:**
```python
def p32_merge_two_lists_manual(list_a, list_b):
    merged = []
    for x in list_a:
        merged.append(x)
    for y in list_b:
        merged.append(y)
    return merged
```
- **Pythonic shortcut:**
```python
def p32_merge_two_lists_pythonic(list_a, list_b):
    return [*list_a, *list_b]
```
- **Sample I/O:** `([1, 2], [3, 4, 5]) -> [1, 2, 3, 4, 5]` | `([], [1]) -> [1]`
- **Complexity:** Time $O(n + m)$ | Space $O(n + m)$
- **Edge-case note:** Does not mutate `list_a` or `list_b` (unlike `list_a.extend(list_b)`).

### P33 — Count Even & Odd Numbers
- **Source tags:** `B2 List #5`
- **Problem:** Return `(even_count, odd_count)` for a list of integers.
- **Manual interview logic:**
```python
def p33_count_even_odd_manual(nums):
    even = 0
    odd = 0
    for x in nums:
        if x % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd
```
- **Pythonic shortcut:**
```python
def p33_count_even_odd_pythonic(nums):
    even = sum(1 for x in nums if x % 2 == 0)
    return even, len(nums) - even
```
- **Sample I/O:** `[-4, -3, 0, 1, 2, 7] -> (3, 3)` | `[] -> (0, 0)`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** `0` is **even** (`0 % 2 == 0`), and negative odd numbers give `-3 % 2 == 1` in Python (always test `x % 2 == 0`, not `x % 2 == 1`, across languages).

### P34 — Count Occurrences in a List
- **Source tags:** `B3 #10`
- **Problem:** Count how many times `target` appears in `items` without `.count()`.
- **Manual interview logic:**
```python
def p34_count_occurrences_manual(items, target):
    count = 0
    for x in items:
        if x == target:
            count += 1
    return count
```
- **Pythonic shortcut:**
```python
def p34_count_occurrences_pythonic(items, target):
    return list(items).count(target)
```
- **Sample I/O:** `([1, 2, 1, 3, 1], 1) -> 3` | `([1, 2], 9) -> 0`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Missing target safely returns `0`. Note Python quirk: `True == 1` and `False == 0` in mixed lists!

### P35 — Find the Missing Number (`1..n`)
- **Source tags:** `B2 List #4`
- **Problem:** Given distinct integers from `1..n` with exactly one missing, find the missing integer.
- **Manual interview logic (Gauss sum formula):**
```python
def p35_missing_number_manual(nums, n=None):
    count = p24_list_length_manual(nums)
    expected_n = (count + 1) if n is None else n
    expected_sum = expected_n * (expected_n + 1) // 2
    actual_sum = 0
    for x in nums:
        actual_sum += x
    return expected_sum - actual_sum
```
- **Pythonic shortcut:**
```python
def p35_missing_number_pythonic(nums, n=None):
    expected_n = (len(nums) + 1) if n is None else n
    return expected_n * (expected_n + 1) // 2 - sum(nums)
```
- **Sample I/O:** `[1, 2, 4, 5] -> 3` | `[2, 3, 4] -> 1` | `([1, 2, 3], n=4) -> 4`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Use `// 2` (exact integer division). If `n` isn't provided, `len(nums) + 1` works even when `1` or `n` is the missing number. In fixed-width languages (Java/C++), XOR avoids integer overflow.

### P36 — Remove Duplicates Preserving Order
- **Source tags:** `B1 #10`
- **Problem:** Deduplicate a list while keeping each element's **first-seen order**.
- **Manual interview logic:**
```python
def p36_remove_duplicates_manual(items):
    seen = {}
    unique = []
    for x in items:
        if x not in seen:
            seen[x] = True
            unique.append(x)
    return unique
```
- **Pythonic shortcut:**
```python
def p36_remove_duplicates_pythonic(items):
    return list(dict.fromkeys(items))
```
- **Sample I/O:** `[3, 1, 2, 1, 3, 4, 2] -> [3, 1, 2, 4]` | `[] -> []`
- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** **Trap:** `list(set(items))` destroys original order! Use a `seen` dict/set (or `dict.fromkeys()`). For unhashable elements (like nested lists), fall back to `if x not in unique:` ($O(n^2)$).

---

## Module 6 — Dicts & Sets (`P37`–`P39`)

### P37 — Character Frequency, Repeated & Non-Repeated Characters
- **Source tags:** `B1 #12`, `B2 Str #5`
- **Problem:** Compute frequency of each character plus repeated chars, non-repeated chars, first repeated, and first non-repeated character.
- **Manual interview logic:**
```python
def p37_char_frequency_manual(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    repeated, non_repeated = [], []
    for ch in freq:
        if freq[ch] > 1:
            repeated.append(ch)
        else:
            non_repeated.append(ch)
    return {
        "freq": freq,
        "repeated": repeated,
        "non_repeated": non_repeated,
        "first_repeated": repeated[0] if p24_list_length_manual(repeated) > 0 else None,
        "first_non_repeated": non_repeated[0] if p24_list_length_manual(non_repeated) > 0 else None,
    }
```
- **Pythonic shortcut:**
```python
from collections import Counter
def p37_char_frequency_pythonic(s):
    freq = dict(Counter(s))
    repeated = [ch for ch, c in freq.items() if c > 1]
    non_repeated = [ch for ch, c in freq.items() if c == 1]
    return {
        "freq": freq,
        "repeated": repeated,
        "non_repeated": non_repeated,
        "first_repeated": next(iter(repeated), None),
        "first_non_repeated": next(iter(non_repeated), None),
    }
```
- **Sample I/O:** `"swiss"` → `freq={'s':3,'w':1,'i':1}`, `repeated=['s']`, `non_repeated=['w','i']`, `first_non_repeated='w'`
- **Complexity:** Time $O(n)$ | Space $O(k)$ where $k$ is unique characters
- **Edge-case note:** Empty string or all-duplicate string returns `None` for `first_non_repeated`. Because Python 3.7+ dicts preserve insertion order, iterating `freq` finds the exact first non-repeated character in original string order.

### P38 — Anagram Check
- **Source tags:** `B1 #11`
- **Problem:** Determine whether two strings are anagrams (same character counts; case/space insensitive by default).
- **Manual interview logic:**
```python
def p38_is_anagram_manual(a, b, ignore_spaces=True, ignore_case=True):
    counts = {}
    for ch in a:
        if ignore_spaces and ch == " ":
            continue
        if ignore_case and "A" <= ch <= "Z":
            ch = chr(ord(ch) + 32)
        counts[ch] = counts.get(ch, 0) + 1
    for ch in b:
        if ignore_spaces and ch == " ":
            continue
        if ignore_case and "A" <= ch <= "Z":
            ch = chr(ord(ch) + 32)
        if ch not in counts:
            return False
        counts[ch] -= 1
    for ch in counts:
        if counts[ch] != 0:
            return False
    return True
```
- **Pythonic shortcut:**
```python
from collections import Counter
def p38_is_anagram_pythonic(a, b, ignore_spaces=True, ignore_case=True):
    ca = a.replace(" ", "") if ignore_spaces else a
    cb = b.replace(" ", "") if ignore_spaces else b
    if ignore_case:
        ca, cb = ca.lower(), cb.lower()
    return Counter(ca) == Counter(cb)
```
- **Sample I/O:** `("Dormitory", "Dirty room") -> True` | `("hello", "world") -> False`
- **Complexity:** Time $O(n + m)$ frequency dict (better than `sorted()` $O(n \log n)$!) | Space $O(k)$
- **Edge-case note:** Checking `counts[ch] != 0` catches length mismatches like `"ab"` vs `"abc"` and `"aab"` vs `"abb"`.

### P39 — Common Elements Between Lists / Strings
- **Source tags:** `B2 List #3` *(handwritten "string" typo noted)*
- **Problem:** Find unique common elements between two lists or two strings, preserving the order of the first iterable.
- **Manual interview logic:**
```python
def p39_common_elements_manual(a, b):
    b_map = {}
    for item in b:
        b_map[item] = True
    seen = {}
    common = []
    for item in a:
        if item in b_map and item not in seen:
            seen[item] = True
            common.append(item)
    return common
```
- **Pythonic shortcut:**
```python
def p39_common_elements_pythonic(a, b):
    b_set = set(b)
    return list(dict.fromkeys(item for item in a if item in b_set))
```
- **Sample I/O:** `([1, 2, 2, 3, 4], [2, 4, 4, 5]) -> [2, 4]` | `("programming", "gaming") -> ['g', 'a', 'm', 'i', 'n']`
- **Complexity:** Time $O(n + m)$ | Space $O(n + m)$
- **Edge-case note:** Pure `set(a) & set(b)` works too, but loses order; the `b_set` + `dict.fromkeys` version stays $O(n + m)$ **and** preserves order.

---

## Module 7 — Functions & Recursion (`P40`–`P44`)

### P40 — Square Function
- **Source tags:** `B2 Fn #1`
- **Problem:** Write a reusable function returning the square of number `n`.
- **Manual interview logic:**
```python
def p40_square_manual(n):
    return n * n
```
- **Pythonic shortcut:**
```python
def p40_square_pythonic(n):
    return n ** 2
```
- **Sample I/O:** `5 -> 25` | `-7 -> 49` | `2.5 -> 6.25` | `0 -> 0`
- **Complexity:** Time $O(1)$ | Space $O(1)$
- **Edge-case note:** Always watch precedence: `-7 ** 2` in Python is `-(7 ** 2) = -49`, whereas `(-7) ** 2 == 49`!

### P41 — Prime-Checking Function
- **Source tags:** `B2 Fn #2`
- **Problem:** Package the prime check into a clean, reusable function `is_prime(n) -> bool`.
- **Manual interview logic:**
```python
def p41_is_prime_fn_manual(n):
    return p03_is_prime_manual(n)  # O(sqrt(n)), skips evens after 2
```
- **Pythonic shortcut:**
```python
def p41_is_prime_fn_pythonic(n):
    return p03_is_prime_pythonic(n)
```
- **Sample I/O:** `1 -> False` | `2 -> True` | `17 -> True` | `25 -> False`
- **Complexity:** Time $O(\sqrt{n})$ | Space $O(1)$
- **Edge-case note:** Always return a boolean (`True`/`False`) rather than only printing inside the function so callers can reuse it (e.g., filtering primes from a list).

### P42 — Recursive Factorial
- **Source tags:** `B2 Fn #3`
- **Problem:** Compute $n!$ recursively.
- **Manual interview logic:**
```python
def p42_factorial_recursive_manual(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:          # base case: 0! = 1, 1! = 1
        return 1
    return n * p42_factorial_recursive_manual(n - 1)
```
- **Pythonic shortcut:**
```python
import math
def p42_factorial_recursive_pythonic(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)
```
- **Sample I/O:** `0 -> 1` | `1 -> 1` | `6 -> 720`
- **Complexity:** Time $O(n)$ | Space $O(n)$ call stack (vs $O(1)$ in iterative `P04`)
- **Edge-case note:** Forgetting `n < 0` or the base case causes `RecursionError`. Python has no tail-call optimization and defaults to a recursion limit of `1000`.

### P43 — Recursive Fibonacci
- **Source tags:** `B2 Fn #4`
- **Problem:** Return the `n`-th Fibonacci number (`F(0)=0, F(1)=1`) recursively (plus memoized version & series helper).
- **Manual interview logic:**
```python
def p43_fibonacci_recursive_manual(n):
    if n < 0:
        raise ValueError("Index cannot be negative.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return p43_fibonacci_recursive_manual(n - 1) + p43_fibonacci_recursive_manual(n - 2)
```
- **Pythonic shortcut (memoized):**
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def p43_fibonacci_recursive_pythonic(n):
    if n < 0:
        raise ValueError("Index cannot be negative.")
    return n if n <= 1 else p43_fibonacci_recursive_pythonic(n - 1) + p43_fibonacci_recursive_pythonic(n - 2)

def p43_fibonacci_series_recursive(terms):
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")
    return [p43_fibonacci_recursive_pythonic(i) for i in range(terms)]
```
- **Sample I/O:** `n=7 -> 13` | `terms=8 -> [0, 1, 1, 2, 3, 5, 8, 13]` | `memo(30) -> 832040`
- **Complexity:** Naive recursion: Time **$O(2^n)$**, Space $O(n)$. Memoized `@lru_cache`: Time **$O(n)$**, Space $O(n)$.
- **Edge-case note:** Mentioning the jump from $O(2^n)$ to $O(n)$ via memoization (`@lru_cache`) or iterative `P05` is an instant senior-level bonus point in interviews!

### P44 — Count Vowels Function
- **Source tags:** `B2 Fn #5`
- **Problem:** Wrap vowel counting into a reusable function `count_vowels(s) -> int`.
- **Manual interview logic:**
```python
def p44_count_vowels_fn_manual(s):
    return p13_count_vowels_manual(s)
```
- **Pythonic shortcut:**
```python
def p44_count_vowels_fn_pythonic(s):
    return p13_count_vowels_pythonic(s)
```
- **Sample I/O:** `"Interview Prep 2026!" -> 5` | `"XYZ" -> 0` | `"" -> 0`
- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Returns an `int` (not `print()` only), handles empty strings, mixed case, digits, and punctuation.
