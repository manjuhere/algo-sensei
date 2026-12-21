"""Day 4 drills: classes and __init__, None checks, a ListNode class, a, b = b, a swaps.

Replace each `raise NotImplementedError` (classes included), then run:  python3 day04.py
Check misses against ../python-for-dart.md (Day 4). Budget: 20 to 30 minutes.
"""


class Point:
    """Point(x, y) with attributes x and y, a method dist_sq(other) giving the squared
    distance, and __repr__ returning 'Point(1, 2)'."""

    def __init__(self, x, y):
        raise NotImplementedError


class ListNode:
    """Singly linked list node: ListNode(val=0, next=None), attributes val and next."""

    def __init__(self, val=0, next=None):
        raise NotImplementedError


def build_list(values):
    """Build a linked list from a Python list and return the head (None for []).
    Use a dummy head node."""
    raise NotImplementedError


def to_list(head):
    """Linked list -> Python list. Loop while head is not None."""
    raise NotImplementedError


def length(head):
    """Number of nodes."""
    raise NotImplementedError


def nth_value(head, n):
    """Value of the n-th node (0-based), or None if the list is shorter."""
    raise NotImplementedError


def rotate3(a, b, c):
    """Return (b, c, a) after doing the rotation with ONE tuple assignment line."""
    raise NotImplementedError


def swap_ends(a):
    """Swap first and last item of list a in place with one tuple assignment. Return a."""
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_point():
    p, q = Point(1, 2), Point(4, 6)
    eq((p.x, p.y), (1, 2))
    eq(p.dist_sq(q), 25)
    eq(repr(p), "Point(1, 2)")


def test_listnode():
    n = ListNode(3)
    eq((n.val, n.next), (3, None))
    m = ListNode(1, n)
    eq(m.next is n, True)
    eq(ListNode().val, 0)


def test_build_and_to_list():
    eq(to_list(build_list([1, 2, 3])), [1, 2, 3])
    eq(build_list([]), None)
    eq(to_list(None), [])


def test_length():
    eq(length(build_list([5, 6, 7])), 3)
    eq(length(None), 0)


def test_nth_value():
    head = build_list([10, 20, 30])
    eq(nth_value(head, 0), 10)
    eq(nth_value(head, 2), 30)
    eq(nth_value(head, 3), None)


def test_rotate3():
    eq(rotate3(1, 2, 3), (2, 3, 1))


def test_swap_ends():
    eq(swap_ends([1, 2, 3]), [3, 2, 1])
    eq(swap_ends([9]), [9])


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
