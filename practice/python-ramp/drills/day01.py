"""Day 1 drills: variables, loops, functions, list and dict basics, set membership.

Rules: plain editor, no autocomplete, no docs open. Replace each
`raise NotImplementedError` with your code, then run:  python3 day01.py
Check misses against ../python-for-dart.md, sections 1 and 2 (Day 1).
Budget: 20 to 30 minutes.
"""


def sum_evens(nums):
    """Sum of the even numbers in nums. [1, 2, 3, 4] -> 6"""
    raise NotImplementedError


def squares_up_to(n):
    """[0, 1, 4, ..., n*n] using a list comprehension. 3 -> [0, 1, 4, 9]"""
    raise NotImplementedError


def count_words(words):
    """Dict of word -> count, without Counter. Use d.get(k, 0)."""
    raise NotImplementedError


def first_repeat(nums):
    """First value that appears a second time, scanning left to right, using a set.
    [2, 5, 1, 5, 2] -> 5. No repeat -> None."""
    raise NotImplementedError


def last_index(nums):
    """Dict of value -> last index it appears at, using enumerate. [7, 8, 7] -> {7: 2, 8: 1}"""
    raise NotImplementedError


def reverse_in_place(a):
    """Reverse list a in place with two indices and a, b = b, a swaps.
    No slicing, no .reverse(). Return nothing."""
    raise NotImplementedError


def pairs_summing_to(nums, target):
    """Count index pairs i < j with nums[i] + nums[j] == target, using two nested range loops.
    (Brute force on purpose: practise range(i + 1, n).)"""
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_sum_evens():
    eq(sum_evens([1, 2, 3, 4]), 6)
    eq(sum_evens([]), 0)
    eq(sum_evens([-2, -3]), -2)


def test_squares_up_to():
    eq(squares_up_to(3), [0, 1, 4, 9])
    eq(squares_up_to(0), [0])


def test_count_words():
    eq(count_words(["a", "b", "a"]), {"a": 2, "b": 1})
    eq(count_words([]), {})


def test_first_repeat():
    eq(first_repeat([2, 5, 1, 5, 2]), 5)
    eq(first_repeat([1, 2, 3]), None)
    eq(first_repeat([0, 0]), 0)


def test_last_index():
    eq(last_index([7, 8, 7]), {7: 2, 8: 1})
    eq(last_index([]), {})


def test_reverse_in_place():
    a = [1, 2, 3, 4]
    eq(reverse_in_place(a), None)
    eq(a, [4, 3, 2, 1])
    b = [1, 2, 3]
    reverse_in_place(b)
    eq(b, [3, 2, 1])
    c = []
    reverse_in_place(c)
    eq(c, [])


def test_pairs_summing_to():
    eq(pairs_summing_to([1, 2, 3, 4], 5), 2)
    eq(pairs_summing_to([2, 2, 2], 4), 3)
    eq(pairs_summing_to([], 1), 0)


# ---- runner: python3 <this file>   (or python3 -i <this file> to poke around after) ----
if __name__ == "__main__":
    counts = {"PASS": 0, "TODO": 0, "FAIL": 0}
    for name, fn in list(globals().items()):
        if not (name.startswith("test_") and callable(fn)):
            continue
        try:
            fn()
            status, info = "PASS", ""
        except NotImplementedError:
            status, info = "TODO", ""
        except AssertionError as e:
            status, info = "FAIL", str(e)
        except Exception as e:
            status, info = "FAIL", f"{type(e).__name__}: {e}"
        counts[status] += 1
        print(f"{status}  {name[5:]}  {info}")
    print(f"\n{counts['PASS']} passed, {counts['FAIL']} failed, {counts['TODO']} to do")
