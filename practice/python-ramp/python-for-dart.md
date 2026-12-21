# Python for DSA, coming from Dart

The reference you check against after each drill. Write the idiom from memory first, then look here. Anything you get wrong twice goes on your own one-page cheat sheet (rebuilt from memory on days 7, 14, 21).

Target: Python 3.9+ (everything here works on the `python3` that ships with recent macOS / Homebrew).

## 1. Translation table

| Dart | Python |
| --- | --- |
| `var x = 5;` / `final x = 5;` | `x = 5` (no `final`, no `const`, no semicolons) |
| `List<int> a = [];` | `a = []` |
| `a.add(3)` | `a.append(3)` |
| `a.addAll(b)` | `a.extend(b)` |
| `a.length` | `len(a)` (same for strings, maps, sets) |
| `a.isEmpty` / `a.isNotEmpty` | `not a` / `a` (Python has truthiness, Dart does not) |
| `a.first` / `a.last` | `a[0]` / `a[-1]` (IndexError if empty) |
| `a.removeLast()` | `a.pop()` |
| `a.removeAt(i)` | `a.pop(i)` |
| `a.insert(0, x)` | `a.insert(0, x)` (O(n), use `deque` for a queue) |
| `a.sublist(1, 4)` | `a[1:4]` (end exclusive in both) |
| `a.reversed.toList()` | `a[::-1]` (new list) or `a.reverse()` (in place, returns None) |
| `[...a]..sort()` | `sorted(a)` (new list) |
| `a.sort()` | `a.sort()` (in place, returns **None**, like Dart's `void`) |
| `a.sort((p, q) => p.y.compareTo(q.y))` | `a.sort(key=lambda p: p.y)` (a key function, not a comparator) |
| `a.contains(x)` | `x in a` (O(n) for a list, O(1) for a set or dict) |
| `a.indexOf(x)` | `a.index(x)` (raises ValueError if missing, Dart returns -1) |
| `List.filled(n, 0)` | `[0] * n` |
| `List.generate(m, (_) => List.filled(n, 0))` | `[[0] * n for _ in range(m)]` |
| `a.map((x) => x * x).toList()` | `[x * x for x in a]` |
| `a.where((x) => x.isEven).toList()` | `[x for x in a if x % 2 == 0]` |
| `a.fold(0, (s, x) => s + x)` | `sum(a)` |
| `a.reduce(max)` | `max(a)` (also `min(a)`, `max(a, key=len)`) |
| `a.any(...)` / `a.every(...)` | `any(...)` / `all(...)` over a generator |
| `Map<String, int> d = {};` | `d = {}` |
| `d[k] = (d[k] ?? 0) + 1;` | `d[k] = d.get(k, 0) + 1` |
| `d[k]` (null if missing) | `d.get(k)` is None if missing; **`d[k]` raises KeyError** |
| `d.containsKey(k)` | `k in d` |
| `d.keys` / `d.values` / `d.entries` | `d.keys()` / `d.values()` / `d.items()` |
| `for (final e in d.entries) e.key, e.value` | `for k, v in d.items():` |
| `<int>{}` / `Set<int>()` | `set()` (`{}` is an empty **map** in both languages) |
| `Queue` (dart:collection) | `collections.deque` |
| `HeapPriorityQueue` (package:collection) | `heapq` on a plain list (a min-heap) |
| `for (var i = 0; i < n; i++)` | `for i in range(n):` |
| `for (var i = n - 1; i >= 0; i--)` | `for i in range(n - 1, -1, -1):` |
| `for (final (i, x) in a.indexed)` | `for i, x in enumerate(a):` |
| `null` | `None` |
| `x == null` / `x != null` | `x is None` / `x is not None` |
| `node?.next` | no null-aware access: `node.next if node else None` |
| `x ?? y` | `x if x is not None else y` (`x or y` also replaces 0 and "") |
| `&&`, `\|\|`, `!` | `and`, `or`, `not` |
| `i++` | `i += 1` (**no** `++`) |
| `c ? a : b` | `a if c else b` |
| `double.infinity` | `float('inf')` |
| `int` (64-bit, wraps on overflow) | `int` (unbounded, never overflows) |
| `~/` | `//` (**differs for negatives**, see Day 5) |
| `class P { int x; P(this.x); }` | `class P:` with `def __init__(self, x): self.x = x` |
| `this.x` | `self.x`, and `self` is an explicit first parameter |
| `(a, b) = (b, a);` (Dart 3 patterns) | `a, b = b, a` |
| returning a record `(lo, hi)` | returning a tuple `lo, hi` |
| `identical(a, b)` | `a is b` |
| `switch` | `if / elif / else` (or `match` on 3.10+) |
| `s[i]` (a 1-length String) | `s[i]` (a 1-length str, no char type in either) |
| `s.codeUnitAt(i)` / `String.fromCharCode(97)` | `ord(s[i])` / `chr(97)` |
| `s.substring(1, 4)` | `s[1:4]` |
| `s.toLowerCase()` | `s.lower()` |
| `chars.join()` | `"".join(chars)` |
| `s.split(' ')` (keeps empty strings) | `s.split()` (any whitespace, drops empties) |
| `s.split('').reversed.join()` | `s[::-1]` |
| `'$x has ${a.length}'` | `f"{x} has {len(a)}"` |
| named params `{required int k}` | keyword args `def f(*, k):` |

## 2. Day-by-day idioms

### Day 1: variables, loops, functions, list / dict / set

```python
def two_sum(nums, target):
    seen = {}                     # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:    # O(1) dict membership
            return [seen[target - x], i]
        seen[x] = i
    return []

nums = [3, 1, 3]
len(set(nums)) < len(nums)        # has a duplicate
sum(nums), min(nums), max(nums)
squares = [x * x for x in range(5)]          # list comprehension
evens = [x for x in nums if x % 2 == 0]
```

### Day 2: strings

```python
s = "A man, a plan"
s[::-1]                          # reversed copy
s[1:4]                           # chars 1, 2, 3 (end is exclusive)
s.lower(), s.upper()
c.isalnum(), c.isalpha(), c.isdigit()
"".join(c.lower() for c in s if c.isalnum())    # clean
sorted("cab")                    # ['a', 'b', 'c']  (a list, not a str)
"".join(sorted("cab"))           # 'abc'
from collections import Counter
Counter("anagram") == Counter("nagaram")        # True
ord("a"), chr(97)                # 97, 'a'
```

Strings are immutable. Building one in a loop with `+=` is O(n^2) in the worst case: collect pieces in a list and `"".join(parts)` at the end.

### Day 3: min / max, infinity, list as a stack

```python
best = float('inf')              # or -float('inf') for a running max
best = min(best, x)
max(words, key=len)              # longest word
stack = []
stack.append(x)                  # push
top = stack[-1]                  # peek
stack.pop()                      # pop, returns the value
if stack: ...                    # non-empty check
```

### Day 4: classes, None checks, swaps

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

dummy = ListNode()               # dummy head trick
tail = dummy
while node:                      # same as: while node is not None
    tail.next = node
    tail, node = node, node.next  # right side evaluated fully first
```

`a, b = b, a` evaluates the whole right side, then assigns left to right. In `prev, cur.next, cur = cur, prev, cur.next` the order of the left side matters. When unsure, use a temp variable.

### Day 5: integer division, while loops, recursion, TreeNode

```python
7 // 2     # 3
-7 // 2    # -4   <- floors toward minus infinity. Dart's -7 ~/ 2 gives -3
-7 % 2     # 1    <- same as Dart here
7 % -2     # -1   <- sign follows the divisor. Dart's 7 % -2 gives 1 (always >= 0)
int(-7 / 2)   # -3, truncates like ~/ (float division, fine for small ints)
divmod(17, 5) # (3, 2)

lo, hi = 0, len(a) - 1
while lo <= hi:
    mid = (lo + hi) // 2         # no overflow worry in Python

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def depth(root):
    if not root:
        return 0
    return 1 + max(depth(root.left), depth(root.right))
```

Default recursion limit is 1000 frames. For deep recursion: `import sys; sys.setrecursionlimit(10**6)`, or go iterative.

### Day 6: recursion that returns values, @cache, tuple unpacking

```python
from functools import cache       # 3.9+; on older: lru_cache(maxsize=None)

@cache
def ways(n):
    if n <= 2:
        return n
    return ways(n - 1) + ways(n - 2)

def min_max(root):               # return several values as a tuple
    ...
    return lo, hi
lo, hi = min_max(root)
first, *rest = [1, 2, 3]         # first=1, rest=[2, 3]
```

`@cache` needs hashable arguments: ints, strings, tuples. Not lists.

## 3. Gotchas that cost interviews

1. `[[0] * n] * m` makes m references to **one** row, the same bug as Dart's `List.filled(m, List.filled(n, 0))`. Use `[[0] * n for _ in range(m)]`.
2. Mutable default argument: `def f(path=[])` shares one list across calls. Use `path=None` then `path = path or []`.
3. `a.sort()` returns None. `a = a.sort()` wipes your list.
4. `list.pop(0)` and `list.insert(0, x)` are O(n). Use `collections.deque` with `popleft()` / `appendleft()`.
5. `is` checks identity, `==` checks value. Use `is` only for `None`.
6. Truthiness is new coming from Dart: `0`, `""`, `[]`, `{}`, `None` are all falsy. `if node.val:` is wrong when val can be 0. Write `if node is not None:`.
7. Slicing copies: `a[1:]` inside recursion is O(n) per call. Pass indices instead.
8. `for i in range(len(a))` while also removing from `a` breaks. Build a new list.
9. Inner function changing an outer variable needs `nonlocal x` (rebinding). Mutating a list does not.
10. `range(a, b)` excludes b. `range(n - 1, -1, -1)` goes n-1 down to 0.
11. A dict keeps insertion order (3.7+). A set does not promise any order.
12. `x = y = []` makes both names point to the same list.
13. A missing map key raises KeyError instead of returning null. Use `d.get(k)`, `k in d`, or `collections.defaultdict`.

## 4. Complexity cheat sheet

| Operation | list | dict / set | deque |
| --- | --- | --- | --- |
| index `a[i]` | O(1) | n/a | O(n) in the middle |
| append / pop at end | O(1) | n/a | O(1) |
| insert / pop at front | O(n) | n/a | O(1) |
| `x in` | O(n) | O(1) average | O(n) |
| add / remove key | n/a | O(1) average | n/a |
| `sorted(a)` / `a.sort()` | O(n log n) | | |
| slice `a[i:j]` | O(j - i) | | |
| `min`, `max`, `sum` | O(n) | O(n) | O(n) |

Sources: Dart docs on [operators](https://dart.dev/language/operators), [`num.%`](https://api.dart.dev/stable/dart-core/num/operator_modulo.html), [`num.~/`](https://api.dart.dev/stable/dart-core/num/operator_truncate_divide.html), [`List.filled`](https://api.dart.dev/stable/dart-core/List/List.filled.html), [patterns](https://dart.dev/language/patterns) and [records](https://dart.dev/language/records); Python docs [built-in types](https://docs.python.org/3/library/stdtypes.html), [collections](https://docs.python.org/3/library/collections.html), [functools.cache](https://docs.python.org/3/library/functools.html#functools.cache), [the language reference on binary arithmetic (floor division)](https://docs.python.org/3/reference/expressions.html#binary-arithmetic-operations), and the [Python wiki TimeComplexity page](https://wiki.python.org/moin/TimeComplexity).
