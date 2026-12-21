"""Day 4 · 21. Merge Two Sorted Lists · https://leetcode.com/problems/merge-two-sorted-lists/

Merge two sorted linked lists into one sorted list by splicing their nodes; return its head.

Rules (from the plan): say brute force, better idea, and time/space out loud before typing.
Cap: 15 minutes for an easy. At the cap, read a hint (not the solution), finish, leave Unaided unticked.
Run:  python3 <this file>      Then paste your code into Claude for a review.
"""


def merge_two_lists(list1, list2):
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


def test_examples():
    eq(values(merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))), [1, 1, 2, 3, 4, 4])
    eq(values(merge_two_lists(build([]), build([]))), [])
    eq(values(merge_two_lists(build([]), build([0]))), [0])


def test_uneven():
    eq(values(merge_two_lists(build([5]), build([1, 2, 3]))), [1, 2, 3, 5])
    eq(values(merge_two_lists(build([-3, 10]), build([2]))), [-3, 2, 10])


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
