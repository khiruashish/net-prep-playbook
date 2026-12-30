# Searching and sorting

[Unit 7: Data Structures and Algorithms](../07-data-structures-algorithms.md)

*Linear and binary search; bubble, insertion, merge, quick, heap, radix sort*

**Exam weight:** 12 questions in 11 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Searching**

- **Linear search:** look one by one. O(n). Works on any list.
- **Binary search:** needs a sorted list. Look at the middle, throw away half, repeat. O(log n). It is how you find a word in a dictionary.

**Worked example.** 1000 sorted items: binary search needs at most 10 looks, because 2¹⁰ = 1024.

**Sorting**

- **Bubble:** swap neighbours that are out of order. O(n²), best O(n) if you stop early.
- **Selection:** find the smallest, put it first. O(n²) always, but few swaps.
- **Insertion:** place each item into its spot, like cards in hand. O(n²), best O(n). Good for nearly sorted lists.
- **Merge:** split in half, sort each, join. O(n log n) always. Needs O(n) extra space.
- **Quick:** choose a **pivot**, smaller to the left, larger to the right, repeat. Average O(n log n), worst O(n²).
- **Heap:** build a heap and take out the top each time. O(n log n), no extra space.
- **Counting** and **radix:** sort by digits without comparing. About O(n) for small ranges.

**Worked example.** Insertion sort on 5, 2, 4: start 5. Insert 2: 2 5. Insert 4: 2 4 5.

**Stable** sorts keep the order of equal items: bubble, insertion, merge, counting, radix. **Not stable:** selection, quick, heap. **In-place** means little extra space.

**Exam tip.** No comparison sort can beat O(n log n) in the worst case. Quick sort's worst case with a first-item pivot is an already sorted list. Building a heap takes O(n).

**Quick check.** Which sort is stable and always O(n log n)?

<details>
<summary>Show the answer</summary>

Merge sort.

</details>

### Searching in detail

```mermaid
flowchart TD
  S["Look for 23 in a sorted list"] --> M["Compare with the middle"]
  M -->|"equal"| F["Found"]
  M -->|"23 is smaller"| L["Keep the left half"]
  M -->|"23 is larger"| R["Keep the right half"]
  L --> M
  R --> M
```

Binary search for 23 in 2, 5, 8, 12, 16, 23, 38, 56, 72, 91 (places 0 to 9):

| low | high | mid | Value | Do |
|---|---|---|---|---|
| 0 | 9 | 4 | 16 | Go right |
| 5 | 9 | 7 | 56 | Go left |
| 5 | 6 | 5 | 23 | Found |

**Interpolation search** guesses the place from the value, as you open a dictionary near the end for "W". It averages O(log log n) for evenly spread data and O(n) at worst.

### Bubble, selection and insertion, worked on 5, 1, 4, 2

| Pass | Bubble | Selection | Insertion |
|---|---|---|---|
| 1 | 1 4 2 5 | 1 5 4 2 | 1 5 4 2 |
| 2 | 1 2 4 5 | 1 2 4 5 | 1 4 5 2 |
| 3 | 1 2 4 5 | 1 2 4 5 | 1 2 4 5 |

**Inversions** are pairs in the wrong order. Here they are (5,1), (5,4), (5,2), (4,2) = 4. Bubble and insertion sort make exactly that many swaps or shifts.

### Merge sort, worked

```mermaid
flowchart TD
  A["8 3 5 1"] --> B["8 3"] --> D["3 8"]
  A --> C["5 1"] --> E["1 5"]
  D --> F["1 3 5 8"]
  E --> F
```

Merging lists of m and n items needs at most m + n − 1 comparisons.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q78; [June 2026](../../previous-papers/2026.md?id=june-2026) Q107.

### Quick sort, worked

List 7, 2, 9, 4, 5 with the last item 5 as pivot (Lomuto). Smaller ones go left: 2, 4. Then the pivot: 2, 4, **5**, 7, 9. The pivot is now in its final place. Repeat on both sides.

