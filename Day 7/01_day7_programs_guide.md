# Day 7 Programs Guide — Modules 5–7 (`P24`–`P44`)

> **How to use (Read → Hide → Write):** Read the problem prompt and Sample I/O, code it yourself first (no forbidden shortcuts!), **then** click **Show Answer** to compare manual interview logic vs Pythonic shortcut.  
> **Verify locally:** `python3 "02_day7_practice.py"`

---

## Module 5 — Lists (`P24`–`P36`)

### P24 — Length of a List (Without `len()`)
- **Tags:** `B3 #7`
- **Prompt:** Count elements in a list without calling `len()`.
- **Sample I/O:** `[10, 20, 30, 40] -> 4` | `[] -> 0`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p24_list_length_manual(items):
    count = 0
    for _ in items:
        count += 1
    return count
```

**Pythonic shortcut:**
```python
def p24_list_length_pythonic(items):
    return len(items)
```

- **Complexity:** Time $O(n)$ manual ($O(1)$ Pythonic `len()`) | Space $O(1)$
- **Edge-case note:** Works on empty lists and nested lists (counts top-level elements only).
</details>

### P25 — Sum Without `sum()` `*` & Multiply All Elements
- **Tags:** `Priority`, `B3 #5`, `B3 #11`
- **Prompt:** Return `(sum_of_elements, product_of_elements)` without calling `sum()` or `math.prod()`.
- **Sample I/O:** `[2, 3, 4] -> (9, 24)` | `[-2, 3, 0, 5] -> (6, 0)` | `[] -> (0, 1)`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p25_sum_and_product_manual(nums):
    total_sum = 0
    total_prod = 1
    for x in nums:
        total_sum += x
        total_prod *= x
    return total_sum, total_prod
```

**Pythonic shortcut:**
```python
import math
def p25_sum_and_product_pythonic(nums):
    return sum(nums), math.prod(nums)
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Initialize `total_sum = 0` and **`total_prod = 1`** (initializing product to `0` makes every answer `0`!).
</details>

### P26 — Average of List Elements
- **Tags:** `B1 #18`
- **Prompt:** Compute the arithmetic mean without `sum()` or `len()` (return `None` if empty).
- **Sample I/O:** `[-4, 0, 4, 8] -> 2.0` | `[] -> None`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p26_average_pythonic(nums):
    return (sum(nums) / len(nums)) if nums else None
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Always guard `count == 0` to prevent `ZeroDivisionError`.
</details>

### P27 — Minimum & Maximum in a List
- **Tags:** `B1 #17`, `B2 List #6`, `B3 #6`, `B3 #12`
- **Prompt:** Find `(minimum, maximum)` in one pass without `min()` or `max()`.
- **Sample I/O:** `[-3, 7, -10, 7, 0] -> (-10, 7)` | `[42] -> (42, 42)` | `[] -> None`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p27_min_and_max_pythonic(nums):
    return (min(nums), max(nums)) if nums else None
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Never initialize `hi = 0` or `lo = 9999` — initialize both to `nums[0]` so all-negative or huge lists work properly.
</details>

### P28 — Second Largest Element (Distinct)
- **Tags:** `B1 #17`
- **Prompt:** Return the second largest **distinct** element in one pass (or `None` if fewer than 2 distinct values).
- **Sample I/O:** `[10, 10, 5] -> 5` | `[5, 5, 5] -> None` | `[-10, -2, -5] -> -5`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p28_second_largest_pythonic(nums):
    unique_sorted = sorted(set(nums), reverse=True)
    return unique_sorted[1] if len(unique_sorted) >= 2 else None
```

- **Complexity:** Time $O(n)$ manual vs $O(n \log n)$ sorted | Space $O(1)$ manual
- **Edge-case note:** Interviewers test duplicates (`[10, 10, 5]`), all-equal (`[5, 5, 5]`), and negatives (`[-10, -2, -5]`). Using `None` instead of `0` nails all three!
</details>

### P29 — Swap First & Last Elements
- **Tags:** `B3 #8`
- **Prompt:** Swap the first and last items of a list without mutating the caller's list.
- **Sample I/O:** `[10, 20, 30, 40] -> [40, 20, 30, 10]` | `[9] -> [9]` | `[] -> []`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p29_swap_first_last_pythonic(items):
    out = list(items)
    if len(out) >= 2:
        out[0], out[-1] = out[-1], out[0]
    return out
