# Hashing, sets, searching and sorting

[Back to Unit 7](../07-data-structures-algorithms.md)

**Syllabus covered:** data structure for sets; hashing; sorting and searching algorithms.

## Hashing

**Start here.** A cloakroom gives you a token number, and your coat is on that hook. A *hash function* turns a key into a position, so searching takes O(1) on average.

Two keys may get the same position: a **collision**. There are two families of answers.

```mermaid
flowchart TD
  C[Collision] --> S[Separate chaining: a list at each slot]
  C --> O[Open addressing: try other slots]
  O --> L["Linear: h + i"]
  O --> Q["Quadratic: h + i²"]
  O --> D["Double: h₁ + i × h₂"]
```

| Method | Weakness |
|---|---|
| Chaining | Extra pointers |
| Linear probing | *Primary clustering*: long runs grow longer |
| Quadratic probing | *Secondary clustering*: keys with the same h follow the same path; may miss free slots |
| Double hashing | h₂ must never be 0 and should have no common factor with m |

**Worked example.** m = 7, h(k) = k mod 7, linear probing. Insert 15, 22, 8, 3.

| Key | h | Slots tried | Placed at |
|---|---|---|---|
| 15 | 1 | 1 | 1 |
| 22 | 1 | 1, 2 | 2 |
| 8 | 1 | 1, 2, 3 | 3 |
| 3 | 3 | 3, 4 | 4 |

Key 3 was pushed away by keys with a *different* hash. That is primary clustering.

**Deletion in open addressing** must leave a "deleted" mark (tombstone). An empty slot would stop later searches too early.

**Load factor** α = keys ÷ slots. Expected probes with uniform hashing:

| Search | Open addressing | Chaining |
|---|---|---|
| Not found | 1/(1 − α) | 1 + α |
| Found | (1/α) ln(1/(1 − α)) | 1 + α/2 (about) |

At α = 0.5 an unsuccessful open-addressing search takes 2 probes; at 0.9 it takes 10. So tables are enlarged early. Java's `HashMap` resizes at 0.75.

**Good hash functions:** division (m prime, not near a power of 2), multiplication, folding, mid-square. **Universal hashing** picks the function at random, so no input is always bad.

## Data structures for sets

| Need | Structure | Cost |
|---|---|---|
| Small fixed universe | Bit vector: union is OR, intersection is AND | O(universe/word) |
| Membership only | Hash table | O(1) average |
| Ordered output | Balanced tree | O(log n) |
| Merge groups, ask "same group?" | **Disjoint sets** | almost O(1) |

**Disjoint sets (union-find).** Each group is a tree, and its root is the name of the group.

```mermaid
flowchart BT
  B((2)) --> A((1))
  C((3)) --> A
  D((4)) --> C
  F((6)) --> E((5))
```

- **Union by rank:** hang the shorter tree under the taller. Height ≤ log₂ n.
- **Path compression:** after a find, point each visited node at the root.
- Both together: O(α(n)) amortised, where α(n) ≤ 4 for any practical n.

## Searching

| Method | Needs | Worst comparisons |
|---|---|---|
| Linear | Nothing | n |
| Binary | Sorted array | ⌊log₂ n⌋ + 1 |
| Interpolation | Sorted, evenly spread keys | n; average log log n |

**Worked example.** Search 23 in 5, 9, 12, 18, 23, 31, 40 (indexes 0 to 6). mid = 3 (18), go right; mid = 5 (31), go left; mid = 4 (23): found in **3** steps.

**Trap.** `(low + high) / 2` can overflow. Use `low + (high − low) / 2`. The JDK once had this bug.

## Sorting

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

## Order statistics

- Minimum: n − 1 comparisons. Minimum **and** maximum: ⌈3n/2⌉ − 2, by comparing items in pairs first.
- Second largest: n + ⌈log₂ n⌉ − 2, by a knockout tournament.
- k-th smallest: quickselect, O(n) expected. **Median of medians** with groups of 5: O(n) worst.

## Check yourself

1. How many comparisons are enough to find both the minimum and maximum of 50 numbers?
2. A hash table has 20 slots and 16 keys. What is α, and the expected probes for an unsuccessful open-addressing search?
3. Count the inversions in 3, 1, 4, 2.
4. Which sort is best for 1 million records that are already almost sorted?

<details>
<summary>Show answers</summary>

1. **73**. 75 − 2.
2. **0.8 and 5**. 1/(1 − 0.8).
3. **3**: (3, 1), (3, 2), (4, 2).
4. **Insertion sort**, O(n + inversions).

</details>