```mermaid
flowchart TD
  A["5 1 4 2, pivot 4"] --> B["Smaller: 1 2"]
  A --> C["4 in its place"]
  A --> D["Larger: 5"]
  B --> E["1 2 4 5"]
  C --> E
  D --> E
```

**Worst case:** always picking the smallest or largest, T(n) = T(n − 1) + n = O(n²). **Fix:** random pivot or the middle of three.

**Quickselect** finds the k-th smallest in O(n) on average, going into one side only.

### Heap, counting, radix, bucket and shell sort

| Sort | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| Bubble (with early stop) | n | n² | n² | 1 | Yes |
| Selection | n² | n² | n² | 1 | No |
| Insertion | n | n² | n² | 1 | Yes |
| Merge | n log n | n log n | n log n | n | Yes |
| Quick | n log n | n log n | n² | log n | No |
| Heap | n log n | n log n | n log n | 1 | No |
| Counting | n + k | n + k | n + k | n + k | Yes |
| Radix | d(n + k) | d(n + k) | d(n + k) | n + k | Yes |

**Worked example.** Radix sort of 170, 45, 75, 90: by units 170, 90, 45, 75; by tens 45, 170, 75, 90; by hundreds 45, 75, 90, 170.

**Bucket sort** spreads items into ranges and sorts each. **Shell sort** is insertion sort with large jumps first.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q2.

### Sorting strings, and passes of radix sort

Comparing two strings of length n takes up to n steps. So merge sort of n strings of length n costs n log n comparisons × n = **O(n² log n)**.

**Radix sort** with d digits and base k makes d passes, each looking at n items and k buckets. Example: 9 items with 5 octal digits: 5 passes.

**In a sorted array** the smallest, largest and median are found at once, in O(1); inserting takes O(n).

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q21; [November 2017](../../previous-papers/november-2017-paper-2.md) Q24; [July 2018](../../previous-papers/july-2018-paper-2.md) Q28.

### Which sort should I choose?

Nearly sorted or very small: insertion. Must be stable: merge. Little memory and a guaranteed time: heap. General use: quick. Small whole numbers: counting or radix.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q62; [December 2024](../../previous-papers/2024.md?id=december-2024) Q86.

### The second smallest, and small facts

**Tournament idea:** find the smallest with n − 1 comparisons, as in a knock-out cup. The second smallest must have lost **directly** to the smallest, so look only at those ⌈log₂ n⌉ losers. Total **n + ⌈log₂ n⌉ − 2**.

**Worked example.** n = 16: 16 + 4 − 2 = 18.

**Whole numbers from a small range** can be sorted in linear time (counting or radix sort).

**Stable:** bubble, insertion, merge. **Not stable:** quick, shell, heap, selection.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q30; [June 2019](../../previous-papers/2019.md?id=june-2019) Q64; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q59; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q90; [June 2026](../../previous-papers/2026.md?id=june-2026) Q107.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Searching

| Method | Needs | Worst comparisons |
|---|---|---|
| Linear | Nothing | n |
| Binary | Sorted array | ⌊log₂ n⌋ + 1 |
| Interpolation | Sorted, evenly spread keys | n; average log log n |

**Worked example.** Search 23 in 5, 9, 12, 18, 23, 31, 40 (indexes 0 to 6). mid = 3 (18), go right; mid = 5 (31), go left; mid = 4 (23): found in **3** steps.

**Trap.** `(low + high) / 2` can overflow. Use `low + (high − low) / 2`. The JDK once had this bug.

### Sorting

**Start here.** Two questions decide which sort to use. Is it *stable* (equal keys keep their order)? Does it work *in place* (little extra memory)?

| Sort | Idea in one line |
|---|---|
| Bubble | Swap neighbours; the largest floats to the end in each pass |
| Selection | Find the smallest, put it in place |
| Insertion | Insert each card into a sorted hand |
| Merge | Sort halves, merge them |
| Quick | Partition round a pivot, sort both sides |
| Heap | Build a max-heap, move the top to the end again and again |
| Counting | Count each value |
| Radix | Stable sort by each digit, last digit first |
| Bucket | Spread into ranges, sort each |

