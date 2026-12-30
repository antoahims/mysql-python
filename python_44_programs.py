"""
Python 44 Interview Programs (P01-P44) — Official Curriculum Order
==================================================================
Covers:
  - Module 1: Variables & Swapping (P01)
  - Module 2: Conditionals (P02)
  - Module 3: Loops & Math (P03-P05)
  - Module 4: Strings (P06-P23)
  - Module 5: Lists (P24-P36)
  - Module 6: Dicts & Sets (P37-P39)
  - Module 7: Functions & Recursion (P40-P44)

Every program includes:
  1. Manual interview logic (no restricted shortcuts like sum(), .sort(), [::-1], len() where restricted)
  2. Pythonic shortcut (idiomatic production Python)

Run directly to execute the self-test suite:
    python3 python_44_programs.py
"""

from collections import Counter
from functools import lru_cache
import math
import re
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple, Union

Number = Union[int, float]


# =============================================================================
# MODULE 1 — VARIABLES & SWAPPING (P01)
# =============================================================================

def p01_swap_manual(a: Any, b: Any) -> Tuple[Any, Any]:
    """P01 [B3 #1] Swap 2 numbers using a temporary variable (works for any type)."""
    temp = a
    a = b
    b = temp
    return a, b


def p01_swap_arithmetic(a: Number, b: Number) -> Tuple[Number, Number]:
    """P01 [B3 #1] Swap 2 numeric values without a temp variable (arithmetic method)."""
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
    """P03 [B3 #2] Pythonic any() generator check."""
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
    for ch in s:
        if ignore_non_alnum and not (
            ("a" <= ch <= "z") or ("A" <= ch <= "Z") or ("0" <= ch <= "9")
        ):
            continue
        if ignore_case and "A" <= ch <= "Z":
            ch = chr(ord(ch) + 32)
        cleaned.append(ch)
    left = 0
    right = p24_list_length_manual(cleaned) - 1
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
        if 65 <= code <= 90:  # 'A' (65) .. 'Z' (90)
            result += chr(code + 32)  # 'a' (97) .. 'z' (122)
        else:
            result += ch
    return result


def p11_upper_to_lower_ascii_pythonic(s: str) -> str:
    """P11 [Priority] Pythonic generator expression (still using ord/chr rule)."""
    return "".join(chr(ord(ch) + 32) if "A" <= ch <= "Z" else ch for ch in s)


def p12_capitalize_first_manual(s: str) -> str:
    """P12 [B1 #14] Capitalize the first character and lowercase the rest (mirrors str.capitalize())."""
    if p06_string_length_manual(s) == 0:
        return ""
    result = ""
    index = 0
    for ch in s:
        code = ord(ch)
        if index == 0:
            if 97 <= code <= 122:
                result += chr(code - 32)
            else:
                result += ch
        else:
            if 65 <= code <= 90:
                result += chr(code + 32)
            else:
                result += ch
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
    """P14 [B2 Str #1] Count English alphabetic consonants (ignores vowels, digits, spaces, punctuation)."""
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
    """P15 [Priority, B1 #2, B2 Str #2] Count words using an in_word state machine (handles extra whitespace)."""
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
    """P19 [B1 #5] Count occurrences of char/substring manually (non-overlapping by default)."""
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
    """P20 [B1 #8, B2 Str #4] Replace whole-word occurrences manually (preserves punctuation/spacing)."""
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
    """P22 [B3 #16] Check for special characters (not letter, digit, or whitespace). Returns (found, chars)."""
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
    """P23 [B1 #15] Return the longest word (strips outer punctuation; first word wins ties)."""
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
# MODULE 5 — LISTS (P24-P36)
# =============================================================================

def p24_list_length_manual(items: Sequence[Any]) -> int:
    """P24 [B3 #7] Length of a list without len()."""
    count = 0
    for _ in items:
        count += 1
    return count


def p24_list_length_pythonic(items: Sequence[Any]) -> int:
    """P24 [B3 #7] Pythonic len() shortcut."""
    return len(items)


def p25_sum_and_product_manual(nums: Sequence[Number]) -> Tuple[Number, Number]:
    """P25 [Priority, B3 #5, B3 #11] Sum without sum() and multiply all elements (empty -> (0, 1))."""
    total_sum: Number = 0
    total_prod: Number = 1
    for x in nums:
        total_sum += x
        total_prod *= x
    return total_sum, total_prod


