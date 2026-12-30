# Day 6 Programs Guide — Modules 1–4 (`P01`–`P23`)

> **How to use (Read → Hide → Write):** Read the problem prompt and Sample I/O, code it yourself first, **then** click **Show Answer** to compare manual interview logic vs Pythonic shortcut.  
> **Verify locally:** `python3 "03_day6_practice.py"`

---

## Module 1 — Variables & Swapping (`P01`)

### P01 — Swap Two Numbers
- **Tags:** `B3 #1`
- **Prompt:** Given two values `a` and `b`, swap their values and return `(a, b)`.
- **Sample I/O:** `(3, 7) -> (7, 3)` | `(-5, 10) -> (10, -5)`

<details>
<summary>Show Answer</summary>

**Manual interview logic (temp variable + arithmetic):**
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

**Pythonic shortcut:**
```python
def p01_swap_pythonic(a, b):
    a, b = b, a
    return a, b
```

- **Complexity:** Time $O(1)$ | Space $O(1)$
- **Edge-case note:** Temp variable and tuple unpacking work on **any** type (strings, lists, objects). Arithmetic swap only works on numbers (and can lose float precision or overflow in fixed-width languages like C/Java).
</details>

---

## Module 2 — Conditionals (`P02`)

### P02 — Greatest of Three Numbers `*`
- **Tags:** `Priority`, `B1 #16`
- **Prompt:** Return the largest among three numbers `a`, `b`, `c`.
- **Sample I/O:** `(10, 25, 15) -> 25` | `(-10, -2, -5) -> -2` | `(7, 7, 3) -> 7`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p02_greatest_of_three_manual(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
```

**Pythonic shortcut:**
```python
def p02_greatest_of_three_pythonic(a, b, c):
    return max(a, b, c)
```

- **Complexity:** Time $O(1)$ | Space $O(1)$
- **Edge-case note:** Always use `>=` (not `>`) so ties like `(7, 7, 3)` return `7` instead of falling through to the `else` branch (`3`!).
</details>

---

## Module 3 — Loops & Math (`P03`–`P05`)

### P03 — Prime Number Check
- **Tags:** `B3 #2`
- **Prompt:** Determine whether integer `n` is a prime number.
- **Sample I/O:** `29 -> True` | `1 -> False` | `2 -> True` | `-7 -> False`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p03_is_prime_pythonic(n):
    return n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))