**Insertion sort on 5, 2, 4, 1:** 2 5 4 1 → 2 4 5 1 → **1 2 4 5**. The number of shifts equals the number of *inversions* (pairs in the wrong order), here 5.

**Quicksort partition (last item as pivot)** on 7, 2, 9, 4, 5: items ≤ 5 move to the front, then the pivot goes after them: 2, 4, **5**, 7, 9. The pivot is now in its final place.

```mermaid
flowchart TD
  A["38 27 43 3"] --> B["38 27"]
  A --> C["43 3"]
  B --> D["27 38"]
  C --> E["3 43"]
  D --> F["3 27 38 43"]
  E --> F
```

| | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| Bubble (with flag) | n | n² | n² | 1 | Yes |
| Selection | n² | n² | n² | 1 | No |
| Insertion | n | n² | n² | 1 | Yes |
| Merge | n log n | n log n | n log n | n | Yes |
| Quick | n log n | n log n | n² | log n | No |
| Heap | n log n | n log n | n log n | 1 | No |
| Counting | n + k | n + k | n + k | n + k | Yes |

**Which one?**

- Nearly sorted or very small: **insertion**.
- Writes are expensive: **selection** (at most n − 1 swaps).
- Must be stable, or data on disk or in a linked list: **merge**.
- Guaranteed n log n with no extra memory: **heap**.
- General use in memory: **quick** with a random pivot.
- Small integer range: **counting** or **radix**.

**Expert note.** Java sorts primitives with a dual-pivot quicksort, but objects with TimSort (merge + insertion), since objects need stability. *Introsort* starts as quicksort and changes to heapsort if the recursion gets too deep.

### Order statistics

- Minimum: n − 1 comparisons. Minimum **and** maximum: ⌈3n/2⌉ − 2, by comparing items in pairs first.
- Second largest: n + ⌈log₂ n⌉ − 2, by a knockout tournament.
- k-th smallest: quickselect, O(n) expected. **Median of medians** with groups of 5: O(n) worst.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many comparisons are enough to find both the minimum and maximum of 50 numbers?
2. Count the inversions in 3, 1, 4, 2.
3. Which sort is best for 1 million records that are already almost sorted?

<details>
<summary>Show answers</summary>

1. **73**. 75 − 2.
2. **3**: (3, 1), (3, 2), (4, 2).
3. **Insertion sort**, O(n + inversions).

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Binary search.* How many comparisons with items does binary search need at most in a sorted list of 1000 items?

- (A) 500
- (B) 10
- (C) 100
- (D) 9

<details><summary>Show answer</summary>

**(B)** 10

2⁹ = 512 is too small, and 2¹⁰ = 1024 is enough.

</details>

**Q2.** *Bubble sort.* How many swaps does bubble sort make for 5, 1, 4, 2?

- (A) 4
- (B) 3
- (C) 5
- (D) 6

<details><summary>Show answer</summary>

**(A)** 4

It equals the number of pairs in the wrong order: (5,1), (5,4), (5,2), (4,2).

</details>

**Q3.** *Costs.* Match each method with its worst case.

| | List I | | List II |
|---|---|---|---|
| **A** | Merge sort | **I** | O(n log n), extra memory |
| **B** | Heap sort | **II** | O(n log n), in place |
| **C** | Quick sort | **III** | O(n + k), only for small whole numbers |
| **D** | Counting sort | **IV** | O(n²), but quick on average |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-I, B-II, C-IV, D-III
- (C) A-IV, B-II, C-I, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

k is the size of the range of numbers.

</details>

**Q4.** *Partition.* Quick sort takes the **last** item as pivot. Which list is a bad case?

- (A) A list whose last item is the middle value
- (B) A list of two items
- (C) An already sorted list
- (D) A list in random order

<details><summary>Show answer</summary>

**(C)** An already sorted list

Each step then splits off only one item.

</details>

## Past papers

9 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 107 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 90 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 86 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 59 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 2 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 78 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 62, 64 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 30 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q21: Costs in a sorted array.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q24: Merge sort of n strings of length n.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q28: Radix sort of 9 items with 5 octal digits.
