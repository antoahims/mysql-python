# Module 0 — Fast 1-Year-Gap Python Syntax Refresher

> **Read time:** 10–15 minutes (+ 40m hands-on warmup typing tiny snippets). Once this clicks, you have every building block needed for `P01`–`P44`.

## 1. Variables, Types & Truthiness
```python
x = 10            # int
pi = 3.14         # float
name = "Alice"    # str (immutable!)
ok = True         # bool (True == 1, False == 0)
nothing = None    # check with `is None` / `is not None`

a, b = 1, 2
a, b = b, a       # Python swap -> (2, 1)

# Falsy values: False, None, 0, 0.0, "", [], {}, set(), ()
```

## 2. Slicing (`seq[start:stop:step]`)
`start` is **inclusive**, `stop` is **exclusive**, `step` defaults to `1`.
```python
s = "Python"
s[0]       # 'P'
s[-1]      # 'n'
s[1:4]     # 'yth'
s[:3]      # 'Pyt'
s[3:]      # 'hon'
s[::-1]    # 'nohtyP' (shortcut only — interviewers often ban this!)
s[::2]     # 'Pto'
```

## 3. Loops & `range()`
```python
range(5)          # 0, 1, 2, 3, 4
range(2, 6)       # 2, 3, 4, 5
range(10, 0, -2)  # 10, 8, 6, 4, 2

for i, ch in enumerate("abc"):   # (0,'a'), (1,'b'), (2,'c')
    pass

# Two-pointer while loop (used in reverse/palindrome!)
left, right = 0, len(arr) - 1
while left < right:
    left += 1
    right -= 1
```

## 4. Strings & f-Strings
```python
age = 24
print(f"Name: {name}, next year: {age + 1}")
s.strip()              # remove outer whitespace
s.split()              # split on ANY whitespace run -> list[str]
",".join(["a", "b"])   # "a,b"
# Strings are IMMUTABLE: s[0] = "X" raises TypeError!
```

## 5. ASCII Map (`ord()` / `chr()`) — Must Memorize for `P11*`
| Character Range | ASCII Codes | Conversion Formula |
|---|---|---|
| `'0'` – `'9'` | `48` – `57` | `ord(ch) - ord('0')` → digit int |
| `'A'` – `'Z'` | `65` – `90` | **Upper → Lower:** `chr(ord(ch) + 32)` |
| `'a'` – `'z'` | `97` – `122` | **Lower → Upper:** `chr(ord(ch) - 32)` |
| Gap | **`32`** | `ord('a') - ord('A') == 32` |

## 6. Dict & Set Idioms
```python
freq = {}
for ch in "swiss":
    freq[ch] = freq.get(ch, 0) + 1       # {'s': 3, 'w': 1, 'i': 1}

list(dict.fromkeys([3, 1, 2, 1, 3]))     # [3, 1, 2] (preserves order!)

seen = {1, 2, 3}
2 in seen                                # O(1) average lookup
# Gotcha: {} is an EMPTY DICT, not a set! Use set() for an empty set.
```

## 7. Comprehensions, Functions & Recursion
```python
squares = [x * x for x in range(5)]                 # [0, 1, 4, 9, 16]
vowels  = sum(1 for ch in "hello" if ch in "aeiou") # 2

def greet(name="World"):
    return f"Hello, {name}"

# Recursion always needs:
# 1. Base case (stops recursion -> avoids RecursionError)
# 2. Recursive step moving strictly closer to the base case
# 3. Invalid-input guard (e.g., n < 0)
```

## 8. Top 6 Interview Gotchas
1. **`/` vs `//` vs `%`:** `7 / 2 == 3.5`, `7 // 2 == 3`, `-3 % 2 == 1` (Python modulo matches divisor sign).
2. **Mutable default args:** Never write `def f(lst=[]):` — use `def f(lst=None):`.
3. **Aliasing vs copying:** `b = a` shares the same list! Use `b = a.copy()` or `list(a)`.
4. **`lst.sort()` vs `sorted(lst)`:** `.sort()` mutates in place & returns `None`; `sorted()` returns a new list.
5. **Gauss integer division:** Always `n * (n + 1) // 2` (NOT `/`).
6. **Always test edge cases:** `""`, `[]`, single item, ties, negatives, mixed case, punctuation.

---

### 5-Minute Warmup (Write Cold Before Starting `P01`)
1. Reverse `"hello"` into a new string using a loop.
2. Count character frequency of `"banana"` with a plain `dict`.
3. Slice `"interview"` to grab `"view"` and every 2nd character.