```

- **Complexity:** Time $O(n)$ copy ($O(1)$ in-place) | Space $O(n)$ copy
- **Edge-case note:** Guard `n >= 2` so empty lists don't raise `IndexError`.
</details>

### P30 — Reverse a List
- **Tags:** `B2 List #7`, `B3 #9`
- **Prompt:** Reverse a list using two pointers (no `[::-1]`, `.reverse()`, or `reversed()`).
- **Sample I/O:** `[1, 2, 3, 4] -> [4, 3, 2, 1]` | `[] -> []`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p30_reverse_list_pythonic(items):
    return list(items)[::-1]
```

- **Complexity:** Time $O(n)$ | Space $O(n)$ copy ($O(1)$ in-place)
- **Edge-case note:** Remember `lst.reverse()` mutates in place and returns `None`!
</details>

### P31 — Sort Ascending & Descending `*`
- **Tags:** `Priority`, `B2 List #1`
- **Prompt:** Return `(ascending_list, descending_list)` without `.sort()` or `sorted()`.
- **Sample I/O:** `[3, -1, 4, 1, 5, -9, 2] -> ([-9, -1, 1, 2, 3, 4, 5], [5, 4, 3, 2, 1, -1, -9])`

<details>
<summary>Show Answer</summary>

**Manual interview logic (Bubble Sort with early exit):**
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

**Pythonic shortcut:**
```python
def p31_sort_asc_desc_pythonic(nums):
    return sorted(nums), sorted(nums, reverse=True)
```

- **Complexity:** Bubble sort: $O(n^2)$ worst / $O(n)$ already sorted (early exit). Python Timsort: $O(n \log n)$ worst / $O(n)$ best.
- **Edge-case note:** Reusing `p30_reverse_list_manual(asc)` avoids a second $O(n^2)$ sort. Mention Merge Sort ($O(n \log n)$) as the scalable manual alternative.
</details>

### P32 — Merge Two Lists
- **Tags:** `B2 List #2`
- **Prompt:** Combine two lists into one new list preserving order without `+` or `.extend()`.
- **Sample I/O:** `([1, 2], [3, 4, 5]) -> [1, 2, 3, 4, 5]` | `([], [1]) -> [1]`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p32_merge_two_lists_manual(list_a, list_b):
    merged = []
    for x in list_a:
        merged.append(x)
    for y in list_b:
        merged.append(y)
    return merged
```

**Pythonic shortcut:**
```python
def p32_merge_two_lists_pythonic(list_a, list_b):
    return [*list_a, *list_b]
```

- **Complexity:** Time $O(n + m)$ | Space $O(n + m)$
- **Edge-case note:** Non-mutating — neither `list_a` nor `list_b` is modified.
</details>

### P33 — Count Even & Odd Numbers
- **Tags:** `B2 List #5` *(note: handwritten "string" typo on original sheet)*
- **Prompt:** Return `(even_count, odd_count)` for a list of integers.
- **Sample I/O:** `[-4, -3, 0, 1, 2, 7] -> (3, 3)` | `[] -> (0, 0)`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p33_count_even_odd_pythonic(nums):
    even = sum(1 for x in nums if x % 2 == 0)
    return even, len(nums) - even
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** `0` is **even** (`0 % 2 == 0`). Always test `x % 2 == 0` (not `== 1`), which stays safe for negatives across languages.
</details>

### P34 — Count Occurrences in a List
- **Tags:** `B3 #10`
- **Prompt:** Count how many times `target` appears in `items` without `.count()`.
- **Sample I/O:** `([1, 2, 1, 3, 1], 1) -> 3` | `([1, 2], 9) -> 0`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p34_count_occurrences_manual(items, target):
    count = 0
    for x in items:
        if x == target:
            count += 1
    return count
