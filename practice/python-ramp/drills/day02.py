"""Day 2 drills: strings. Slicing, s[::-1], isalnum(), lower(), sorted(), Counter.

Replace each `raise NotImplementedError`, then run:  python3 day02.py
Check misses against ../python-for-dart.md (Day 2). Budget: 20 to 30 minutes.
"""
from collections import Counter


def reverse_str(s):
    """Reversed copy using slicing."""
    raise NotImplementedError


def middle(s):
    """s without its first and last character, using slicing. 'abcd' -> 'bc'. Short strings -> ''."""
    raise NotImplementedError


def clean(s):
    """Keep only letters and digits, lowercased. 'A man, a plan!' -> 'amanaplan'.
    Use a generator inside "".join(...)."""
    raise NotImplementedError


def sort_chars(s):
    """Characters of s in sorted order, as a str. 'cab' -> 'abc'."""
    raise NotImplementedError


def same_letters(a, b):
    """True if a and b use exactly the same letters with the same counts. Use Counter."""
    raise NotImplementedError


def most_common_char(s):
    """The character that appears most often (s is non-empty, no ties in tests).
    Try Counter(s).most_common(1)."""
    raise NotImplementedError


def last_word_length(s):
    """Length of the last word. '  fly me   to the moon  ' -> 4. Use split()."""
    raise NotImplementedError


def shift_letter(c, k):
    """Shift a lowercase letter k places, wrapping z -> a. Use ord(), chr() and %.
    ('a', 1) -> 'b', ('z', 2) -> 'b'."""
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_reverse_str():
    eq(reverse_str("abc"), "cba")
    eq(reverse_str(""), "")


def test_middle():
    eq(middle("abcd"), "bc")
    eq(middle("ab"), "")
    eq(middle("a"), "")


def test_clean():
    eq(clean("A man, a plan!"), "amanaplan")
    eq(clean("R2-D2"), "r2d2")
    eq(clean(" ,."), "")


def test_sort_chars():
    eq(sort_chars("cab"), "abc")
    eq(sort_chars(""), "")


def test_same_letters():
    eq(same_letters("listen", "silent"), True)
    eq(same_letters("aab", "abb"), False)


def test_most_common_char():
    eq(most_common_char("banana"), "a")
    eq(most_common_char("z"), "z")


def test_last_word_length():
    eq(last_word_length("  fly me   to the moon  "), 4)
    eq(last_word_length("hello"), 5)


def test_shift_letter():
    eq(shift_letter("a", 1), "b")
    eq(shift_letter("z", 2), "b")
    eq(shift_letter("m", 26), "m")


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
