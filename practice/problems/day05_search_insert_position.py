"""Day 5 · 35. Search Insert Position · https://leetcode.com/problems/search-insert-position/

nums is sorted with distinct values. Return the index of target, or the index where it
would be inserted to keep the order. O(log n).

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def search_insert(nums, target):
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(search_insert([1, 3, 5, 6], 5), 2)
    eq(search_insert([1, 3, 5, 6], 2), 1)
    eq(search_insert([1, 3, 5, 6], 7), 4)


def test_edges():
    eq(search_insert([1, 3, 5, 6], 0), 0)
    eq(search_insert([1], 1), 0)
    eq(search_insert([1], 2), 1)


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
