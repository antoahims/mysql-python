"""
Day 6 Standalone Practice Script — Python Programs P01-P23
===========================================================
Covers:
  - Module 1: Variables & Swapping (P01)
  - Module 2: Conditionals (P02*)
  - Module 3: Loops & Math (P03-P05)
  - Module 4: Strings (P06-P23)

Run directly:
    python3 "03_day6_practice.py"
"""

import math
import re
from typing import Any, List, Tuple, Union

Number = Union[int, float]


# =============================================================================
# MODULE 1 — VARIABLES & SWAPPING (P01)
# =============================================================================

def p01_swap_manual(a: Any, b: Any) -> Tuple[Any, Any]:
    """P01 [B3 #1] Swap 2 numbers using a temporary variable."""
    temp = a
    a = b
    b = temp
    return a, b


def p01_swap_arithmetic(a: Number, b: Number) -> Tuple[Number, Number]:
    """P01 [B3 #1] Swap 2 numeric values without a temp variable."""
    a = a + b
    b = a - b
    a = a - b
    return a, b


def p01_swap_pythonic(a: Any, b: Any) -> Tuple[Any, Any]:
    """P01 [B3 #1] Pythonic tuple unpacking swap."""
    a, b = b, a
    return a, b


# =============================================================================
# MODULE 2 — CONDITIONALS (P02)
# =============================================================================

def p02_greatest_of_three_manual(a: Number, b: Number, c: Number) -> Number:
    """P02 [Priority, B1 #16] Greatest of 3 numbers using if/elif/else (>= handles ties)."""
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


def p02_greatest_of_three_pythonic(a: Number, b: Number, c: Number) -> Number:
    """P02 [Priority, B1 #16] Pythonic max() shortcut."""
    return max(a, b, c)


# =============================================================================
# MODULE 3 — LOOPS & MATH (P03-P05)
# =============================================================================

def p03_is_prime_manual(n: int) -> bool:
    """P03 [B3 #2] Check if integer n is prime using trial division up to sqrt(n)."""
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


def p03_is_prime_pythonic(n: int) -> bool:
    """P03 [B3 #2] Pythonic generator check."""
    return n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))


