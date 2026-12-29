# Practice: Memory management

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-05/07-memory-management.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Page number bits.* Logical addresses have 20 bits and a page has 2 KB. How many pages can a process have?

- (A) 512
- (B) 256
- (C) 2048
- (D) 1024

<details><summary>Show answer</summary>

**(A)** 512

2 KB = 2¹¹, so 11 bits are the offset. 20 − 11 = 9 bits: 2⁹ = 512 pages.

</details>

**Q2.** *Address translation.* Pages have 1000 bytes. Page 3 is in frame 7. Where is logical address 3250?

- (A) 10250
- (B) 3725
- (C) 7250
- (D) 7325

<details><summary>Show answer</summary>

**(C)** 7250

3250 is page 3, offset 250. Frame 7 starts at 7000.

</details>

**Q3.** *FIFO faults.* References 2, 5, 1, 2, 4, 5, 2 with 3 empty frames and FIFO. How many page faults?

- (A) 7
- (B) 6
- (C) 4
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

2, 5, 1 fault. 2 hits. 4 replaces 2. 5 hits. 2 faults again: 5 faults.

</details>

**Q4.** *TLB time.* TLB search takes 10 ns, memory 100 ns, hit rate 90%, one-level page table. What is the average access time?

- (A) 110 ns
- (B) 120 ns
- (C) 111 ns
- (D) 210 ns

<details><summary>Show answer</summary>

**(B)** 120 ns

Hit: 10 + 100 = 110. Miss: 10 + 200 = 210. 0.9 × 110 + 0.1 × 210 = 120.

</details>

**Q5.** *Best fit.* Free holes in order: 300, 120, 500, 200 KB. Which hole does best fit give to a 180 KB process?

- (A) 300 KB
- (B) 500 KB
- (C) 120 KB
- (D) 200 KB

<details><summary>Show answer</summary>

**(D)** 200 KB

Best fit takes the smallest hole that is large enough. First fit would take 300 and worst fit 500.

</details>

**Q6.** *Paging and segmentation.* Which statements are true?

- **A.** Paging has no external gaps
- **B.** Paging has no internal gaps
- **C.** Segments can have different sizes
- **D.** Segmentation can have external gaps

Options:

- (A) D only
- (B) All of them
- (C) A, C and D only
- (D) C and D only

<details><summary>Show answer</summary>

**(C)** A, C and D only

The last page of a process is usually not full, so paging wastes a little space inside.

</details>

**Q7.** *Page replacement.* Match each method with its rule for the page to remove.

| | List I | | List II |
|---|---|---|---|
| **A** | FIFO | **I** | The one that came in first |
| **B** | LRU | **II** | The one that will not be needed for the longest time |
| **C** | Optimal | **III** | The oldest one whose reference bit is 0 |
| **D** | Second chance | **IV** | The one not used for the longest time |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-I, B-IV, C-II, D-III
- (C) A-I, B-III, C-II, D-IV
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-II, D-III

Optimal needs to know the future, so it is used only for comparison.

</details>

**Q8.** *Thrashing.* Read the assertion and the reason, then choose.

- **Assertion A:** When a system is thrashing, starting more processes raises CPU use.
- **Reason R:** With more processes, each one has fewer frames and waits longer for pages.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

CPU use falls further. The cure is to run fewer processes or add memory.

</details>

---

[Next set: Software process models](06-software-process-models.md)
