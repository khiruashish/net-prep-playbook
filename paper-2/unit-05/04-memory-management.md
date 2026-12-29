# Memory management

[Back to Unit 5](../05-system-software-operating-system.md)

**Syllabus covered:** contiguous allocation; swapping; paging; segmentation; demand paging; page replacement; allocation of frames; thrashing; memory-mapped files.

## Logical and physical addresses

**Start here.** Each program believes that it owns memory from 0. The *memory management unit* changes each logical address into a physical one while the program runs.

The simplest way uses two registers: if address < **limit**, physical = address + **base**. If not, trap.

## Contiguous allocation

| Fragmentation | Where the waste is | In |
|---|---|---|
| Internal | Inside a given block | Fixed partitions, paging |
| External | Between blocks; enough in total, but in pieces | Variable partitions, segmentation |

| Fit | Choose | Note |
|---|---|---|
| First | The first hole that is large enough | Fast |
| Best | The smallest that is large enough | Leaves tiny holes |
| Worst | The largest | Usually the poorest |

**Worked example.** Holes 100, 500, 200, 300, 600; requests 212, 417, 112, 426.

- First fit: 212 → 500, 417 → 600, 112 → the 288 left of the 500, 426 → **waits**.
- Best fit: 212 → 300, 417 → 500, 112 → 200, 426 → 600. **All fit.**

**Compaction** moves processes together. It needs run-time binding. **Swapping** moves whole processes to disk and back.

## Paging

**Start here.** Cut the program into equal *pages* and memory into equal *frames*. Any page can go in any free frame, so there is no external fragmentation. A **page table** remembers where each went.

```mermaid
flowchart LR
  A["Logical address: page p, offset d"] --> T{"p in TLB?"}
  T -->|Yes| F["frame f"]
  T -->|No| PT[Page table in memory] --> F
  F --> P["Physical address: f, d"]
```

**Worked example.** Page size 1 KB, logical address 2,300. Page = 2300 div 1024 = **2**; offset = 2300 − 2048 = **252**. If page 2 is in frame 5: 5 × 1024 + 252 = **5,372**. The offset never changes.

**Sizes.** 32-bit address, 4 KB pages, 4-byte entries: 12 offset bits, 2²⁰ pages, so the table takes **4 MB** for each process.

| Answer to large tables | Idea |
|---|---|
| Multilevel | Page the page table: 10 + 10 + 12 bits |
| Hashed | Hash of the page number |
| Inverted | One entry per **frame** for the whole system |

**Effective access time** with TLB time t, memory m, hit rate h: h(t + m) + (1 − h)(t + 2m). For t = 20, m = 100, h = 0.8: 96 + 44 = **140 ns**. With k levels a miss costs t + (k + 1)m.

**Best page size** = √(2 × process size × entry size). It balances the table size against internal waste, which is about half a page per process.

## Segmentation

Divide by *meaning*: code, stack, data. A segment has its own length.

| | Paging | Segmentation |
|---|---|---|
| Size | Equal | Different |
| Seen by the programmer | No | Yes |
| Fragmentation | Internal | External |
| Table entry | Frame | Base and limit |

*Example.* Segment 2 has base 4300 and limit 400. Address (2, 53) is **4353**. Address (2, 450) is a **trap**. Segments can themselves be paged.

## Demand paging

**Start here.** Load a page only when it is touched. A 1 GB program can then run in 100 MB.

```mermaid
flowchart TD
  A[Access a page] --> V{In memory?}
  V -->|Yes| U[Use it]
  V -->|No: page fault| O[Trap to the OS]
  O --> F{Free frame?}
  F -->|No| R["Choose a victim; write it if dirty"]
  F -->|Yes| L[Read the page from disk]
  R --> L
  L --> T[Update the table, restart the instruction]
  T --> A
```

**Time** = (1 − p) × memory + p × fault time. For 200 ns, 8 ms and p = 1/1000: about **8.2 µs**, 40 times slower. So faults must be very rare.

**Copy-on-write:** after fork, both share pages until one writes.

## Page replacement

Reference string 1 2 3 4 1 2 5 1 2 3 4 5:

| Method | Faults, 3 frames | Faults, 4 frames |
|---|---|---|
| FIFO | 9 | 10 |
| LRU | 10 | 8 |
| Optimal | 7 | 6 |

**Belady's anomaly:** with FIFO, *more* frames gave *more* faults here. LRU and optimal are **stack algorithms** and never do this.

| Method | Removes | Note |
|---|---|---|
| FIFO | The oldest | Simple |
| Optimal | The one not needed for longest | Impossible in practice; a yardstick |
| LRU | The one not used for longest | Needs hardware help |
| Second chance (clock) | FIFO, but skips pages with reference bit 1 and clears it | Good approximation of LRU |

**Least possible faults** = number of *different* pages in the string.

## Frames and thrashing

- **Allocation:** equal, or proportional to size. *Example:* 62 frames for processes of 10 and 127 pages: 10/137 × 62 = **4** and 127/137 × 62 = **57**.
- **Global** replacement may take frames from others; **local** only from itself.
- **Thrashing:** too many processes, too few frames. All wait for pages, CPU use falls, the OS admits more processes, and it gets worse.
- **Cures:** the **working set** (pages used in the last Δ references; suspend a process if the sum is above memory), or control the page-fault *frequency*.

*Working set.* For … 2 6 1 5 7 7 7 7 5 1 with Δ = 10 it is {1, 2, 5, 6, 7}, size **5**.

## Memory-mapped files

A file is mapped to a range of addresses. Reading memory then reads the file through page faults. It avoids copying, and two processes can share it. In Java: `FileChannel.map`.

**Kernel memory:** the *buddy system* (sizes are powers of 2) and *slab allocation* (caches of equal objects).

**Expert note.** Loop order matters. For an `int a[128][128]` with rows of one page each and few frames, going row by row gives 128 faults. Going column by column can give 128 × 128 = **16,384**.

## Check yourself

1. Logical address space of 16 pages of 2 KB. How many bits has an address?
2. t = 10 ns, m = 80 ns, h = 0.9. Find the effective access time.
3. Can segmentation without paging have internal fragmentation?
4. Which algorithm shows Belady's anomaly?

<details>
<summary>Show answers</summary>

1. **15**. 4 + 11.
2. **98 ns**. 0.9 × 90 + 0.1 × 170.
3. **No**; it has external fragmentation.
4. **FIFO**.

</details>
