"""Day 2 · 125. Valid Palindrome · https://leetcode.com/problems/valid-palindrome/

After lowercasing and dropping everything that is not a letter or digit, does s read
the same both ways? Try it twice: once with slicing, once with two pointers and O(1) space.

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def is_palindrome(s):
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(is_palindrome("A man, a plan, a canal: Panama"), True)
    eq(is_palindrome("race a car"), False)
    eq(is_palindrome(" "), True)


def test_edges():
    eq(is_palindrome("0P"), False)
    eq(is_palindrome("ab_a"), True)
    eq(is_palindrome(".,"), True)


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
