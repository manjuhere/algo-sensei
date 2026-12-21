"""Day 4 · 141. Linked List Cycle · https://leetcode.com/problems/linked-list-cycle/

Return True if the linked list has a cycle. First with a set of seen nodes, then with
O(1) memory (slow and fast pointers).

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def has_cycle(head):
    raise NotImplementedError


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def build(values):
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def values(head, limit=10_000):
    out = []
    while head is not None and len(out) < limit:
        out.append(head.val)
        head = head.next
    return out


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"




def with_cycle(vals, pos):
    """Build a list whose tail points back to the node at index pos (-1 = no cycle)."""
    head = build(vals)
    if pos < 0 or head is None:
        return head
    node, target, i = head, None, 0
    while node.next is not None:
        if i == pos:
            target = node
        node, i = node.next, i + 1
    if i == pos:
        target = node
    node.next = target
    return head


def test_examples():
    eq(has_cycle(with_cycle([3, 2, 0, -4], 1)), True)
    eq(has_cycle(with_cycle([1, 2], 0)), True)
    eq(has_cycle(with_cycle([1], -1)), False)


def test_edges():
    eq(has_cycle(None), False)
    eq(has_cycle(with_cycle([1], 0)), True)
    eq(has_cycle(with_cycle([1, 2, 3, 4, 5], -1)), False)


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
