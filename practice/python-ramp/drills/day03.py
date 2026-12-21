"""Day 3 drills: min() / max(), float('inf'), list as a stack with append() and pop().

Replace each `raise NotImplementedError`, then run:  python3 day03.py
Check misses against ../python-for-dart.md (Day 3). Budget: 20 to 30 minutes.
"""


def min_and_max(nums):
    """Return (smallest, largest) in ONE pass, starting from float('inf') and -float('inf').
    Do not call min()/max() on the whole list. [] -> (inf, -inf)."""
    raise NotImplementedError


def running_max(nums):
    """List where item i is the max of nums[0..i]. [1, 3, 2, 5] -> [1, 3, 3, 5]"""
    raise NotImplementedError


def longest_word(words):
    """Longest word using max(..., key=len). Ties: the first one wins (that is what max does)."""
    raise NotImplementedError


def biggest_drop(nums):
    """Largest nums[i] - nums[j] with i < j (a drop). 0 if it never goes down.
    Track the max seen so far. [5, 1, 4, 0] -> 5"""
    raise NotImplementedError


def run_stack(ops):
    """Run ops on an empty stack and return the final stack (bottom first).
    "push X" pushes int X, "pop" removes the top, "dup" pushes a copy of the top.
    Ignore "pop"/"dup" on an empty stack. Use .split(), append, pop, stack[-1]."""
    raise NotImplementedError


def balanced(s):
    """True if '(' and ')' in s are balanced, using a list as a stack."""
    raise NotImplementedError


def remove_adjacent_dupes(s):
    """Repeatedly remove adjacent equal pairs with a stack. 'abbaca' -> 'ca'."""
    raise NotImplementedError


def eq(got, want):
    assert got == want, f"got {got!r}, want {want!r}"


def test_min_and_max():
    eq(min_and_max([3, -1, 7]), (-1, 7))
    eq(min_and_max([4]), (4, 4))
    eq(min_and_max([]), (float("inf"), -float("inf")))


def test_running_max():
    eq(running_max([1, 3, 2, 5]), [1, 3, 3, 5])
    eq(running_max([]), [])
    eq(running_max([-5, -9]), [-5, -5])


def test_longest_word():
    eq(longest_word(["hi", "hello", "hey", "world"]), "hello")


def test_biggest_drop():
    eq(biggest_drop([5, 1, 4, 0]), 5)
    eq(biggest_drop([1, 2, 3]), 0)
    eq(biggest_drop([]), 0)


def test_run_stack():
    eq(run_stack(["push 1", "push 2", "dup", "pop", "push 5"]), [1, 2, 5])
    eq(run_stack(["pop", "dup", "push -3"]), [-3])


def test_balanced():
    eq(balanced("(()())"), True)
    eq(balanced("())("), False)
    eq(balanced(""), True)
    eq(balanced("(("), False)


def test_remove_adjacent_dupes():
    eq(remove_adjacent_dupes("abbaca"), "ca")
    eq(remove_adjacent_dupes("aa"), "")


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
