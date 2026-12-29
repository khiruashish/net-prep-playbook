# Memory hierarchy

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Small fast memory near, big slow memory far: cache mapping, virtual memory, associative memory*

**In this lesson:** the basics; Main memory and memory chips; Auxiliary memory; Associative memory; Cache mapping, all three worked; Misses, replacement and writing; Virtual memory and memory management hardware; Ways to state memory performance; Ordering the storage hierarchy; Tag, line and word bits, worked.

**Exam weight:** 26 questions in 14 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

Fast memory is costly and small. Cheap memory is big and slow. So computers use layers: **registers → cache → main memory (RAM) → disk**. It is like keeping today's books on your desk, others on a shelf and the rest in a library.

This works because of **locality**: programs reuse the same data soon (**temporal**) and nearby data next (**spatial**).

A **hit** means the data was found in the cache. A **miss** means we must go to main memory.

**Worked example.** Hit rate 90%, cache 10 ns, memory 100 ns. If a miss checks the cache and then memory: average = 10 + 0.1 × 100 = 20 ns.

**Cache mapping:**

- **Direct:** each block has one fixed line: block number mod number of lines. Simple, but clashes happen.
- **Fully associative:** any block goes anywhere. Flexible, but costly to search.
- **Set associative:** a fixed set, any place inside it. A middle path.

**Worked example.** Cache of 1024 lines, 16-byte blocks, 32-bit address, direct mapping: offset 4 bits, line 10 bits, tag 32 − 14 = 18 bits.

**Write-through** updates memory every time. **Write-back** updates it only when the block leaves the cache.

**Virtual memory** lets a program use more memory than the RAM has, by keeping some pages on disk. The **TLB** is a small cache for page addresses. **Associative memory** is searched by content, not by address.

**Exam tip.** RAM loses data without power. **SRAM** (used in cache) is faster; **DRAM** (used in main memory) needs refreshing.

**Quick check.** In direct mapping with 8 lines, where does block 21 go?

<details>
<summary>Show the answer</summary>

21 mod 8 = line 5.

</details>

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q45; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q45; [December 2023](../../previous-papers/sessions/december-2023.md) Q45.

## Main memory and memory chips

**SRAM** keeps a bit in about 6 transistors: fast, costly, used in cache. **DRAM** keeps it as a charge that leaks, so it must be **refreshed**: slower, cheap, used as main memory.

**Interleaving** spreads addresses over several modules. In **low-order interleaving** neighbouring words lie in different modules, so they can be read almost together.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q3; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q44; [June 2026](../../previous-papers/sessions/june-2026.md) Q71.

## Auxiliary memory

Disks and SSDs keep data without power. **Magnetic disk:** direct access. **Magnetic tape:** sequential access, still used for backup. **Optical disc** and **flash (SSD)** are others. The time for a disk = seek + rotation + transfer.

## Associative memory

Ordinary memory asks "what is in box 5?". **Associative (content-addressable) memory** asks "which box holds 'Ravi'?" and checks all boxes at the same moment. A **key register** picks which bits to compare and a **match register** marks the boxes that match. It is fast but costly, so it is used for small jobs such as the TLB.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q12.

## Cache mapping, all three worked

Memory address 32 bits, cache 16 KB, block 16 bytes. Lines = 16 KB ÷ 16 = 1024.

| Mapping | Tag | Line or set | Offset |
|---|---|---|---|
| Direct | 18 | 10 (line) | 4 |
| 4-way set associative | 20 | 8 (256 sets) | 4 |
| Fully associative | 28 | 0 | 4 |

Offset = log₂ 16 = 4. For 4-way, 1024/4 = 256 sets = 2⁸. The tag is what is left of 32.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q11.

## Misses, replacement and writing

**Three kinds of miss:** **compulsory** (first time), **capacity** (cache too small), **conflict** (too many blocks want the same place).

**Replacement:** LRU, FIFO or random. Direct mapping has no choice to make.

**Writing:** **write-through** changes memory every time. **Write-back** marks the block with a **dirty bit** and writes it later. On a write miss, **write-allocate** brings the block in and **no-write-allocate** does not.

