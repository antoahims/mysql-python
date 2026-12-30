"""
Day 7 Standalone Practice Script — Python Programs P24-P44
===========================================================
Covers:
  - Module 5: Lists (P24-P36)
  - Module 6: Dicts & Sets (P37-P39)
  - Module 7: Functions & Recursion (P40-P44)

Run directly:
    python3 "02_day7_practice.py"
"""

from collections import Counter
from functools import lru_cache
import math
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple, Union

Number = Union[int, float]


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
    """P25 [Priority, B3 #5, B3 #11] Sum without sum() and multiply all (empty -> (0, 1))."""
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
    """P28 [B1 #17] Distinct second largest element in one O(n) pass."""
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
    """P31 [Priority, B2 List #1] Bubble sort (with early exit) returning (asc, desc)."""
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
    """P32 [B2 List #2] Pythonic list unpacking."""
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
    """P35 [B2 List #4] Find single missing number in 1..n using Gauss sum formula."""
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
    """P36 [B1 #10] Remove duplicates preserving first-seen order."""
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
    """P37 [B1 #12, B2 Str #5] Char frequency, repeated, and non-repeated chars."""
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
    """P38 [B1 #11] Check whether two strings are anagrams using a frequency dict."""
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
    """P39 [B2 List #3] Common unique elements between lists or strings (order of `a`)."""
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
    """P39 [B2 List #3] Pythonic set lookup preserving order."""
    b_set = set(b)
    return list(dict.fromkeys(item for item in a if item in b_set))


# =============================================================================
# MODULE 7 — FUNCTIONS & RECURSION (P40-P44)
# =============================================================================

def p40_square_manual(n: Number) -> Number:
    """P40 [B2 Fn #1] Return square of a number using multiplication."""
    return n * n


def p40_square_pythonic(n: Number) -> Number:
    """P40 [B2 Fn #1] Return square using exponentiation."""
    return n ** 2


def p41_is_prime_fn_manual(n: int) -> bool:
    """P41 [B2 Fn #2] Standalone O(sqrt(n)) prime-checking function."""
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


def p41_is_prime_fn_pythonic(n: int) -> bool:
    """P41 [B2 Fn #2] Pythonic prime-checking function."""
    return n > 1 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))


