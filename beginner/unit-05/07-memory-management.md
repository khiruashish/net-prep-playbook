# Memory management

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Sharing memory: allocation, paging, segmentation, demand paging, page replacement, thrashing*

**In this lesson:** the basics; Swapping and contiguous allocation; Paging: address arithmetic; Segmentation, worked; Demand paging and its cost; Page replacement, worked three ways; Frame allocation, thrashing and memory-mapped files; Swap time and page table entries; Rows or columns first? Page faults, worked; Page tables for very large memories; Which page is best to throw out?.

**Exam weight:** 39 questions in 17 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

Many programs share one memory. The OS gives each its place and keeps them apart. The program uses **logical addresses**; the **MMU** hardware turns them into **physical addresses**.

**Contiguous allocation:** one continuous block each. **First fit** (first hole that works), **best fit** (smallest that works), **worst fit** (largest).

**Fragmentation** is wasted space. **External:** many small holes between blocks. **Internal:** unused space inside a block.

**Paging:** cut the program into equal **pages** and memory into equal **frames**. Any page goes to any frame, as listed in the **page table**. No external fragmentation. **Segmentation** cuts by meaning (code, data, stack) with different sizes.

**Worked example.** Page size 1 KB, logical address 2100: page = 2100 / 1024 = 2, offset = 2100 − 2048 = 52. If page 2 is in frame 5, the physical address is 5 × 1024 + 52 = 5172.

**TLB** remembers recent page entries. **Worked example.** TLB 10 ns, memory 100 ns, hit rate 80%: 0.8 × 110 + 0.2 × 210 = 130 ns.

**Virtual memory / demand paging:** load a page only when needed. If it is missing, a **page fault** brings it from the disk.

**Page replacement:** **FIFO** (oldest out), **LRU** (least recently used out), **Optimal** (not needed for the longest time; ideal only).

**Worked example.** Pages 1, 2, 3, 1, 4, 2 with 3 frames, FIFO: 1, 2, 3 fault; 1 hits; 4 faults and removes 1; 2 hits. Total 4 faults.

**Thrashing:** so many page faults that the system mostly swaps. Fix with fewer programs or the **working set** model.

**Exam tip.** **Belady's anomaly:** in FIFO, more frames can cause more faults. LRU and Optimal never do this.

**Quick check.** Which has internal fragmentation, paging or segmentation?

<details>
<summary>Show the answer</summary>

Paging, in the last page.

</details>

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q27; [November 2020](../../previous-papers/sessions/november-2020.md) Q18; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q86; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q43; [June 2023](../../previous-papers/sessions/june-2023.md) Q26; [December 2023](../../previous-papers/sessions/december-2023.md) Q14.

## Swapping and contiguous allocation

**Swapping** moves a whole process to disk and back.

**Worked example.** Holes of 100, 500, 200, 300 and 600 KB. A 212 KB process arrives. **First fit:** 500. **Best fit:** 300 (leaves 88). **Worst fit:** 600.

**Compaction** pushes programs together to join the holes, but it costs time. A **base register** and **limit register** keep each program inside its area.

## Paging: address arithmetic

**Worked example.** Logical address 16 bits, page 1 KB. Offset 10 bits, page number 6 bits, so at most 64 pages.

**Worked example.** Physical memory 32 KB with 1 KB frames: 32 frames, so 5 frame bits. Physical address = 15 bits.

**Page table entry:** frame number, valid bit, dirty bit, reference bit, protection bits.

| Table type | Idea |
|---|---|
| Multilevel | A table of tables; missing parts need no space |
| Hashed | A hash of the page number leads to a list |
| Inverted | One entry for each **frame**, for the whole system |

**Worked example.** Two-level paging without a TLB needs 3 memory visits for each data access: 2 tables + the data.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q76, Q77, Q78; [December 2024](../../previous-papers/sessions/december-2024.md) Q47.

## Segmentation, worked

| Segment | Base | Limit |
|---|---|---|
| 0 | 1400 | 1000 |
| 1 | 6300 | 400 |
| 2 | 4300 | 400 |

**Worked example.** (2, 53) → 4300 + 53 = 4353. (1, 399) → 6699. (1, 400) → **trap**, because the offset must be less than the limit.

**Paged segmentation** cuts each segment into pages and gets the good points of both.

## Demand paging and its cost

Steps of a page fault: trap → find a free frame → read the page from disk → fix the table → restart the instruction.

**Worked example.** Memory 200 ns, page fault 8 ms, fault rate p. Effective time = (1 − p) × 200 + p × 8,000,000 ns. If 1 in 1000 faults, it is about 8200 ns: **about 40 times slower**. So faults must be very rare.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q53.

## Page replacement, worked three ways

Pages 7, 0, 1, 2, 0, 3, 0, 4, 2, 3 with 3 frames.

| | 7 | 0 | 1 | 2 | 0 | 3 | 0 | 4 | 2 | 3 | Faults |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FIFO | F | F | F | F | | F | F | F | F | F | 9 |
| LRU | F | F | F | F | | F | | F | F | F | 8 |
| Optimal | F | F | F | F | | F | | F | | | 6 |