```

- **Complexity:** Time $O(\sqrt{n})$ | Space $O(1)$
- **Edge-case note:** `n <= 1` (`0`, `1`, negatives) is **not** prime; `2` is the only even prime. Using `divisor * divisor <= n` avoids floating-point rounding issues of `n ** 0.5`.
</details>

### P04 — Factorial (Iterative Loop)
- **Tags:** `B3 #3`
- **Prompt:** Compute $n!$ for non-negative integer $n$ using a loop.
- **Sample I/O:** `0 -> 1` | `1 -> 1` | `5 -> 120` | `7 -> 5040`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p04_factorial_loop_manual(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```

**Pythonic shortcut:**
```python
import math
def p04_factorial_pythonic(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** By definition $0! = 1$ and $1! = 1$. Negative inputs raise `ValueError`. Iterative avoids Python's recursion limit (`~1000`).
</details>

### P05 — Fibonacci Series (Iterative Loop)
- **Tags:** `B3 #4`
- **Prompt:** Generate the first `terms` numbers of the Fibonacci sequence starting at `0, 1`.
- **Sample I/O:** `0 -> []` | `1 -> [0]` | `7 -> [0, 1, 1, 2, 3, 5, 8]`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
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

- **Complexity:** Time $O(n)$ | Space $O(n)$ for output ($O(1)$ auxiliary)
- **Edge-case note:** Guard `terms < 0`, `terms == 0 -> []`, `terms == 1 -> [0]`. Ask whether the series starts at `0, 1` or `1, 1`.
</details>

---

## Module 4A — Strings Core (`P06`–`P12`)

### P06 — Length of a String (Without `len()`)
- **Tags:** `B3 #15`
- **Prompt:** Return the number of characters in string `s` without using `len()`.
- **Sample I/O:** `"" -> 0` | `"hello world" -> 11`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p06_string_length_manual(s):
    count = 0
    for _ in s:
        count += 1
    return count
```

**Pythonic shortcut:**
```python
def p06_string_length_pythonic(s):
    return len(s)
```

- **Complexity:** Time $O(n)$ | Space $O(1)$ (Pythonic `len()` is $O(1)$)
- **Edge-case note:** Spaces, digits, and punctuation all count as characters.
</details>

### P07 — Reverse a String `*`
- **Tags:** `Priority`, `B3 #14`
- **Prompt:** Reverse string `s` without slicing `[::-1]` or `reversed()`.
- **Sample I/O:** `"Python" -> "nohtyP"` | `"" -> ""` | `"a b!c" -> "c!b a"`

<details>
<summary>Show Answer</summary>

**Manual interview logic (two-pointer swap):**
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

**Pythonic shortcut:**
```python
def p07_reverse_string_pythonic(s):
    return s[::-1]
```

- **Complexity:** Time $O(n)$ (with `"".join(chars)`) | Space $O(n)$
- **Edge-case note:** Python strings are immutable, so convert to a list (or build a new string). Two-pointer swap is cleaner than `rev = ch + rev` on every iteration.
</details>

### P08 — Palindrome String Check
- **Tags:** `B3 #13`
- **Prompt:** Check whether `s` reads the same forward and backward (support optional case-insensitive & punctuation-ignoring phrase checks).
- **Sample I/O:** `"Madam" -> True` | `"hello" -> False` | `"A man, a plan, a canal: Panama!" (ignore_non_alnum=True) -> True`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p08_is_palindrome_manual(s, ignore_case=True, ignore_non_alnum=False):
    cleaned = []
    cleaned_len = 0
    for ch in s:
        if ignore_non_alnum and not (
            ("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9")
        ):
            continue
        if ignore_case and "A" <= ch <= "Z":
            ch = chr(ord(ch) + 32)
        cleaned.append(ch)
        cleaned_len += 1
    left, right = 0, cleaned_len - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True
```

**Pythonic shortcut:**
```python
def p08_is_palindrome_pythonic(s, ignore_case=True, ignore_non_alnum=False):
    t = "".join(ch for ch in s if ch.isalnum()) if ignore_non_alnum else s
    if ignore_case:
        t = t.lower()
    return t == t[::-1]
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Empty string and single character are palindromes. Clarify case sensitivity and punctuation rules up front.
</details>

### P09 — Remove Spaces from a String `*`
- **Tags:** `Priority`, `B1 #6`
- **Prompt:** Remove all space characters (`" "`) from `s` without `.replace()`.
- **Sample I/O:** `" a  b c " -> "abc"` | `"   " -> ""`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p09_remove_spaces_pythonic(s):
    return s.replace(" ", "")
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** To remove **all** whitespace (`\t`, `\n`, `\r`), check `ch not in " \t\n\r\v\f"` (or Pythonic `"".join(s.split())`).
</details>

### P10 — Convert to Uppercase and Lowercase `*`
- **Tags:** `Priority`, `B1 #7`
- **Prompt:** Return both `(UPPERCASE, lowercase)` forms of string `s`.
- **Sample I/O:** `"Hello World!" -> ("HELLO WORLD!", "hello world!")`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p10_to_upper_and_lower_pythonic(s):
    return s.upper(), s.lower()
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Manual ASCII shifts only `'A'–'Z'` / `'a'–'z'` and leaves digits/punctuation untouched. For Unicode accented letters, built-in `.upper()` / `.lower()` is required.
</details>

### P11 — Capital to Small Manually via ASCII `ord`/`chr` `*`
- **Tags:** `Priority`
- **Prompt:** Convert only uppercase ASCII letters (`'A'–'Z'`) to lowercase (`'a'–'z'`) manually without `.lower()`.
- **Sample I/O:** `"PyThOn 3.12!" -> "python 3.12!"` | `"HELLO" -> "hello"`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p11_upper_to_lower_ascii_manual(s):
    result = ""
    for ch in s:
        code = ord(ch)
        if 65 <= code <= 90:          # 'A'..'Z'
            result += chr(code + 32)  # 'a'..'z'
        else:
            result += ch
    return result
```

**Pythonic shortcut:**
```python
def p11_upper_to_lower_ascii_pythonic(s):
    return "".join(chr(ord(ch) + 32) if "A" <= ch <= "Z" else ch for ch in s)
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Memorize **`ord('A')=65`, `ord('Z')=90`, `ord('a')=97`, `ord('z')=122`, offset `+32`**. Never shift blindly without checking `65 <= code <= 90`, or spaces/digits get corrupted (`' ' -> '@'`).
</details>

### P12 — Capitalize First Letter
- **Tags:** `B1 #14`
- **Prompt:** Uppercase the first character and lowercase the rest (mirroring `str.capitalize()`).
- **Sample I/O:** `"hELLO world" -> "Hello world"` | `"" -> ""` | `" hello" -> " hello"`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p12_capitalize_first_pythonic(s):
    return s.capitalize()
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** If asked to capitalize the first letter of **every** word, use `.title()` (or track word starts manually). Leading spaces or digits stay unchanged at index 0.
</details>

---

## Module 4B — Strings Counts & Checks (`P13`–`P23`)

### P13 — Count Vowels `*`
- **Tags:** `Priority`, `B1 #1`
- **Prompt:** Count all vowels (`a, e, i, o, u`, case-insensitive) in string `s`.
- **Sample I/O:** `"Hello, World!" -> 3` | `"rhythm" -> 0` | `"AEIOUaeiou" -> 10`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p13_count_vowels_pythonic(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Include uppercase vowels (`A, E, I, O, U`); `y` is excluded unless specified.
</details>

### P14 — Count Consonants
- **Tags:** `B2 Str #1`
- **Prompt:** Count alphabetic consonants in string `s` (ignore vowels, digits, spaces, punctuation).
- **Sample I/O:** `"Hello, World!" -> 7` | `"AEIOU" -> 0` | `"123 !@#" -> 0`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p14_count_consonants_pythonic(s):
    return sum(1 for ch in s.lower() if ch.isascii() and ch.isalpha() and ch not in "aeiou")
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Classic trap: forgetting `is_alpha` counts spaces, digits, and punctuation as consonants!
</details>

### P15 — Count Words `*`
- **Tags:** `Priority`, `B1 #2`, `B2 Str #2`
- **Prompt:** Count the number of whitespace-separated words in string `s`.
- **Sample I/O:** `"  one   two\tthree\nfour  " -> 4` | `"" -> 0` | `"   \t\n " -> 0`

<details>
<summary>Show Answer</summary>

**Manual interview logic (state machine):**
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

**Pythonic shortcut:**
```python
def p15_count_words_pythonic(s):
    return len(s.split())
```

- **Complexity:** Time $O(n)$ | Space $O(1)$ manual ($O(n)$ for `s.split()`)
- **Edge-case note:** **Never** count `spaces + 1`! That breaks on empty strings, leading/trailing spaces, multiple spaces, and tabs/newlines.
</details>

### P16 — Count Characters
- **Tags:** `B1 #3`, `B2 Str #3`
- **Prompt:** Count characters in `s`, supporting both total length and excluding spaces.
- **Sample I/O:** `("a b c", True) -> 5` | `("a b c", False) -> 3`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p16_count_characters_manual(s, include_spaces=True):
    count = 0
    for ch in s:
        if include_spaces or ch != " ":
            count += 1
    return count
```

**Pythonic shortcut:**
```python
def p16_count_characters_pythonic(s, include_spaces=True):
    return len(s) if include_spaces else len(s.replace(" ", ""))
```

- **Complexity:** Time $O(n)$ | Space $O(1)$ manual
- **Edge-case note:** Always clarify whether spaces are included or excluded!
</details>

### P17 — Count Uppercase & Lowercase Letters
- **Tags:** `B1 #9`
- **Prompt:** Count uppercase and lowercase ASCII letters separately in `s`.
- **Sample I/O:** `"AbCdeF!" -> (3, 3)` | `"123!@#" -> (0, 0)`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p17_count_upper_lower_pythonic(s):
    return (
        sum(1 for ch in s if ch.isascii() and ch.isupper()),
        sum(1 for ch in s if ch.isascii() and ch.islower()),
    )
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Digits, spaces, and punctuation increment neither counter.
</details>

### P18 — Check If Character Exists in String
- **Tags:** `B1 #4`
- **Prompt:** Check whether single character `target` exists in string `s` without using `in`.
- **Sample I/O:** `("Python", "y") -> True` | `("Python", "p", ignore_case=True) -> True` | `("", "a") -> False`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p18_char_exists_pythonic(s, target, ignore_case=False):
    if len(target) != 1:
        raise ValueError("target must be a single character.")
    return (target.lower() in s.lower()) if ignore_case else (target in s)
```

- **Complexity:** Time $O(n)$ | Space $O(1)$
- **Edge-case note:** Validate `len(target) == 1` so multi-character strings fail loudly.
</details>

### P19 — Count Occurrence of Char / Substring
- **Tags:** `B1 #5`
- **Prompt:** Count occurrences of `sub` in `s` (non-overlapping by default, optional overlapping mode).
- **Sample I/O:** `("banana", "a") -> 3` | `("aaaa", "aa", False) -> 2` | `("aaaa", "aa", True) -> 3`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
import re
def p19_count_occurrence_pythonic(s, sub, overlapping=False):
    if not sub:
        raise ValueError("sub must be non-empty.")
    if not overlapping:
        return s.count(sub)
    return len(re.findall(f"(?={re.escape(sub)})", s))
```

- **Complexity:** Time $O(n \cdot m)$ manual | Space $O(1)$
- **Edge-case note:** Guard empty `sub` (`"".count` returns `len(s)+1` in Python!). Advancing by `m` matches `str.count()`.
</details>

### P20 — Replace a Word
- **Tags:** `B1 #8`, `B2 Str #4`
- **Prompt:** Replace whole-word occurrences of `old_word` with `new_word` while preserving punctuation and spacing.
- **Sample I/O:** `("cat scatter, cat!", "cat", "dog") -> "dog scatter, dog!"`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
import re
def p20_replace_word_pythonic(text, old_word, new_word):
    if not old_word:
        raise ValueError("old_word must be non-empty.")
    return re.sub(rf"\b{re.escape(old_word)}\b", lambda _: new_word, text)
```

- **Complexity:** Time $O(n \cdot m)$ | Space $O(n)$
- **Edge-case note:** Plain `text.replace("cat", "dog")` turns `"scatter"` into `"sdogter"`. Passing `lambda _: new_word` prevents `re.sub` from interpreting `\1` backreferences.
</details>

### P21 — Print Only Alphabets
- **Tags:** `B1 #13`
- **Prompt:** Extract and return only ASCII alphabetic characters from `s`.
- **Sample I/O:** `"Py3th0n_Rocks!" -> "PythnRocks"` | `"123!@#" -> ""`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
```python
def p21_only_alphabets_manual(s):
    result = ""
    for ch in s:
        if ("a" <= ch <= "z") or ("A" <= ch <= "Z"):
            result += ch
    return result
```

**Pythonic shortcut:**
```python
def p21_only_alphabets_pythonic(s):
    return "".join(ch for ch in s if ch.isascii() and ch.isalpha())
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** `"_"` counts as a word character in regex (`\w`) but is **not** an alphabet.
</details>

### P22 — Check Special Characters
- **Tags:** `B3 #16`
- **Prompt:** Determine whether `s` contains any special character (not letter, digit, or whitespace) and return `(found, special_chars)`.
- **Sample I/O:** `"a@b#c!" -> (True, "@#!")` | `"Hello 123\n" -> (False, "")`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p22_check_special_chars_pythonic(s):
    specials = "".join(ch for ch in s if not (ch.isalnum() or ch.isspace()))
    return (bool(specials), specials)
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Clarify whether spaces/newlines count as special characters (usually **no**).
</details>

### P23 — Longest Word in a Sentence
- **Tags:** `B1 #15`
- **Prompt:** Find the longest word in a sentence (strip outer punctuation; first longest wins ties).
- **Sample I/O:** `"Hello, extraordinary! world." -> "extraordinary"` | `"code java ruby" -> "code"` | `"!!! ..." -> ""`

<details>
<summary>Show Answer</summary>

**Manual interview logic:**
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

**Pythonic shortcut:**
```python
def p23_longest_word_pythonic(sentence):
    punct = ".,!?;:'\"()[]{}"
    words = [w.strip(punct) for w in sentence.split()]
    words = [w for w in words if w]
    return max(words, key=len, default="")
```

- **Complexity:** Time $O(n)$ | Space $O(n)$
- **Edge-case note:** Appending a sentinel `" "` flushes the last word cleanly without duplicating code. Strict `>` keeps the first word on ties.
</details>

---

## Done for Day 6?
Run the standalone practice check:
```bash
python3 "03_day6_practice.py"
```
Then spend **30 minutes** rewriting your 7 Day-6 Priority items cold: **`P02*`, `P07*`, `P09*`, `P10*`, `P11*`, `P13*`, `P15*`**.
