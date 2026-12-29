# Memory management

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Sharing memory: allocation, paging, segmentation, demand paging, page replacement, thrashing*

**In this lesson:** the basics; Swapping and contiguous allocation; Paging: address arithmetic; Segmentation, worked; Demand paging and its cost; Page replacement, worked three ways; Frame allocation, thrashing and memory-mapped files.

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

## Page replacement, worked three ways

Pages 7, 0, 1, 2, 0, 3, 0, 4, 2, 3 with 3 frames.

| | 7 | 0 | 1 | 2 | 0 | 3 | 0 | 4 | 2 | 3 | Faults |
|---|---|---|---|---|---|---|---|---|---|---|---|
| FIFO | F | F | F | F | | F | F | F | F | F | 9 |
| LRU | F | F | F | F | | F | | F | F | F | 8 |
| Optimal | F | F | F | F | | F | | F | | | 6 |

LRU is a good, practical guess at Optimal. True LRU is costly, so systems use the **clock (second chance)** method: a page used recently gets one more chance.

## Frame allocation, thrashing and memory-mapped files

**Equal** allocation gives everyone the same. **Proportional** gives by size: 62 free frames for processes of 10 and 127 pages gives about 4 and 57. **Global** replacement may take a frame from others; **local** may not.

**Working set:** the pages used in the last Δ steps. If the working sets of all processes together exceed the memory, pause one.

**Memory-mapped file:** a file appears as part of memory, so reading a variable reads the file. Two processes can share it.

---

[Previous: Deadlocks](../unit-05/06-deadlocks.md) · [Next: Storage and files](../unit-05/08-storage-and-files.md)