LRU is a good, practical guess at Optimal. True LRU is costly, so systems use the **clock (second chance)** method: a page used recently gets one more chance.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q72; [June 2019](../../previous-papers/sessions/june-2019.md) Q44; [November 2020](../../previous-papers/sessions/november-2020.md) Q15; [September 2022](../../previous-papers/sessions/september-2022.md) Q63; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q19; [June 2023](../../previous-papers/sessions/june-2023.md) Q13, Q38; [June 2026](../../previous-papers/sessions/june-2026.md) Q94.

## Frame allocation, thrashing and memory-mapped files

**Equal** allocation gives everyone the same. **Proportional** gives by size: 62 free frames for processes of 10 and 127 pages gives about 4 and 57. **Global** replacement may take a frame from others; **local** may not.

**Working set:** the pages used in the last Δ steps. If the working sets of all processes together exceed the memory, pause one.

**Memory-mapped file:** a file appears as part of memory, so reading a variable reads the file. Two processes can share it.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q82.

## Swap time and page table entries

**Worked example.** Swap out and in a 100 MB process. Transfer 50 MB a second, plus 8 ms delay each way. One way: 2 s + 0.008 s. Both: **4.016 s**. So systems swap pages, not whole processes.

**Which part must a page table entry contain?** The **frame number**. The page number is not stored: it is the position in the table.

**Worked example.** 64 pages of 512 bytes and 32 frames. Logical address: 6 + 9 = 15 bits. Physical: 5 + 9 = 14 bits.

**Worked example.** LRU with 3 frames: 1, 2, 3, 2, 4, 2, 5, 2, 3, 4. Faults: 1, 2, 3, 4 (removes 1), 5 (removes 3), 3 (removes 4), 4 (removes 5): **7**.

**Internal** fragmentation: fixed blocks and paging. **External:** variable blocks and segmentation.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q49; [December 2016](../../previous-papers/december-2016-paper-2.md) Q37; [July 2018](../../previous-papers/july-2018-paper-2.md) Q56, Q57, Q58; [November 2021](../../previous-papers/sessions/november-2021.md) Q71, Q79; [December 2023](../../previous-papers/sessions/december-2023.md) Q18; [June 2025](../../previous-papers/sessions/june-2025.md) Q62.

## Rows or columns first? Page faults, worked

```c
int a[8][64];                  // stored row by row
for (i...) for (j...) a[i][j]  // row order
for (j...) for (i...) a[i][j]  // column order
```

Let one page hold 64 integers, so each row fills a page. There are only 2 free frames.

- **Row order:** one fault for each row: **8** faults.
- **Column order:** each step goes to another page: 8 × 64 = **512** faults.

The same work, 64 times more faults. Go through arrays in the order in which they are stored.

**Fewest frames for a process** is set by the **instruction set**: all pages that one instruction may touch must fit.

**Thrashing** comes when **too many** programs run with too few frames each.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q47; [June 2023](../../previous-papers/sessions/june-2023.md) Q91, Q92, Q93, Q94, Q95; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q82.

## Page tables for very large memories

| Kind | Idea |
|---|---|
| Hierarchical | A page table of page tables. Too many levels for 64 bits |
| Hashed | The page number is hashed to find its entry |
| Clustered | Each hashed entry covers several pages; good for **sparse** addresses |
| Inverted | One entry for each real **frame**, for all processes together |

**Worked example.** 32-bit addresses, 4 KB pages, 4-byte entries: 2²⁰ pages, so the table takes **4 MB**.

**Swap time:** = 20 MB at 40 MB/s with 10 ms delay: 510 ms one way, 1020 ms out and in.

**With page faults:** average = (1 − p) × memory time + p × fault time. Example: 100 ns, 10 ms, p = 1 in 10,000: about 1100 ns.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q71, Q77, Q79; [December 2024](../../previous-papers/sessions/december-2024.md) Q47; [June 2025](../../previous-papers/sessions/june-2025.md) Q56, Q62.

## Which page is best to throw out?

| Used lately | Changed | Class |
|---|---|---|
| 0 | 0 | Best to remove |
| 0 | 1 | Must be written to disk first |
| 1 | 0 | Probably needed soon |
| 1 | 1 | Worst: needed soon and must be written |

**Demand cleaning:** write a changed page only when it is chosen for removal. **Precleaning:** write changed pages in groups beforehand.

**Internal gap:** = a 37 KB process with 4 KB pages needs 10 pages, so 3 KB is wasted.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q80; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q70; [December 2023](../../previous-papers/sessions/december-2023.md) Q70.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q37: TLB 30 ns, memory 90 ns, hit ratio 70%.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q49: 64 pages and 32 frames of 512 bytes.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q56: Statements about fragmentation.
- Q57: What must a page table entry contain?
- Q58: LRU, 3 frames: 1, 2, 3, 2, 4, 2, 5, 2, 3, 4.

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/05-memory-management.md), in the style of the exam.

---

[Previous: Deadlocks](../unit-05/06-deadlocks.md) · [Next: Storage and files](../unit-05/08-storage-and-files.md)