def p25_sum_and_product_pythonic(nums: Sequence[Number]) -> Tuple[Number, Number]:
    """P25 [Priority, B3 #5, B3 #11] Pythonic sum() and math.prod() shortcuts."""
    return sum(nums), math.prod(nums)


def p26_average_manual(nums: Sequence[Number]) -> Optional[float]:
    """P26 [B1 #18] Average without sum() or len() (returns None for empty list)."""
    total: Number = 0
    count = 0
    for x in nums:
        total += x
        count += 1
    if count == 0:
        return None
    return total / count


def p26_average_pythonic(nums: Sequence[Number]) -> Optional[float]:
    """P26 [B1 #18] Pythonic sum(nums) / len(nums) shortcut."""
    return (sum(nums) / len(nums)) if nums else None


def p27_min_and_max_manual(nums: Sequence[Number]) -> Optional[Tuple[Number, Number]]:
    """P27 [B1 #17, B2 List #6, B3 #6, B3 #12] Single-pass min & max without min()/max()."""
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


def p27_min_and_max_pythonic(nums: Sequence[Number]) -> Optional[Tuple[Number, Number]]:
    """P27 [B1 #17, B2 List #6, B3 #6, B3 #12] Pythonic min()/max() shortcuts."""
    return (min(nums), max(nums)) if nums else None


def p28_second_largest_manual(nums: Sequence[Number]) -> Optional[Number]:
    """P28 [B1 #17] Distinct second largest element in one O(n) pass (None if <2 distinct values)."""
    largest: Optional[Number] = None
    second: Optional[Number] = None
    for x in nums:
        if largest is None or x > largest:
            if largest is not None and x != largest:
                second = largest
            largest = x
        elif x != largest and (second is None or x > second):
            second = x
    return second


def p28_second_largest_pythonic(nums: Sequence[Number]) -> Optional[Number]:
    """P28 [B1 #17] Pythonic sorted(set(nums)) shortcut."""
    unique_sorted = sorted(set(nums), reverse=True)
    return unique_sorted[1] if len(unique_sorted) >= 2 else None


def p29_swap_first_last_manual(items: Sequence[Any]) -> List[Any]:
    """P29 [B3 #8] Swap first and last elements (non-mutating copy)."""
    out: List[Any] = []
    for x in items:
        out.append(x)
    n = p24_list_length_manual(out)
    if n >= 2:
        temp = out[0]
        out[0] = out[n - 1]
        out[n - 1] = temp
    return out


def p29_swap_first_last_pythonic(items: Sequence[Any]) -> List[Any]:
    """P29 [B3 #8] Pythonic tuple-unpacking swap on a copy."""
    out = list(items)
    if len(out) >= 2:
        out[0], out[-1] = out[-1], out[0]
    return out


def p30_reverse_list_manual(items: Sequence[Any]) -> List[Any]:
    """P30 [B2 List #7, B3 #9] Reverse a list with two pointers (no [::-1] or .reverse())."""
    out: List[Any] = []
    for x in items:
        out.append(x)
    left = 0
    right = p24_list_length_manual(out) - 1
    while left < right:
        out[left], out[right] = out[right], out[left]
        left += 1
        right -= 1
    return out


def p30_reverse_list_pythonic(items: Sequence[Any]) -> List[Any]:
    """P30 [B2 List #7, B3 #9] Pythonic slicing shortcut."""
    return list(items)[::-1]


def p31_sort_asc_desc_manual(nums: Sequence[Number]) -> Tuple[List[Number], List[Number]]:
    """P31 [Priority, B2 List #1] Bubble sort (with early exit) returning (asc, desc) without .sort()/sorted()."""
    asc: List[Number] = []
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


def p31_sort_asc_desc_pythonic(nums: Sequence[Number]) -> Tuple[List[Number], List[Number]]:
    """P31 [Priority, B2 List #1] Pythonic sorted() shortcut."""
    return sorted(nums), sorted(nums, reverse=True)


def p32_merge_two_lists_manual(list_a: Sequence[Any], list_b: Sequence[Any]) -> List[Any]:
    """P32 [B2 List #2] Merge two lists manually without + or .extend()."""
    merged: List[Any] = []
    for x in list_a:
        merged.append(x)
    for y in list_b:
        merged.append(y)
    return merged


