"""Day 1 · 217. Contains Duplicate · https://leetcode.com/problems/contains-duplicate/

Return True if any value appears at least twice in nums, else False.

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def contains_duplicate(nums):
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(contains_duplicate([1, 2, 3, 1]), True)
    eq(contains_duplicate([1, 2, 3, 4]), False)
    eq(contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]), True)


def test_edges():
    eq(contains_duplicate([]), False)
    eq(contains_duplicate([7]), False)
    eq(contains_duplicate(list(range(100_000)) + [5]), True)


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
