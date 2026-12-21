"""Day 6 drills: recursion that returns values, @cache from functools, tuple unpacking.

Replace each `raise NotImplementedError`, then run:  python3 day06.py
Check misses against ../python-for-dart.md (Day 6). Budget: 20 to 30 minutes.
"""
from functools import cache


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def fib(n):
    """fib(0)=0, fib(1)=1. Make fib(200) instant by putting @cache on a recursive helper
    (or on this function)."""
    raise NotImplementedError


def grid_paths(rows, cols):
    """Number of right/down paths from top-left to bottom-right of a rows x cols grid.
    Recursive with @cache. (3, 7) -> 28"""
    raise NotImplementedError


def tree_min_max(root):
    """Return (min, max) of a non-empty tree. Recurse, unpack the children's tuples:
    lo, hi = tree_min_max(root.left)"""
    raise NotImplementedError


def height_and_count(root):
    """Return (height, node_count) in ONE traversal. Empty tree -> (0, 0)."""
    raise NotImplementedError


def to_hms(seconds):
    """seconds -> (h, m, s) using divmod twice and tuple unpacking. 3725 -> (1, 2, 5)"""
    raise NotImplementedError


def split_head(a):
    """Return (first, rest) using star unpacking: first, *rest = a. a is non-empty."""
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def sample_tree():
    #       4
    #      / \
    #     2   7
    #    /     \
    #  -1       9
    return TreeNode(4, TreeNode(2, TreeNode(-1)), TreeNode(7, None, TreeNode(9)))


def test_fib():
    eq(fib(0), 0)
    eq(fib(1), 1)
    eq(fib(10), 55)
    eq(fib(200), 280571172992510140037611932413038677189525)


def test_grid_paths():
    eq(grid_paths(3, 7), 28)
    eq(grid_paths(1, 1), 1)
    eq(grid_paths(18, 18), 2333606220)


def test_tree_min_max():
    eq(tree_min_max(sample_tree()), (-1, 9))
    eq(tree_min_max(TreeNode(3)), (3, 3))


def test_height_and_count():
    eq(height_and_count(sample_tree()), (3, 5))
    eq(height_and_count(None), (0, 0))


def test_to_hms():
    eq(to_hms(3725), (1, 2, 5))
    eq(to_hms(59), (0, 0, 59))


def test_split_head():
    eq(split_head([1, 2, 3]), (1, [2, 3]))
    eq(split_head(["x"]), ("x", []))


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
