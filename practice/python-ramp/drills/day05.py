"""Day 5 drills: // integer division, while loops, recursion, a TreeNode class.

Replace each `raise NotImplementedError` (class included), then run:  python3 day05.py
Check misses against ../python-for-dart.md (Day 5). Budget: 20 to 30 minutes.

Warm-up in the REPL first, predict then check:  -7 // 2,  -7 % 2,  int(-7 / 2),  divmod(-7, 2)
"""


def dart_div(a, b):
    """Integer division that truncates toward zero like Dart's ~/ (b != 0).
    -7 ~/ 2 is -3 in Dart, while -7 // 2 is -4 in Python. Do it without float division."""
    raise NotImplementedError


def digit_sum(n):
    """Sum of the digits of n >= 0 with a while loop, % 10 and // 10. 9045 -> 18"""
    raise NotImplementedError


def first_at_least(a, target):
    """a is sorted. Index of the first item >= target, or len(a) if none.
    Write the binary search loop yourself: lo, hi, mid = (lo + hi) // 2."""
    raise NotImplementedError


def fast_pow(x, n):
    """x ** n for n >= 0, recursively, in O(log n): halve n each call. No ** operator."""
    raise NotImplementedError


class TreeNode:
    """Binary tree node: TreeNode(val=0, left=None, right=None)."""

    def __init__(self, val=0, left=None, right=None):
        raise NotImplementedError


def count_nodes(root):
    """Number of nodes, recursively."""
    raise NotImplementedError


def tree_sum(root):
    """Sum of all values, recursively."""
    raise NotImplementedError


def leaves(root):
    """Values of leaf nodes, left to right."""
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def sample_tree():
    #       4
    #      / \
    #     2   7
    #    / \   \
    #   1   3   9
    return TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7, None, TreeNode(9)))


def test_dart_div():
    eq(dart_div(-7, 2), -3)
    eq(dart_div(7, 2), 3)
    eq(dart_div(7, -2), -3)
    eq(dart_div(-8, 2), -4)
    eq(dart_div(10**30 + 1, -1), -(10**30 + 1))


def test_digit_sum():
    eq(digit_sum(9045), 18)
    eq(digit_sum(0), 0)


def test_first_at_least():
    a = [1, 3, 3, 5, 8]
    eq(first_at_least(a, 3), 1)
    eq(first_at_least(a, 4), 3)
    eq(first_at_least(a, 0), 0)
    eq(first_at_least(a, 9), 5)
    eq(first_at_least([], 1), 0)


def test_fast_pow():
    eq(fast_pow(2, 10), 1024)
    eq(fast_pow(3, 0), 1)
    eq(fast_pow(7, 1), 7)


def test_treenode():
    t = TreeNode(5)
    eq((t.val, t.left, t.right), (5, None, None))


def test_count_nodes():
    eq(count_nodes(sample_tree()), 6)
    eq(count_nodes(None), 0)


def test_tree_sum():
    eq(tree_sum(sample_tree()), 26)
    eq(tree_sum(None), 0)


def test_leaves():
    eq(leaves(sample_tree()), [1, 3, 9])
    eq(leaves(None), [])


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