```

**Pythonic shortcut:**
```python
def p34_count_occurrences_pythonic(items, target):
    return list(items).count(target)
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Missing target safely returns `0`. Note Python quirk: `True == 1` and `False == 0`!
</details>

### P35 — Find the Missing Number (`1..n`)
- **Tags:** `B2 List #4` *(note: handwritten "string" typo on original sheet)*
- **Prompt:** Given distinct integers from `1..n` with exactly one missing, find the missing integer.
- **Sample I/O:** `[1, 2, 4, 5] -> 3` | `[2, 3, 4] -> 1` | `([1, 2, 3], n=4) -> 4`

<details>
<summary>Show Answer</summary>

**Manual interview logic (Gauss sum formula):**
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

**Pythonic shortcut:**
```python
def p35_missing_number_pythonic(nums, n=None):
    expected_n = (len(nums) + 1) if n is None else n
    return expected_n * (expected_n + 1) // 2 - sum(nums)
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Use `// 2` so result stays an exact `int`. Mention XOR as the overflow-safe alternative in Java/C++.
</details>

### P36 — Remove Duplicates Preserving Order
- **Tags:** `B1 #10`
- **Prompt:** Deduplicate a list while keeping each element's **first-seen order**.
- **Sample I/O:** `[3, 1, 2, 1, 3, 4, 2] -> [3, 1, 2, 4]` | `[] -> []`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p36_remove_duplicates_pythonic(items):
    return list(dict.fromkeys(items))
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** **Trap:** `list(set(items))` loses order! Use a `seen` dict or `dict.fromkeys()`.
</details>

---

## Module 6 — Dicts & Sets (`P37`–`P39`)

### P37 — Character Frequency, Repeated & Non-Repeated Characters
- **Tags:** `B1 #12`, `B2 Str #5`
- **Prompt:** Compute frequency of each character plus repeated chars, non-repeated chars, first repeated, and first non-repeated character.
- **Sample I/O:** `"swiss"` → `freq={'s':3,'w':1,'i':1}`, `repeated=['s']`, `non_repeated=['w','i']`, `first_non_repeated='w'`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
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

- **Complexity:** Time $O(n)$ | Space $O(k)$ unique chars
- **Edge-case note:** Python 3.7+ dicts preserve insertion order, so iterating `freq` finds the exact first non-repeated character.
</details>

### P38 — Anagram Check
- **Tags:** `B1 #11`
- **Prompt:** Determine whether two strings are anagrams (same character counts; case/space insensitive by default).
- **Sample I/O:** `("Dormitory", "Dirty room") -> True` | `("hello", "world") -> False`

<details>
<summary>Show Answer</summary>

**Manual interview logic ($O(n)$ frequency dict):**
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

**Pythonic shortcut:**
```python
from collections import Counter
def p38_is_anagram_pythonic(a, b, ignore_spaces=True, ignore_case=True):
    ca = a.replace(" ", "") if ignore_spaces else a
    cb = b.replace(" ", "") if ignore_spaces else b
    if ignore_case:
        ca, cb = ca.lower(), cb.lower()
    return Counter(ca) == Counter(cb)
```

- **Complexity:** Time $O(n + m)$ (beats `sorted()` $O(n \log n)$!) | Space $O(k)$
- **Edge-case note:** Checking `counts[ch] != 0` catches mismatches like `"ab"` vs `"abc"`.
</details>

### P39 — Common Elements Between Lists / Strings
- **Tags:** `B2 List #3` *(note: handwritten "string" typo on original sheet)*
- **Prompt:** Find unique common elements between two lists or two strings, preserving the order of the first iterable.
- **Sample I/O:** `([1, 2, 2, 3, 4], [2, 4, 4, 5]) -> [2, 4]` | `("programming", "gaming") -> ['g', 'a', 'm', 'i', 'n']`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p39_common_elements_pythonic(a, b):
    b_set = set(b)
    return list(dict.fromkeys(item for item in a if item in b_set))
