"""Day 5 · 104. Maximum Depth of Binary Tree · https://leetcode.com/problems/maximum-depth-of-binary-tree/

Return the number of nodes on the longest root-to-leaf path. Trees use LeetCode's
level-order notation in the tests, e.g. [3, 9, 20, None, None, 15, 7].

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def max_depth(root):
    raise NotImplementedError


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(level):
    """Build a tree from LeetCode's level-order list, e.g. [3, 9, 20, None, None, 15, 7]."""
    if not level or level[0] is None:
        return None
    root = TreeNode(level[0])
    queue, i = [root], 1
    for node in queue:
        if i < len(level) and level[i] is not None:
            node.left = TreeNode(level[i])
            queue.append(node.left)
        i += 1
        if i < len(level) and level[i] is not None:
            node.right = TreeNode(level[i])
            queue.append(node.right)
        i += 1
        if i >= len(level):
            break
    return root


def level_order(root):
    """Tree -> LeetCode level-order list with trailing Nones trimmed."""
    out, queue = [], [root]
    for node in queue:
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_examples():
    eq(max_depth(build([3, 9, 20, None, None, 15, 7])), 3)
    eq(max_depth(build([1, None, 2])), 2)


def test_edges():
    eq(max_depth(build([])), 0)
    eq(max_depth(build([0])), 1)
    eq(max_depth(build([1, 2, None, 3, None, 4])), 4)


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
