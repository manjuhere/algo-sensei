"""Day 3 · 121. Best Time to Buy and Sell Stock · https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

prices[i] is the price on day i. Buy on one day, sell on a later day. Return the
maximum profit, or 0 if no profit is possible.

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def max_profit(prices):
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(max_profit([7, 1, 5, 3, 6, 4]), 5)
    eq(max_profit([7, 6, 4, 3, 1]), 0)


def test_edges():
    eq(max_profit([5]), 0)
    eq(max_profit([2, 4, 1]), 2)
    eq(max_profit([3, 2, 6, 5, 0, 3]), 4)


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