def p32_merge_two_lists_pythonic(list_a: Sequence[Any], list_b: Sequence[Any]) -> List[Any]:
    """P32 [B2 List #2] Pythonic list concatenation / unpacking."""
    return [*list_a, *list_b]


def p33_count_even_odd_manual(nums: Sequence[int]) -> Tuple[int, int]:
    """P33 [B2 List #5] Count (even, odd) integers (handles 0 and negatives)."""
    even = 0
    odd = 0
    for x in nums:
        if x % 2 == 0:
            even += 1
        else:
            odd += 1
    return even, odd


def p33_count_even_odd_pythonic(nums: Sequence[int]) -> Tuple[int, int]:
    """P33 [B2 List #5] Pythonic generator count."""
    even = sum(1 for x in nums if x % 2 == 0)
    return even, len(nums) - even


def p34_count_occurrences_manual(items: Sequence[Any], target: Any) -> int:
    """P34 [B3 #10] Count occurrences of `target` in list without .count()."""
    count = 0
    for x in items:
        if x == target:
            count += 1
    return count


def p34_count_occurrences_pythonic(items: Sequence[Any], target: Any) -> int:
    """P34 [B3 #10] Pythonic list.count() shortcut."""
    return list(items).count(target)


def p35_missing_number_manual(nums: Sequence[int], n: Optional[int] = None) -> int:
    """
    P35 [B2 List #4] Find single missing number in 1..n using Gauss sum formula.
    If `n` is omitted, assumes exactly one number is missing so n = count(nums) + 1.
    """
    count = p24_list_length_manual(nums)
    expected_n = (count + 1) if n is None else n
    expected_sum = expected_n * (expected_n + 1) // 2
    actual_sum = 0
    for x in nums:
        actual_sum += x
    return expected_sum - actual_sum


def p35_missing_number_pythonic(nums: Sequence[int], n: Optional[int] = None) -> int:
    """P35 [B2 List #4] Pythonic Gauss sum shortcut."""
    expected_n = (len(nums) + 1) if n is None else n
    return expected_n * (expected_n + 1) // 2 - sum(nums)


def p36_remove_duplicates_manual(items: Sequence[Any]) -> List[Any]:
    """P36 [B1 #10] Remove duplicates preserving first-seen order (O(n) for hashable items)."""
    seen: Dict[Any, bool] = {}
    unique: List[Any] = []
    for x in items:
        if x not in seen:
            seen[x] = True
            unique.append(x)
    return unique


def p36_remove_duplicates_pythonic(items: Sequence[Any]) -> List[Any]:
    """P36 [B1 #10] Pythonic dict.fromkeys() order-preserving deduplication."""
    return list(dict.fromkeys(items))


# =============================================================================
# MODULE 6 — DICTS & SETS (P37-P39)
# =============================================================================

def p37_char_frequency_manual(s: str) -> Dict[str, Any]:
    """
    P37 [B1 #12, B2 Str #5] Character frequency, repeated, and non-repeated chars
    (preserves first-appearance order; no Counter).
    """
    freq: Dict[str, int] = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    repeated: List[str] = []
    non_repeated: List[str] = []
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


def p37_char_frequency_pythonic(s: str) -> Dict[str, Any]:
    """P37 [B1 #12, B2 Str #5] Pythonic collections.Counter shortcut."""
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


def p38_is_anagram_manual(a: str, b: str, ignore_spaces: bool = True, ignore_case: bool = True) -> bool:
    """P38 [B1 #11] Check whether two strings are anagrams using a frequency dict (O(n))."""
    counts: Dict[str, int] = {}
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


def p38_is_anagram_pythonic(a: str, b: str, ignore_spaces: bool = True, ignore_case: bool = True) -> bool:
    """P38 [B1 #11] Pythonic Counter comparison."""
    ca = a.replace(" ", "") if ignore_spaces else a
    cb = b.replace(" ", "") if ignore_spaces else b
    if ignore_case:
        ca, cb = ca.lower(), cb.lower()
    return Counter(ca) == Counter(cb)


def p39_common_elements_manual(a: Iterable[Any], b: Iterable[Any]) -> List[Any]:
    """P39 [B2 List #3] Common unique elements between two lists or strings (preserves order of `a`)."""
    b_map: Dict[Any, bool] = {}
    for item in b:
        b_map[item] = True
    seen: Dict[Any, bool] = {}
    common: List[Any] = []
    for item in a:
        if item in b_map and item not in seen:
            seen[item] = True
            common.append(item)
    return common