**Worked example.** Two cache levels: L1 hit 90% at 1 ns; L2 catches 80% of the rest at 10 ns; memory 100 ns. Average = 1 + 0.1 × (10 + 0.2 × 100) = 1 + 0.1 × 30 = **4 ns**.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q79.

## Virtual memory and memory management hardware

The program uses **virtual addresses**. The **MMU** changes them to real ones with a **page table**, and the **TLB** remembers recent answers.

**Worked example.** Virtual address 32 bits, page 4 KB = 2¹². Pages = 2²⁰. With 4-byte entries the page table is 4 MB for each process. This is why **multilevel** page tables are used.

Protection bits in each entry say read, write or execute, so one program cannot spoil another.

## Ways to state memory performance

- **Hit ratio** = hits ÷ all requests. **Miss ratio** = 1 − hit ratio.
- **Hit time** and **miss penalty.** **Average time** = hit time + miss ratio × miss penalty.
- **Latency:** time to the first word. **Transfer rate (bandwidth):** data per second after that.
- **Cache trace:** a list of addresses used to test a cache design.

**Two formulas, read the question carefully:**

| Memory is asked | Average time |
|---|---|
| Only after a miss (hierarchical) | h × Tc + (1 − h)(Tc + Tm) |
| At the same time (simultaneous) | h × Tc + (1 − h) × Tm |

**Worked example.** h = 0.4, Tc = 15, Tm = 120. Hierarchical: 6 + 0.6 × 135 = 87 ns. Simultaneous: 6 + 72 = 78 ns.

The **CMOS** chip on a motherboard is a small RAM kept alive by a battery; it holds the date and set-up values.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q52, Q91, Q98; [December 2018](../../previous-papers/sessions/december-2018.md) Q19; [December 2023](../../previous-papers/sessions/december-2023.md) Q29; [December 2024](../../previous-papers/sessions/december-2024.md) Q12; [June 2026](../../previous-papers/sessions/june-2026.md) Q66.

## Ordering the storage hierarchy

| | Quickest and smallest → slowest and largest |
|---|---|
| Order | Registers, L1, L2, L3, main memory, SSD, magnetic disk, optical disc, tape |

Access time, size and cheapness all **grow** downwards.

**DRAM refresh overhead, worked:** 4096 rows are refreshed every 64 ms and each row takes 50 ns. 4096 × 50 ns = 0.2048 ms. Overhead = 0.2048/64 = **0.32%**.

**Two ways to read a hit-ratio question:** if the memory time is given as the time for a **miss in total**, average = h × Tc + (1 − h) × Tmiss.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q5; [June 2023](../../previous-papers/sessions/june-2023.md) Q87; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q33; [December 2024](../../previous-papers/sessions/december-2024.md) Q18; [June 2026](../../previous-papers/sessions/june-2026.md) Q66, Q74.

## Tag, line and word bits, worked

**Worked example.** Byte-addressed memory of 2¹⁵ bytes, blocks of 16 bytes, direct-mapped cache with 64 lines.

1. Word: 16 = 2⁴: **4** bits.
2. Line: 64 = 2⁶: **6** bits.
3. Tag: 15 − 6 − 4 = **5** bits.

**Dirty bit:** the page or block was changed after loading, so it must be written back. **Mapping:** the way main memory blocks are placed in the cache.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q71; [November 2020](../../previous-papers/sessions/november-2020.md) Q5; [September 2022](../../previous-papers/sessions/september-2022.md) Q9; [June 2025](../../previous-papers/sessions/june-2025.md) Q6.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q2: Which is *incorrect* for virtual memory?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q52: Hit ratio 0.40, memory 15 ns, secondary 120 ns.
- Q91: What kind of chip is the motherboard's "CMOS"?
- Q98: Which is not a cache mapping?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/02-memory-hierarchy.md), in the style of the exam.

---

[Previous: Input-output organization](../unit-02/10-input-output-organization.md) · [Next: Multiprocessors](../unit-02/12-multiprocessors.md)