def p04_factorial_loop_manual(n: int) -> int:
    """P04 [B3 #3] Factorial of non-negative integer n using an iterative loop."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def p04_factorial_pythonic(n: int) -> int:
    """P04 [B3 #3] Pythonic math.factorial() shortcut."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)


def p05_fibonacci_loop_manual(terms: int) -> List[int]:
    """P05 [B3 #4] Generate first `terms` Fibonacci numbers iteratively."""
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")
    series: List[int] = []
    a, b = 0, 1
    for _ in range(terms):
        series.append(a)
        nxt = a + b
        a = b
        b = nxt
    return series


def p05_fibonacci_loop_pythonic(terms: int) -> List[int]:
    """P05 [B3 #4] Concise tuple-unpacking Fibonacci loop."""
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")
    series: List[int] = []
    a, b = 0, 1
    for _ in range(terms):
        series.append(a)
        a, b = b, a + b
    return series


# =============================================================================
# MODULE 4 — STRINGS (P06-P23)
# =============================================================================

def p06_string_length_manual(s: str) -> int:
    """P06 [B3 #15] Length of a string without len()."""
    count = 0
    for _ in s:
        count += 1
    return count


def p06_string_length_pythonic(s: str) -> int:
    """P06 [B3 #15] Pythonic len() shortcut."""
    return len(s)


def p07_reverse_string_manual(s: str) -> str:
    """P07 [Priority, B3 #14] Reverse a string without slicing [::-1] or reversed()."""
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


def p07_reverse_string_pythonic(s: str) -> str:
    """P07 [Priority, B3 #14] Pythonic slicing shortcut."""
    return s[::-1]


def p08_is_palindrome_manual(s: str, ignore_case: bool = True, ignore_non_alnum: bool = False) -> bool:
    """P08 [B3 #13] Check whether a string is a palindrome using two pointers."""
    cleaned: List[str] = []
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
    left = 0
    right = cleaned_len - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def p08_is_palindrome_pythonic(s: str, ignore_case: bool = True, ignore_non_alnum: bool = False) -> bool:
    """P08 [B3 #13] Pythonic palindrome check with slicing."""
    t = "".join(ch for ch in s if ch.isalnum()) if ignore_non_alnum else s
    if ignore_case:
        t = t.lower()
    return t == t[::-1]


def p09_remove_spaces_manual(s: str) -> str:
    """P09 [Priority, B1 #6] Remove all space characters without .replace()."""
    result_chars: List[str] = []
    for ch in s:
        if ch != " ":
            result_chars.append(ch)
    out = ""
    for ch in result_chars:
        out += ch
    return out


def p09_remove_spaces_pythonic(s: str) -> str:
    """P09 [Priority, B1 #6] Pythonic .replace() shortcut."""
    return s.replace(" ", "")


def p10_to_upper_and_lower_manual(s: str) -> Tuple[str, str]:
    """P10 [Priority, B1 #7] Return (UPPERCASE, lowercase) manually via ASCII."""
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


def p10_to_upper_and_lower_pythonic(s: str) -> Tuple[str, str]:
    """P10 [Priority, B1 #7] Pythonic .upper() and .lower() shortcut."""
    return s.upper(), s.lower()


def p11_upper_to_lower_ascii_manual(s: str) -> str:
    """P11 [Priority] Convert ONLY capital A-Z to small a-z using ord()/chr() (+32)."""
    result = ""
    for ch in s:
        code = ord(ch)
        if 65 <= code <= 90:
            result += chr(code + 32)
        else:
            result += ch
    return result


def p11_upper_to_lower_ascii_pythonic(s: str) -> str:
    """P11 [Priority] Pythonic generator expression (still using ord/chr rule)."""
    return "".join(chr(ord(ch) + 32) if "A" <= ch <= "Z" else ch for ch in s)


def p12_capitalize_first_manual(s: str) -> str:
    """P12 [B1 #14] Capitalize the first character and lowercase the rest."""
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


def p12_capitalize_first_pythonic(s: str) -> str:
    """P12 [B1 #14] Pythonic .capitalize() shortcut."""
    return s.capitalize()


def p13_count_vowels_manual(s: str) -> int:
    """P13 [Priority, B1 #1] Count vowels (a, e, i, o, u), case-insensitive."""
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        for v in vowels:
            if ch == v:
                count += 1
                break
    return count


def p13_count_vowels_pythonic(s: str) -> int:
    """P13 [Priority, B1 #1] Pythonic generator sum() shortcut."""
    return sum(1 for ch in s.lower() if ch in "aeiou")


def p14_count_consonants_manual(s: str) -> int:
    """P14 [B2 Str #1] Count English alphabetic consonants."""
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


def p14_count_consonants_pythonic(s: str) -> int:
    """P14 [B2 Str #1] Pythonic generator sum() shortcut."""
    return sum(1 for ch in s.lower() if ch.isascii() and ch.isalpha() and ch not in "aeiou")


def p15_count_words_manual(s: str) -> int:
    """P15 [Priority, B1 #2, B2 Str #2] Count words using an in_word state machine."""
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


def p15_count_words_pythonic(s: str) -> int:
    """P15 [Priority, B1 #2, B2 Str #2] Pythonic len(s.split()) shortcut."""
    return len(s.split())


def p16_count_characters_manual(s: str, include_spaces: bool = True) -> int:
    """P16 [B1 #3, B2 Str #3] Count characters (with or without spaces)."""
    count = 0
    for ch in s:
        if include_spaces or ch != " ":
            count += 1
    return count


def p16_count_characters_pythonic(s: str, include_spaces: bool = True) -> int:
    """P16 [B1 #3, B2 Str #3] Pythonic character count shortcut."""
    return len(s) if include_spaces else len(s.replace(" ", ""))


def p17_count_upper_lower_manual(s: str) -> Tuple[int, int]:
    """P17 [B1 #9] Count (uppercase_letters, lowercase_letters) using ASCII ranges."""
    upper = 0
    lower = 0
    for ch in s:
        code = ord(ch)
        if 65 <= code <= 90:
            upper += 1
        elif 97 <= code <= 122:
            lower += 1
    return upper, lower


def p17_count_upper_lower_pythonic(s: str) -> Tuple[int, int]:
    """P17 [B1 #9] Pythonic generator counts."""
    return (
        sum(1 for ch in s if ch.isascii() and ch.isupper()),
        sum(1 for ch in s if ch.isascii() and ch.islower()),
    )


def p18_char_exists_manual(s: str, target: str, ignore_case: bool = False) -> bool:
    """P18 [B1 #4] Check whether character `target` exists in `s` without `in`."""
    if p06_string_length_manual(target) != 1:
        raise ValueError("target must be a single character.")
    t = chr(ord(target) + 32) if (ignore_case and "A" <= target <= "Z") else target
    for ch in s:
        c = chr(ord(ch) + 32) if (ignore_case and "A" <= ch <= "Z") else ch
        if c == t:
            return True
    return False


def p18_char_exists_pythonic(s: str, target: str, ignore_case: bool = False) -> bool:
    """P18 [B1 #4] Pythonic `in` membership check."""
    if len(target) != 1:
        raise ValueError("target must be a single character.")
    return (target.lower() in s.lower()) if ignore_case else (target in s)


def p19_count_occurrence_manual(s: str, sub: str, overlapping: bool = False) -> int:
    """P19 [B1 #5] Count occurrences of char/substring manually."""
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


def p19_count_occurrence_pythonic(s: str, sub: str, overlapping: bool = False) -> int:
    """P19 [B1 #5] Pythonic str.count() (or regex lookahead when overlapping=True)."""
    if not sub:
        raise ValueError("sub must be non-empty.")
    if not overlapping:
        return s.count(sub)
    return len(re.findall(f"(?={re.escape(sub)})", s))


def _is_word_char(ch: str) -> bool:
    return ("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9") or ch == "_"


def p20_replace_word_manual(text: str, old_word: str, new_word: str) -> str:
    """P20 [B1 #8, B2 Str #4] Replace whole-word occurrences manually."""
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


def p20_replace_word_pythonic(text: str, old_word: str, new_word: str) -> str:
    """P20 [B1 #8, B2 Str #4] Pythonic regex word-boundary replacement."""
    if not old_word:
        raise ValueError("old_word must be non-empty.")
    return re.sub(rf"\b{re.escape(old_word)}\b", lambda _: new_word, text)


def p21_only_alphabets_manual(s: str) -> str:
    """P21 [B1 #13] Keep only ASCII alphabetic characters (A-Z, a-z)."""
    result = ""
    for ch in s:
        if ("a" <= ch <= "z") or ("A" <= ch <= "Z"):
            result += ch
    return result


def p21_only_alphabets_pythonic(s: str) -> str:
    """P21 [B1 #13] Pythonic str.isalpha() filter."""
    return "".join(ch for ch in s if ch.isascii() and ch.isalpha())


def p22_check_special_chars_manual(s: str) -> Tuple[bool, str]:
    """P22 [B3 #16] Check for special characters (not letter, digit, or whitespace)."""
    specials = ""
    for ch in s:
        is_alpha = ("a" <= ch <= "z") or ("A" <= ch <= "Z")
        is_digit = "0" <= ch <= "9"
        is_ws = ch in (" ", "\t", "\n", "\r", "\v", "\f")
        if not (is_alpha or is_digit or is_ws):
            specials += ch
    return (p06_string_length_manual(specials) > 0, specials)


def p22_check_special_chars_pythonic(s: str) -> Tuple[bool, str]:
    """P22 [B3 #16] Pythonic special-character detection."""
    specials = "".join(ch for ch in s if not (ch.isalnum() or ch.isspace()))
    return (bool(specials), specials)


def p23_longest_word_manual(sentence: str) -> str:
    """P23 [B1 #15] Return the longest word (strips outer punctuation; first wins ties)."""
    punct = ".,!?;:'\"()[]{}"
    best = ""
    best_len = 0
    current = ""
    for ch in sentence + " ":
        is_ws = ch in (" ", "\t", "\n", "\r", "\v", "\f")
        if is_ws:
            if current != "":
                start = 0
                end = p06_string_length_manual(current) - 1
                while start <= end and current[start] in punct:
                    start += 1
                while end >= start and current[end] in punct:
                    end -= 1
                word = ""
                for k in range(start, end + 1):
                    word += current[k]
                wlen = p06_string_length_manual(word)
                if wlen > best_len:
                    best = word
                    best_len = wlen
                current = ""
        else:
            current += ch
    return best


def p23_longest_word_pythonic(sentence: str) -> str:
    """P23 [B1 #15] Pythonic max(words, key=len) shortcut."""
    punct = ".,!?;:'\"()[]{}"
    words = [w.strip(punct) for w in sentence.split()]
    words = [w for w in words if w]
    return max(words, key=len, default="")


# =============================================================================
# SELF-TEST SUITE (DAY 6: P01-P23)
# =============================================================================

def _expect_value_error(fn, *args, **kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError(f"Expected ValueError from {fn.__name__}{args}")


def run_day6_tests() -> int:
    passed = 0

    def check(label: str, cond: bool) -> None:
        nonlocal passed
        assert cond, f"FAILED: {label}"
        passed += 1

    # P01
    check("P01 normal", p01_swap_manual(3, 7) == (7, 3) == p01_swap_arithmetic(3, 7) == p01_swap_pythonic(3, 7))
    check("P01 negatives", p01_swap_manual(-5, 10) == (10, -5) == p01_swap_arithmetic(-5, 10))
    check("P01 same", p01_swap_manual(4, 4) == (4, 4) == p01_swap_pythonic(4, 4))

    # P02
    check("P02 normal", p02_greatest_of_three_manual(10, 25, 15) == 25 == p02_greatest_of_three_pythonic(10, 25, 15))
    check("P02 ties", p02_greatest_of_three_manual(7, 7, 3) == 7 == p02_greatest_of_three_pythonic(7, 7, 3))
    check("P02 negatives", p02_greatest_of_three_manual(-10, -2, -5) == -2 == p02_greatest_of_three_pythonic(-10, -2, -5))

    # P03
    for num, expected in [(-7, False), (0, False), (1, False), (2, True), (3, True), (4, False), (9, False), (29, True), (97, True)]:
        check(f"P03 n={num}", p03_is_prime_manual(num) == expected == p03_is_prime_pythonic(num))

    # P04
    for num, expected in [(0, 1), (1, 1), (5, 120), (7, 5040)]:
        check(f"P04 n={num}", p04_factorial_loop_manual(num) == expected == p04_factorial_pythonic(num))
    _expect_value_error(p04_factorial_loop_manual, -1)
    passed += 1

    # P05
    check("P05 0", p05_fibonacci_loop_manual(0) == [] == p05_fibonacci_loop_pythonic(0))
    check("P05 1", p05_fibonacci_loop_manual(1) == [0] == p05_fibonacci_loop_pythonic(1))
    check("P05 7", p05_fibonacci_loop_manual(7) == [0, 1, 1, 2, 3, 5, 8] == p05_fibonacci_loop_pythonic(7))
    _expect_value_error(p05_fibonacci_loop_manual, -3)
    passed += 1

    # P06
    for s in ["", "a", "hello world", "Py@2026!"]:
        check(f"P06 {s!r}", p06_string_length_manual(s) == len(s) == p06_string_length_pythonic(s))

    # P07
    for s in ["", "x", "Python", "a b!c"]:
        check(f"P07 {s!r}", p07_reverse_string_manual(s) == s[::-1] == p07_reverse_string_pythonic(s))

    # P08
    check("P08 empty", p08_is_palindrome_manual("") is True and p08_is_palindrome_pythonic("") is True)
    check("P08 mixed case", p08_is_palindrome_manual("Madam") is True == p08_is_palindrome_pythonic("Madam"))
    check("P08 case sensitive", p08_is_palindrome_manual("Madam", ignore_case=False) is False)
    check("P08 phrase punct", p08_is_palindrome_manual("A man, a plan, a canal: Panama!", ignore_non_alnum=True) is True == p08_is_palindrome_pythonic("A man, a plan, a canal: Panama!", ignore_non_alnum=True))
    check("P08 non-pal", p08_is_palindrome_manual("hello") is False)

    # P09
    for s in ["", "   ", "hello world", " a  b c "]:
        check(f"P09 {s!r}", p09_remove_spaces_manual(s) == p09_remove_spaces_pythonic(s))

    # P10
    for s in ["", "Hello World!", "123_AbC"]:
        check(f"P10 {s!r}", p10_to_upper_and_lower_manual(s) == p10_to_upper_and_lower_pythonic(s))

    # P11
    for s, exp in [("", ""), ("HELLO", "hello"), ("PyThOn 3.12!", "python 3.12!")]:
        check(f"P11 {s!r}", p11_upper_to_lower_ascii_manual(s) == exp == p11_upper_to_lower_ascii_pythonic(s))

    # P12
    for s in ["", "a", "hELLO world", "123abc", " hello"]:
        check(f"P12 {s!r}", p12_capitalize_first_manual(s) == s.capitalize() == p12_capitalize_first_pythonic(s))

    # P13
    for s, exp in [("", 0), ("rhythm", 0), ("AEIOUaeiou", 10), ("Hello, World!", 3)]:
        check(f"P13 {s!r}", p13_count_vowels_manual(s) == exp == p13_count_vowels_pythonic(s))

    # P14
    for s, exp in [("", 0), ("AEIOU", 0), ("Hello, World!", 7), ("123 !@#", 0)]:
        check(f"P14 {s!r}", p14_count_consonants_manual(s) == exp == p14_count_consonants_pythonic(s))

    # P15
    for s, exp in [("", 0), ("   \t\n ", 0), ("Python", 1), ("  hi   there  ", 2), ("  one   two\tthree\nfour  ", 4)]:
        check(f"P15 {s!r}", p15_count_words_manual(s) == exp == p15_count_words_pythonic(s))

    # P16
    check("P16 with spaces", p16_count_characters_manual("a b c", True) == 5 == p16_count_characters_pythonic("a b c", True))
    check("P16 no spaces", p16_count_characters_manual("a b c", False) == 3 == p16_count_characters_pythonic("a b c", False))

    # P17
    for s, exp in [("", (0, 0)), ("123!@#", (0, 0)), ("AbCdeF!", (3, 3))]:
        check(f"P17 {s!r}", p17_count_upper_lower_manual(s) == exp == p17_count_upper_lower_pythonic(s))

    # P18
    check("P18 found", p18_char_exists_manual("Python", "y") is True == p18_char_exists_pythonic("Python", "y"))
    check("P18 ci", p18_char_exists_manual("Python", "p", ignore_case=True) is True == p18_char_exists_pythonic("Python", "p", ignore_case=True))
    check("P18 missing", p18_char_exists_manual("Python", "z") is False)
    _expect_value_error(p18_char_exists_manual, "abc", "ab")
    passed += 1

    # P19
    check("P19 char", p19_count_occurrence_manual("banana", "a") == 3 == p19_count_occurrence_pythonic("banana", "a"))
    check("P19 non-overlap", p19_count_occurrence_manual("aaaa", "aa", False) == 2 == p19_count_occurrence_pythonic("aaaa", "aa", False))
    check("P19 overlap", p19_count_occurrence_manual("aaaa", "aa", True) == 3 == p19_count_occurrence_pythonic("aaaa", "aa", True))
    _expect_value_error(p19_count_occurrence_manual, "abc", "")
    passed += 1

    # P20
    check("P20 whole word", p20_replace_word_manual("cat scatter, cat!", "cat", "dog") == "dog scatter, dog!" == p20_replace_word_pythonic("cat scatter, cat!", "cat", "dog"))
    check("P20 backslash", p20_replace_word_manual("a b", "a", r"\1") == r"\1 b" == p20_replace_word_pythonic("a b", "a", r"\1"))
    _expect_value_error(p20_replace_word_manual, "hi", "", "x")
    passed += 1

    # P21
    for s, exp in [("", ""), ("123!@#", ""), ("Py3th0n_Rocks!", "PythnRocks")]:
        check(f"P21 {s!r}", p21_only_alphabets_manual(s) == exp == p21_only_alphabets_pythonic(s))

    # P22
    check("P22 none", p22_check_special_chars_manual("Hello 123\n") == (False, "") == p22_check_special_chars_pythonic("Hello 123\n"))
    check("P22 found", p22_check_special_chars_manual("a@b#c!") == (True, "@#!") == p22_check_special_chars_pythonic("a@b#c!"))

    # P23
    check("P23 empty", p23_longest_word_manual("") == "" == p23_longest_word_pythonic(""))
    check("P23 punct", p23_longest_word_manual("Hello, extraordinary! world.") == "extraordinary" == p23_longest_word_pythonic("Hello, extraordinary! world."))
    check("P23 tie", p23_longest_word_manual("code java ruby") == "code" == p23_longest_word_pythonic("code java ruby"))
    check("P23 only punct", p23_longest_word_manual("!!! ...") == "")

    return passed


if __name__ == "__main__":
    total = run_day6_tests()
    print(f"DAY 6 COMPLETE (P01-P23) — {total} assertions passed, 0 failures.")