```

- **Complexity:** Time $O(n + m)$ | Space $O(n + m)$
- **Edge-case note:** Plain `set(a) & set(b)` works too, but loses order. `b_set` + `dict.fromkeys` preserves order in $O(n + m)$.
</details>

---

## Module 7 — Functions & Recursion (`P40`–`P44`)

### P40 — Square Function
- **Tags:** `B2 Fn #1`
- **Prompt:** Write a reusable function returning the square of number `n`.
- **Sample I/O:** `5 -> 25` | `-7 -> 49` | `2.5 -> 6.25` | `0 -> 0`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p40_square_manual(n):
    return n * n
```

**Pythonic shortcut:**
```python
def p40_square_pythonic(n):
    return n ** 2
```

- **Complexity:** Time $O(1)$ | Space $O(1)$
- **Edge-case note:** Watch precedence: `-7 ** 2 == -49`, while `(-7) ** 2 == 49`!
</details>

### P41 — Prime-Checking Function
- **Tags:** `B2 Fn #2`
- **Prompt:** Package the prime check into a clean, reusable function `is_prime(n) -> bool`.
- **Sample I/O:** `1 -> False` | `2 -> True` | `17 -> True` | `25 -> False`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p41_is_prime_fn_manual(n):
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

**Pythonic shortcut:**
```python
def p41_is_prime_fn_pythonic(n):
    return n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))
```

- **Complexity:** Time $O(\sqrt{n})$ | Space $O(1)$
- **Edge-case note:** Return a `bool` rather than only calling `print()` inside the function so callers can reuse it in filters/loops.
</details>

### P42 — Recursive Factorial
- **Tags:** `B2 Fn #3`
- **Prompt:** Compute $n!$ recursively.
- **Sample I/O:** `0 -> 1` | `1 -> 1` | `6 -> 720`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p42_factorial_recursive_manual(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:          # base case: 0! = 1, 1! = 1
        return 1
    return n * p42_factorial_recursive_manual(n - 1)
```

**Pythonic shortcut:**
```python
import math
def p42_factorial_recursive_pythonic(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)
```

- **Complexity:** Time $O(n)$ | Space $O(n)$ call stack
- **Edge-case note:** Forgetting `n < 0` or the base case causes `RecursionError`. Python's default recursion limit is `1000`.
</details>

### P43 — Recursive Fibonacci
- **Tags:** `B2 Fn #4`
- **Prompt:** Return the `n`-th Fibonacci number (`F(0)=0, F(1)=1`) recursively (plus memoized version & series helper).
- **Sample I/O:** `n=7 -> 13` | `terms=8 -> [0, 1, 1, 2, 3, 5, 8, 13]` | `memo(30) -> 832040`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut (memoized):**
```python
from functools import lru_cache

@lru_cache(maxsize=None)
def p43_fibonacci_recursive_pythonic(n):
    if n < 0:
        raise ValueError("Index cannot be negative.")
    return n if n <= 1 else p43_fibonacci_recursive_pythonic(n - 1) + p43_fibonacci_recursive_pythonic(n - 2)
```

- **Complexity:** Naive: Time **$O(2^n)$**, Space $O(n)$. Memoized: Time **$O(n)$**, Space $O(n)$.
- **Edge-case note:** Calling out the exponential $O(2^n) \to O(n)$ memoization jump is an instant interview bonus!
</details>

### P44 — Count Vowels Function
- **Tags:** `B2 Fn #5`
- **Prompt:** Wrap vowel counting into a reusable function `count_vowels(s) -> int`.
- **Sample I/O:** `"Interview Prep 2026!" -> 5` | `"XYZ" -> 0` | `"" -> 0`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p44_count_vowels_fn_manual(s):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        for v in vowels:
            if ch == v:
                count += 1
                break
    return count
```

**Pythonic shortcut:**
```python
def p44_count_vowels_fn_pythonic(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Returns an `int` (reusable in expressions), handles empty strings, mixed case, digits, and punctuation.
</details>

---

## Done with `P24`–`P44`?
Run:
```bash
python3 "02_day7_practice.py"
```
Then move straight to [`03_final_mock_exam_90min.md`](./03_final_mock_exam_90min.md)!
