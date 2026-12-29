# Searching and sorting

[Back to Unit 7 lessons](../unit-07.md) · [Detailed notes for this unit](../../paper-2/07-data-structures-algorithms.md)

*Linear and binary search; bubble, insertion, merge, quick, heap, radix sort*

**In this lesson:** the basics; Searching in detail; Bubble, selection and insertion, worked on 5, 1, 4, 2; Merge sort, worked; Quick sort, worked; Heap, counting, radix, bucket and shell sort; Which sort should I choose?.

## The basics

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

## Searching in detail

Binary search for 23 in 2, 5, 8, 12, 16, 23, 38, 56, 72, 91 (places 0 to 9):

| low | high | mid | Value | Do |
|---|---|---|---|---|
| 0 | 9 | 4 | 16 | Go right |
| 5 | 9 | 7 | 56 | Go left |
| 5 | 6 | 5 | 23 | Found |

**Interpolation search** guesses the place from the value, as you open a dictionary near the end for "W". It averages O(log log n) for evenly spread data and O(n) at worst.

## Bubble, selection and insertion, worked on 5, 1, 4, 2

| Pass | Bubble | Selection | Insertion |
|---|---|---|---|
| 1 | 1 4 2 5 | 1 5 4 2 | 1 5 4 2 |
| 2 | 1 2 4 5 | 1 2 4 5 | 1 4 5 2 |
| 3 | 1 2 4 5 | 1 2 4 5 | 1 2 4 5 |

**Inversions** are pairs in the wrong order. Here they are (5,1), (5,4), (5,2), (4,2) = 4. Bubble and insertion sort make exactly that many swaps or shifts.

## Merge sort, worked

```mermaid
flowchart TD
  A["8 3 5 1"] --> B["8 3"] --> D["3 8"]
  A --> C["5 1"] --> E["1 5"]
  D --> F["1 3 5 8"]
  E --> F
```

Merging lists of m and n items needs at most m + n − 1 comparisons.

## Quick sort, worked

List 7, 2, 9, 4, 5 with the last item 5 as pivot (Lomuto). Smaller ones go left: 2, 4. Then the pivot: 2, 4, **5**, 7, 9. The pivot is now in its final place. Repeat on both sides.

**Worst case:** always picking the smallest or largest, T(n) = T(n − 1) + n = O(n²). **Fix:** random pivot or the middle of three.

**Quickselect** finds the k-th smallest in O(n) on average, going into one side only.

## Heap, counting, radix, bucket and shell sort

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

## Which sort should I choose?

Nearly sorted or very small: insertion. Must be stable: merge. Little memory and a guaranteed time: heap. General use: quick. Small whole numbers: counting or radix.

---

[Previous: Performance analysis](../unit-07/04-performance-analysis.md) · [Next: Design techniques](../unit-07/06-design-techniques.md)
