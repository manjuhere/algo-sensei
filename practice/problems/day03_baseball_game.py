"""Day 3 · 682. Baseball Game · https://leetcode.com/problems/baseball-game/

Process operations on a score record and return the sum of the final scores:
an integer string adds that score; '+' adds the sum of the previous two scores;
'D' adds double the previous score; 'C' removes the previous score.
Operations are always valid.

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def cal_points(operations):
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(cal_points(["5", "2", "C", "D", "+"]), 30)
    eq(cal_points(["5", "-2", "4", "C", "D", "9", "+", "+"]), 27)
    eq(cal_points(["1", "C"]), 0)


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
