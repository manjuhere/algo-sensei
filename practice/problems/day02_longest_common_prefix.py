"""Day 2 · 14. Longest Common Prefix · https://leetcode.com/problems/longest-common-prefix/

Return the longest string that every word in strs starts with ('' if none).

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def longest_common_prefix(strs):
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(longest_common_prefix(["flower", "flow", "flight"]), "fl")
    eq(longest_common_prefix(["dog", "racecar", "car"]), "")


def test_edges():
    eq(longest_common_prefix(["alone"]), "alone")
    eq(longest_common_prefix(["", "b"]), "")
    eq(longest_common_prefix(["ab", "a"]), "a")
    eq(longest_common_prefix(["same", "same"]), "same")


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
