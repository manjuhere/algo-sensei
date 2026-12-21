"""Day 5 · 704. Binary Search · https://leetcode.com/problems/binary-search/

nums is sorted ascending with distinct values. Return the index of target, or -1. O(log n).

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def search(nums, target):
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(search([-1, 0, 3, 5, 9, 12], 9), 4)
    eq(search([-1, 0, 3, 5, 9, 12], 2), -1)


def test_edges():
    eq(search([5], 5), 0)
    eq(search([5], -5), -1)
    eq(search([1, 3], 1), 0)
    eq(search([1, 3], 3), 1)
    eq(search(list(range(0, 2000, 2)), 1998), 999)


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
