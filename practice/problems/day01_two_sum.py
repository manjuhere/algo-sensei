"""Day 1 · 1. Two Sum · https://leetcode.com/problems/two-sum/

Return the indices of the two numbers in nums that add up to target.
Exactly one answer exists; you may not use the same element twice.

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def two_sum(nums, target):
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(sorted(two_sum([2, 7, 11, 15], 9)), [0, 1])
    eq(sorted(two_sum([3, 2, 4], 6)), [1, 2])
    eq(sorted(two_sum([3, 3], 6)), [0, 1])


def test_negatives_and_zero():
    eq(sorted(two_sum([-3, 4, 3, 90], 0)), [0, 2])
    eq(sorted(two_sum([0, 4, 3, 0], 0)), [0, 3])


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
