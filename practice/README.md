# Practice: Python ramp-up for the 28-day DSA sprint

This folder is the hands-on side of the DSA sprint tracker (the Claude Sheet). The Sheet says *what* to do each day; this folder gives you the files to do it in. Week 1 (days 1 to 7, 21 to 27 Dec 2026) is here. Week 2 gets added once week 1 is done.

Nothing to install. Plain `python3` (3.9 or newer), a plain text editor with autocomplete and AI off, and a terminal.

```
practice/
  python-ramp/
    python-for-dart.md           the reference: translation table, idioms per day, gotchas, complexity
    drills/day01.py .. day06.py  20 to 30 minute idiom drills, written from memory
  problems/
    day01_two_sum.py ..          the Sheet's problems for days 1 to 6, as stubs with tests
```

## The daily loop (about 2 hours)

1. **Python block, 20 to 30 min.** Open `python-ramp/drills/dayNN.py`, close the reference, fill in every function from memory, run `python3 python-ramp/drills/dayNN.py`. For each FAIL or blank, look it up in `python-for-dart.md`, fix, rerun until all pass.
2. **Problems, 75 to 90 min.** For each `problems/dayNN_*.py`:
   - Start a 15 minute timer. Say brute force, the better idea, and time/space complexity out loud before typing.
   - Write the function, run `python3 problems/dayNN_<name>.py`.
   - At 15 minutes: read a hint (not the solution), finish, and leave *Unaided* unticked.
   - Paste your code into Claude for a review. Tick *Done* / *Unaided* in the Sheet, fill *Minutes* and the one-line *Key insight*.
3. **Anything that tripped you twice** goes on your own one-page cheat sheet (paper or a local file).

Day 7 (27 Dec) is review: redo the two problems you didn't solve unaided from a blank file, and write the whole cheat sheet from memory, then check it against `python-for-dart.md`.

## Reading the output

```
PASS  examples
FAIL  edges  got 3, want 2
TODO  bigger            <- still raises NotImplementedError

1 passed, 1 failed, 1 to do
```

`python3 -i <file>` runs the tests and then drops you into the REPL with your functions loaded, which is handy for poking at a failing case.

## Why plain files and not LeetCode's editor

Google and most big-tech loops use a plain doc or a bare editor: no autocomplete, no run button. Typing `enumerate`, `defaultdict` and `heapq.heappush` without help is the skill being trained in week 1. Submit on LeetCode afterwards if you want the green tick; the functions are plain (no `class Solution`), so wrap them when you paste.