def p42_factorial_recursive_manual(n: int) -> int:
    """P42 [B2 Fn #3] Recursive factorial with explicit base case and negative guard."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    if n <= 1:
        return 1
    return n * p42_factorial_recursive_manual(n - 1)


def p42_factorial_recursive_pythonic(n: int) -> int:
    """P42 [B2 Fn #3] Pythonic math.factorial() shortcut."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)


def p43_fibonacci_recursive_manual(n: int) -> int:
    """P43 [B2 Fn #4] Return the n-th Fibonacci number (0-indexed) via pure recursion."""
    if n < 0:
        raise ValueError("Index cannot be negative.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return p43_fibonacci_recursive_manual(n - 1) + p43_fibonacci_recursive_manual(n - 2)


@lru_cache(maxsize=None)
def p43_fibonacci_recursive_pythonic(n: int) -> int:
    """P43 [B2 Fn #4] Memoized recursive Fibonacci (O(n) time)."""
    if n < 0:
        raise ValueError("Index cannot be negative.")
    return n if n <= 1 else p43_fibonacci_recursive_pythonic(n - 1) + p43_fibonacci_recursive_pythonic(n - 2)


def p43_fibonacci_series_recursive(terms: int) -> List[int]:
    """P43 [B2 Fn #4] Helper returning the first `terms` Fibonacci numbers."""
    if terms < 0:
        raise ValueError("Number of terms cannot be negative.")
    return [p43_fibonacci_recursive_pythonic(i) for i in range(terms)]


def p44_count_vowels_fn_manual(s: str) -> int:
    """P44 [B2 Fn #5] Standalone reusable count-vowels function (manual loop)."""
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        for v in vowels:
            if ch == v:
                count += 1
                break
    return count


def p44_count_vowels_fn_pythonic(s: str) -> int:
    """P44 [B2 Fn #5] Pythonic reusable count-vowels function."""
    return sum(1 for ch in s.lower() if ch in "aeiou")


# =============================================================================
# SELF-TEST SUITE (DAY 7: P24-P44)
# =============================================================================

def _expect_value_error(fn, *args, **kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError(f"Expected ValueError from {fn.__name__}{args}")


def run_day7_tests() -> int:
    passed = 0

    def check(label: str, cond: bool) -> None:
        nonlocal passed
        assert cond, f"FAILED: {label}"
        passed += 1

    # P24
    for lst in [[], [1], [10, 20, 30, 40]]:
        check(f"P24 {lst}", p24_list_length_manual(lst) == len(lst) == p24_list_length_pythonic(lst))

    # P25
    check("P25 empty", p25_sum_and_product_manual([]) == (0, 1) == p25_sum_and_product_pythonic([]))
    check("P25 normal", p25_sum_and_product_manual([2, 3, 4]) == (9, 24) == p25_sum_and_product_pythonic([2, 3, 4]))
    check("P25 neg zero", p25_sum_and_product_manual([-2, 3, 0, 5]) == (6, 0) == p25_sum_and_product_pythonic([-2, 3, 0, 5]))

    # P26
    check("P26 empty", p26_average_manual([]) is None and p26_average_pythonic([]) is None)
    check("P26 negs", p26_average_manual([-4, 0, 4, 8]) == 2.0 == p26_average_pythonic([-4, 0, 4, 8]))

    # P27
    check("P27 empty", p27_min_and_max_manual([]) is None and p27_min_and_max_pythonic([]) is None)
    check("P27 single", p27_min_and_max_manual([42]) == (42, 42) == p27_min_and_max_pythonic([42]))
    check("P27 neg ties", p27_min_and_max_manual([-3, 7, -10, 7, 0]) == (-10, 7) == p27_min_and_max_pythonic([-3, 7, -10, 7, 0]))

    # P28
    for lst, exp in [([], None), ([5], None), ([5, 5, 5], None), ([10, 10, 5], 5), ([1, 5, 3, 9, 7], 7), ([-10, -2, -5], -5)]:
        check(f"P28 {lst}", p28_second_largest_manual(lst) == exp == p28_second_largest_pythonic(lst))

    # P29
    src = [10, 20, 30, 40]
    check("P29 normal", p29_swap_first_last_manual(src) == [40, 20, 30, 10] == p29_swap_first_last_pythonic(src))
    check("P29 non-mutating", src == [10, 20, 30, 40])
    check("P29 empty", p29_swap_first_last_manual([]) == [])
    check("P29 single", p29_swap_first_last_manual([9]) == [9])

    # P30
    for lst in [[], [1], [1, 2, 3, 4], [-5, 0, 5]]:
        check(f"P30 {lst}", p30_reverse_list_manual(lst) == lst[::-1] == p30_reverse_list_pythonic(lst))

    # P31
    for lst in [[], [7], [3, -1, 4, 1, 5, -9, 2], [5, 5, 2, 2]]:
        check(f"P31 {lst}", p31_sort_asc_desc_manual(lst) == (sorted(lst), sorted(lst, reverse=True)) == p31_sort_asc_desc_pythonic(lst))

    # P32
    check("P32 normal", p32_merge_two_lists_manual([1, 2], [3, 4, 5]) == [1, 2, 3, 4, 5] == p32_merge_two_lists_pythonic([1, 2], [3, 4, 5]))
    check("P32 empty", p32_merge_two_lists_manual([], [1]) == [1] and p32_merge_two_lists_manual([], []) == [])

    # P33
    check("P33 empty", p33_count_even_odd_manual([]) == (0, 0) == p33_count_even_odd_pythonic([]))
    check("P33 mixed", p33_count_even_odd_manual([-4, -3, 0, 1, 2, 7]) == (3, 3) == p33_count_even_odd_pythonic([-4, -3, 0, 1, 2, 7]))

    # P34
    check("P34 normal", p34_count_occurrences_manual([1, 2, 1, 3, 1], 1) == 3 == p34_count_occurrences_pythonic([1, 2, 1, 3, 1], 1))
    check("P34 missing", p34_count_occurrences_manual([1, 2], 9) == 0 == p34_count_occurrences_pythonic([1, 2], 9))

    # P35
    check("P35 mid", p35_missing_number_manual([1, 2, 4, 5]) == 3 == p35_missing_number_pythonic([1, 2, 4, 5]))
    check("P35 first", p35_missing_number_manual([2, 3, 4]) == 1 == p35_missing_number_pythonic([2, 3, 4]))
    check("P35 last", p35_missing_number_manual([1, 2, 3], n=4) == 4 == p35_missing_number_pythonic([1, 2, 3], n=4))

    # P36
    for lst, exp in [([], []), ([1], [1]), ([3, 1, 2, 1, 3, 4, 2], [3, 1, 2, 4])]:
        check(f"P36 {lst}", p36_remove_duplicates_manual(lst) == exp == p36_remove_duplicates_pythonic(lst))

    # P37
    res_m = p37_char_frequency_manual("swiss")
    res_p = p37_char_frequency_pythonic("swiss")
    check("P37 swiss match", res_m == res_p)
    check("P37 swiss details", res_m["freq"] == {"s": 3, "w": 1, "i": 1} and res_m["first_non_repeated"] == "w" and res_m["first_repeated"] == "s")
    check("P37 empty", p37_char_frequency_manual("")["first_non_repeated"] is None)

    # P38
    check("P38 phrase", p38_is_anagram_manual("Dormitory", "Dirty room") is True == p38_is_anagram_pythonic("Dormitory", "Dirty room"))
    check("P38 false", p38_is_anagram_manual("hello", "world") is False == p38_is_anagram_pythonic("hello", "world"))
    check("P38 len mismatch", p38_is_anagram_manual("ab", "abc") is False)
    check("P38 space sensitive", p38_is_anagram_manual("a b", "ab", ignore_spaces=False) is False)

    # P39
    check("P39 lists", p39_common_elements_manual([1, 2, 2, 3, 4], [2, 4, 4, 5]) == [2, 4] == p39_common_elements_pythonic([1, 2, 2, 3, 4], [2, 4, 4, 5]))
    check("P39 strings", p39_common_elements_manual("programming", "gaming") == ["g", "a", "m", "i", "n"] == p39_common_elements_pythonic("programming", "gaming"))
    check("P39 empty", p39_common_elements_manual([], [1, 2]) == [])

    # P40
    for x in [0, 5, -7, 2.5]:
        check(f"P40 {x}", p40_square_manual(x) == x * x == p40_square_pythonic(x))

    # P41
    for x, exp in [(1, False), (2, True), (17, True), (25, False)]:
        check(f"P41 {x}", p41_is_prime_fn_manual(x) == exp == p41_is_prime_fn_pythonic(x))

    # P42
    for x, exp in [(0, 1), (1, 1), (6, 720)]:
        check(f"P42 {x}", p42_factorial_recursive_manual(x) == exp == p42_factorial_recursive_pythonic(x))
    _expect_value_error(p42_factorial_recursive_manual, -2)
    passed += 1

    # P43
    for i, exp in enumerate([0, 1, 1, 2, 3, 5, 8, 13]):
        check(f"P43 idx={i}", p43_fibonacci_recursive_manual(i) == exp == p43_fibonacci_recursive_pythonic(i))
    check("P43 series", p43_fibonacci_series_recursive(8) == [0, 1, 1, 2, 3, 5, 8, 13])
    check("P43 large memo", p43_fibonacci_recursive_pythonic(30) == 832040)
    _expect_value_error(p43_fibonacci_recursive_manual, -1)
    passed += 1

    # P44
    for s, exp in [("", 0), ("Interview Prep 2026!", 5), ("XYZ", 0)]:
        check(f"P44 {s!r}", p44_count_vowels_fn_manual(s) == exp == p44_count_vowels_fn_pythonic(s))

    return passed


if __name__ == "__main__":
    total = run_day7_tests()
    print(f"DAY 7 COMPLETE (P24-P44) — {total} assertions passed, 0 failures.")