def p39_common_elements_pythonic(a: Iterable[Any], b: Iterable[Any]) -> List[Any]:
    """P39 [B2 List #3] Pythonic set lookup preserving first-seen order."""
    b_set = set(b)
    return list(dict.fromkeys(item for item in a if item in b_set))


# =============================================================================
# MODULE 7 — FUNCTIONS & RECURSION (P40-P44)
# =============================================================================

def p40_square_manual(n: Number) -> Number:
    """P40 [B2 Fn #1] Return square of a number using multiplication."""
    return n * n


def p40_square_pythonic(n: Number) -> Number:
    """P40 [B2 Fn #1] Return square using exponentiation operator."""
    return n ** 2


def p41_is_prime_fn_manual(n: int) -> bool:
    """P41 [B2 Fn #2] Reusable prime-checking function (delegates to P03 O(sqrt(n)) logic)."""
    return p03_is_prime_manual(n)


def p41_is_prime_fn_pythonic(n: int) -> bool:
    """P41 [B2 Fn #2] Pythonic prime-checking function."""
    return p03_is_prime_pythonic(n)


def p42_factorial_recursive_manual(n: int) -> int:
    """P42 [B2 Fn #3] Recursive factorial with explicit base case and negative guard."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1
    return n * p42_factorial_recursive_manual(n - 1)


def p42_factorial_recursive_pythonic(n: int) -> int:
    """P42 [B2 Fn #3] Pythonic math.factorial() shortcut (avoids recursion limit)."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)


def p43_fibonacci_recursive_manual(n: int) -> int:
    """P43 [B2 Fn #4] Return the n-th Fibonacci number (0-indexed: F(0)=0, F(1)=1) via pure recursion."""
    if n < 0:
        raise ValueError("Index cannot be negative.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return p43_fibonacci_recursive_manual(n - 1) + p43_fibonacci_recursive_manual(n - 2)


@lru_cache(maxsize=None)
def p43_fibonacci_recursive_pythonic(n: int) -> int:
    """P43 [B2 Fn #4] Memoized recursive Fibonacci (O(n) time instead of O(2^n))."""
    if n < 0:
        raise ValueError("Index cannot be negative.")
    return n if n <= 1 else p43_fibonacci_recursive_pythonic(n - 1) + p43_fibonacci_recursive_pythonic(n - 2)


def p43_fibonacci_series_recursive(terms: int) -> List[int]:
    """P43 [B2 Fn #4] Helper returning the first `terms` Fibonacci numbers using recursive fn."""
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")
    return [p43_fibonacci_recursive_pythonic(i) for i in range(terms)]


def p44_count_vowels_fn_manual(s: str) -> int:
    """P44 [B2 Fn #5] Reusable count-vowels function (manual loop)."""
    return p13_count_vowels_manual(s)


def p44_count_vowels_fn_pythonic(s: str) -> int:
    """P44 [B2 Fn #5] Pythonic reusable count-vowels function."""
    return p13_count_vowels_pythonic(s)


# =============================================================================
# SELF-TEST SUITE (NORMAL + EDGE CASES FOR ALL 44 PROGRAMS)
# =============================================================================

def _expect_value_error(fn, *args, **kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError(f"Expected ValueError from {fn.__name__}{args}")


def run_all_tests() -> int:
    passed = 0

    def check(label: str, cond: bool) -> None:
        nonlocal passed
        assert cond, f"FAILED: {label}"
        passed += 1

    # P01 Swap 2 numbers
    check("P01 normal", p01_swap_manual(3, 7) == (7, 3) == p01_swap_arithmetic(3, 7) == p01_swap_pythonic(3, 7))
    check("P01 negatives", p01_swap_manual(-5, 10) == (10, -5) == p01_swap_arithmetic(-5, 10))
    check("P01 same", p01_swap_manual(4, 4) == (4, 4) == p01_swap_pythonic(4, 4))
    check("P01 zero", p01_swap_arithmetic(0, -9) == (-9, 0) == p01_swap_pythonic(0, -9))

    # P02 Greatest of 3
    check("P02 normal", p02_greatest_of_three_manual(10, 25, 15) == 25 == p02_greatest_of_three_pythonic(10, 25, 15))
    check("P02 ties", p02_greatest_of_three_manual(7, 7, 3) == 7 == p02_greatest_of_three_pythonic(7, 7, 3))
    check("P02 all equal", p02_greatest_of_three_manual(5, 5, 5) == 5)
    check("P02 negatives", p02_greatest_of_three_manual(-10, -2, -5) == -2 == p02_greatest_of_three_pythonic(-10, -2, -5))

    # P03 Prime check
    for num, expected in [(-7, False), (0, False), (1, False), (2, True), (3, True), (4, False), (9, False), (29, True), (97, True), (100, False)]:
        check(f"P03 n={num}", p03_is_prime_manual(num) == expected == p03_is_prime_pythonic(num))

    # P04 Factorial loop
    for num, expected in [(0, 1), (1, 1), (5, 120), (7, 5040)]:
        check(f"P04 n={num}", p04_factorial_loop_manual(num) == expected == p04_factorial_pythonic(num))
    _expect_value_error(p04_factorial_loop_manual, -1)
    _expect_value_error(p04_factorial_pythonic, -1)
    passed += 1

    # P05 Fibonacci loop
    check("P05 0 terms", p05_fibonacci_loop_manual(0) == [] == p05_fibonacci_loop_pythonic(0))
    check("P05 1 term", p05_fibonacci_loop_manual(1) == [0] == p05_fibonacci_loop_pythonic(1))
    check("P05 7 terms", p05_fibonacci_loop_manual(7) == [0, 1, 1, 2, 3, 5, 8] == p05_fibonacci_loop_pythonic(7))
    _expect_value_error(p05_fibonacci_loop_manual, -3)
    passed += 1

    # P06 String length
    for s in ["", "a", "hello world", "Py@2026!"]:
        check(f"P06 {s!r}", p06_string_length_manual(s) == len(s) == p06_string_length_pythonic(s))

    # P07 Reverse string
    for s in ["", "x", "Python", "a b!c"]:
        check(f"P07 {s!r}", p07_reverse_string_manual(s) == s[::-1] == p07_reverse_string_pythonic(s))

    # P08 Palindrome
    check("P08 empty", p08_is_palindrome_manual("") is True and p08_is_palindrome_pythonic("") is True)
    check("P08 single", p08_is_palindrome_manual("Z") is True)
    check("P08 mixed case", p08_is_palindrome_manual("Madam") is True == p08_is_palindrome_pythonic("Madam"))
    check("P08 case sensitive", p08_is_palindrome_manual("Madam", ignore_case=False) is False)
    check("P08 phrase punct", p08_is_palindrome_manual("A man, a plan, a canal: Panama!", ignore_non_alnum=True) is True == p08_is_palindrome_pythonic("A man, a plan, a canal: Panama!", ignore_non_alnum=True))
    check("P08 non-pal", p08_is_palindrome_manual("hello") is False == p08_is_palindrome_pythonic("hello"))

    # P09 Remove spaces
    for s in ["", "   ", "hello world", " a  b c "]:
        check(f"P09 {s!r}", p09_remove_spaces_manual(s) == p09_remove_spaces_pythonic(s))

    # P10 Upper & lower
    for s in ["", "Hello World!", "123_AbC"]:
        check(f"P10 {s!r}", p10_to_upper_and_lower_manual(s) == p10_to_upper_and_lower_pythonic(s))

    # P11 Capital to small via ASCII ord/chr
    for s, exp in [("", ""), ("HELLO", "hello"), ("PyThOn 3.12!", "python 3.12!"), ("already lower", "already lower")]:
        check(f"P11 {s!r}", p11_upper_to_lower_ascii_manual(s) == exp == p11_upper_to_lower_ascii_pythonic(s))

    # P12 Capitalize first letter
    for s in ["", "a", "hELLO world", "123abc", " hello"]:
        check(f"P12 {s!r}", p12_capitalize_first_manual(s) == s.capitalize() == p12_capitalize_first_pythonic(s))

    # P13 Count vowels
    for s, exp in [("", 0), ("rhythm", 0), ("AEIOUaeiou", 10), ("Hello, World!", 3)]:
        check(f"P13 {s!r}", p13_count_vowels_manual(s) == exp == p13_count_vowels_pythonic(s))

    # P14 Count consonants
    for s, exp in [("", 0), ("AEIOU", 0), ("Hello, World!", 7), ("123 !@#", 0)]:
        check(f"P14 {s!r}", p14_count_consonants_manual(s) == exp == p14_count_consonants_pythonic(s))

    # P15 Count words
    for s, exp in [("", 0), ("   \t\n ", 0), ("Python", 1), ("  one   two\tthree\nfour  ", 4)]:
        check(f"P15 {s!r}", p15_count_words_manual(s) == exp == p15_count_words_pythonic(s))

    # P16 Count characters
    check("P16 empty", p16_count_characters_manual("") == 0 == p16_count_characters_pythonic(""))
    check("P16 with spaces", p16_count_characters_manual("a b c", True) == 5 == p16_count_characters_pythonic("a b c", True))
    check("P16 no spaces", p16_count_characters_manual("a b c", False) == 3 == p16_count_characters_pythonic("a b c", False))

    # P17 Count upper & lower
    for s, exp in [("", (0, 0)), ("123!@#", (0, 0)), ("AbCdeF!", (3, 3))]:
        check(f"P17 {s!r}", p17_count_upper_lower_manual(s) == exp == p17_count_upper_lower_pythonic(s))

    # P18 Char exists
    check("P18 empty", p18_char_exists_manual("", "a") is False == p18_char_exists_pythonic("", "a"))
    check("P18 found exact", p18_char_exists_manual("Python", "y") is True == p18_char_exists_pythonic("Python", "y"))
    check("P18 case insensitive", p18_char_exists_manual("Python", "p", ignore_case=True) is True == p18_char_exists_pythonic("Python", "p", ignore_case=True))
    check("P18 missing", p18_char_exists_manual("Python", "z") is False)
    _expect_value_error(p18_char_exists_manual, "abc", "ab")
    passed += 1

    # P19 Count occurrence of char/substring
    check("P19 char", p19_count_occurrence_manual("banana", "a") == 3 == p19_count_occurrence_pythonic("banana", "a"))
    check("P19 non-overlap", p19_count_occurrence_manual("aaaa", "aa", False) == 2 == p19_count_occurrence_pythonic("aaaa", "aa", False))
    check("P19 overlap", p19_count_occurrence_manual("aaaa", "aa", True) == 3 == p19_count_occurrence_pythonic("aaaa", "aa", True))
    check("P19 empty str", p19_count_occurrence_manual("", "a") == 0)
    _expect_value_error(p19_count_occurrence_manual, "abc", "")
    passed += 1

    # P20 Replace word
    check("P20 whole word", p20_replace_word_manual("cat scatter, cat!", "cat", "dog") == "dog scatter, dog!" == p20_replace_word_pythonic("cat scatter, cat!", "cat", "dog"))
    check("P20 empty text", p20_replace_word_manual("", "cat", "dog") == "")
    check("P20 backslash safe", p20_replace_word_manual("a b", "a", r"\1") == r"\1 b" == p20_replace_word_pythonic("a b", "a", r"\1"))
    _expect_value_error(p20_replace_word_manual, "hi", "", "x")
    passed += 1

    # P21 Only alphabets
    for s, exp in [("", ""), ("123!@#", ""), ("Py3th0n_Rocks!", "PythnRocks")]:
        check(f"P21 {s!r}", p21_only_alphabets_manual(s) == exp == p21_only_alphabets_pythonic(s))

    # P22 Check special chars
    check("P22 none", p22_check_special_chars_manual("Hello 123\n") == (False, "") == p22_check_special_chars_pythonic("Hello 123\n"))
    check("P22 found", p22_check_special_chars_manual("a@b#c!") == (True, "@#!") == p22_check_special_chars_pythonic("a@b#c!"))
    check("P22 empty", p22_check_special_chars_manual("") == (False, ""))

    # P23 Longest word
    check("P23 empty", p23_longest_word_manual("") == "" == p23_longest_word_pythonic(""))
    check("P23 punct", p23_longest_word_manual("Hello, extraordinary! world.") == "extraordinary" == p23_longest_word_pythonic("Hello, extraordinary! world."))
    check("P23 tie first wins", p23_longest_word_manual("code java ruby") == "code" == p23_longest_word_pythonic("code java ruby"))
    check("P23 only punct", p23_longest_word_manual("!!! ...") == "" == p23_longest_word_pythonic("!!! ..."))

    # P24 List length without len()
    for lst in [[], [1], [10, 20, 30, 40]]:
        check(f"P24 {lst}", p24_list_length_manual(lst) == len(lst) == p24_list_length_pythonic(lst))

    # P25 Sum without sum() & multiply all
    check("P25 empty", p25_sum_and_product_manual([]) == (0, 1) == p25_sum_and_product_pythonic([]))
    check("P25 normal", p25_sum_and_product_manual([2, 3, 4]) == (9, 24) == p25_sum_and_product_pythonic([2, 3, 4]))
    check("P25 negative & zero", p25_sum_and_product_manual([-2, 3, 0, 5]) == (6, 0) == p25_sum_and_product_pythonic([-2, 3, 0, 5]))
    check("P25 single", p25_sum_and_product_manual([-7]) == (-7, -7))

    # P26 Average
    check("P26 empty", p26_average_manual([]) is None and p26_average_pythonic([]) is None)
    check("P26 single", p26_average_manual([5]) == 5.0 == p26_average_pythonic([5]))
    check("P26 negatives", p26_average_manual([-4, 0, 4, 8]) == 2.0 == p26_average_pythonic([-4, 0, 4, 8]))

    # P27 Min & max
    check("P27 empty", p27_min_and_max_manual([]) is None and p27_min_and_max_pythonic([]) is None)
    check("P27 single", p27_min_and_max_manual([42]) == (42, 42) == p27_min_and_max_pythonic([42]))
    check("P27 neg & ties", p27_min_and_max_manual([-3, 7, -10, 7, 0]) == (-10, 7) == p27_min_and_max_pythonic([-3, 7, -10, 7, 0]))

    # P28 Second largest
    for lst, exp in [
        ([], None),
        ([5], None),
        ([5, 5, 5], None),
        ([10, 10, 5], 5),
        ([1, 5, 3, 9, 7], 7),
        ([-10, -2, -5], -5),
    ]:
        check(f"P28 {lst}", p28_second_largest_manual(lst) == exp == p28_second_largest_pythonic(lst))

    # P29 Swap 1st & last
    src = [10, 20, 30, 40]
    check("P29 normal", p29_swap_first_last_manual(src) == [40, 20, 30, 10] == p29_swap_first_last_pythonic(src))
    check("P29 non-mutating", src == [10, 20, 30, 40])
    check("P29 empty", p29_swap_first_last_manual([]) == [])
    check("P29 single", p29_swap_first_last_manual([9]) == [9])

    # P30 Reverse list
    for lst in [[], [1], [1, 2, 3, 4], [-5, 0, 5]]:
        check(f"P30 {lst}", p30_reverse_list_manual(lst) == lst[::-1] == p30_reverse_list_pythonic(lst))

    # P31 Sort asc & desc
    for lst in [[], [7], [3, -1, 4, 1, 5, -9, 2], [5, 5, 2, 2]]:
        check(f"P31 {lst}", p31_sort_asc_desc_manual(lst) == (sorted(lst), sorted(lst, reverse=True)) == p31_sort_asc_desc_pythonic(lst))

    # P32 Merge two lists
    check("P32 normal", p32_merge_two_lists_manual([1, 2], [3, 4, 5]) == [1, 2, 3, 4, 5] == p32_merge_two_lists_pythonic([1, 2], [3, 4, 5]))
    check("P32 empty", p32_merge_two_lists_manual([], [1]) == [1] and p32_merge_two_lists_manual([], []) == [])

    # P33 Count even & odd
    check("P33 empty", p33_count_even_odd_manual([]) == (0, 0) == p33_count_even_odd_pythonic([]))
    check("P33 mixed+neg+zero", p33_count_even_odd_manual([-4, -3, 0, 1, 2, 7]) == (3, 3) == p33_count_even_odd_pythonic([-4, -3, 0, 1, 2, 7]))

    # P34 Count occurrences
    check("P34 normal", p34_count_occurrences_manual([1, 2, 1, 3, 1], 1) == 3 == p34_count_occurrences_pythonic([1, 2, 1, 3, 1], 1))
    check("P34 missing", p34_count_occurrences_manual([], 9) == 0 == p34_count_occurrences_pythonic([1, 2], 9))

    # P35 Missing number
    check("P35 middle", p35_missing_number_manual([1, 2, 4, 5]) == 3 == p35_missing_number_pythonic([1, 2, 4, 5]))
    check("P35 first", p35_missing_number_manual([2, 3, 4]) == 1 == p35_missing_number_pythonic([2, 3, 4]))
    check("P35 last", p35_missing_number_manual([1, 2, 3], n=4) == 4 == p35_missing_number_pythonic([1, 2, 3], n=4))
    check("P35 empty", p35_missing_number_manual([]) == 1)

    # P36 Remove duplicates preserving order
    for lst, exp in [([], []), ([1], [1]), ([3, 1, 2, 1, 3, 4, 2], [3, 1, 2, 4])]:
        check(f"P36 {lst}", p36_remove_duplicates_manual(lst) == exp == p36_remove_duplicates_pythonic(lst))

    # P37 Char frequency, repeated & non-repeated
    res_m = p37_char_frequency_manual("swiss")
    res_p = p37_char_frequency_pythonic("swiss")
    check("P37 swiss match", res_m == res_p)
    check("P37 swiss details", res_m["freq"] == {"s": 3, "w": 1, "i": 1} and res_m["first_non_repeated"] == "w" and res_m["first_repeated"] == "s")
    check("P37 empty", p37_char_frequency_manual("")["first_non_repeated"] is None and p37_char_frequency_manual("")["first_repeated"] is None)
    check("P37 all unique", p37_char_frequency_manual("abc")["repeated"] == [])

    # P38 Anagram
    check("P38 phrase", p38_is_anagram_manual("Dormitory", "Dirty room") is True == p38_is_anagram_pythonic("Dormitory", "Dirty room"))
    check("P38 false", p38_is_anagram_manual("hello", "world") is False == p38_is_anagram_pythonic("hello", "world"))
    check("P38 length mismatch", p38_is_anagram_manual("ab", "abc") is False)
    check("P38 empty", p38_is_anagram_manual("", "") is True)
    check("P38 space sensitive", p38_is_anagram_manual("a b", "ab", ignore_spaces=False) is False == p38_is_anagram_pythonic("a b", "ab", ignore_spaces=False))

    # P39 Common elements (lists & strings)
    check("P39 lists", p39_common_elements_manual([1, 2, 2, 3, 4], [2, 4, 4, 5]) == [2, 4] == p39_common_elements_pythonic([1, 2, 2, 3, 4], [2, 4, 4, 5]))
    check("P39 strings", p39_common_elements_manual("programming", "gaming") == ["g", "a", "m", "i", "n"] == p39_common_elements_pythonic("programming", "gaming"))
    check("P39 disjoint", p39_common_elements_manual([1, 2], [3, 4]) == [])
    check("P39 empty", p39_common_elements_manual([], [1, 2]) == [])

    # P40 Square fn
    for x in [0, 5, -7, 2.5]:
        check(f"P40 {x}", p40_square_manual(x) == x * x == p40_square_pythonic(x))

    # P41 Prime fn
    for x, exp in [(1, False), (2, True), (17, True), (25, False)]:
        check(f"P41 {x}", p41_is_prime_fn_manual(x) == exp == p41_is_prime_fn_pythonic(x))

    # P42 Recursive factorial
    for x, exp in [(0, 1), (1, 1), (6, 720)]:
        check(f"P42 {x}", p42_factorial_recursive_manual(x) == exp == p42_factorial_recursive_pythonic(x))
    _expect_value_error(p42_factorial_recursive_manual, -2)
    passed += 1

    # P43 Recursive Fibonacci
    for i, exp in enumerate([0, 1, 1, 2, 3, 5, 8, 13]):
        check(f"P43 idx={i}", p43_fibonacci_recursive_manual(i) == exp == p43_fibonacci_recursive_pythonic(i))
    check("P43 series", p43_fibonacci_series_recursive(8) == [0, 1, 1, 2, 3, 5, 8, 13])
    check("P43 large memo", p43_fibonacci_recursive_pythonic(30) == 832040)
    _expect_value_error(p43_fibonacci_recursive_manual, -1)
    passed += 1

    # P44 Count vowels fn
    for s, exp in [("", 0), ("Interview Prep 2026!", 5), ("XYZ", 0)]:
        check(f"P44 {s!r}", p44_count_vowels_fn_manual(s) == exp == p44_count_vowels_fn_pythonic(s))

    return passed


if __name__ == "__main__":
    total = run_all_tests()
    print(f"ALL 44 PROGRAMS (P01-P44) VERIFIED — {total} assertions passed, 0 failures.")
