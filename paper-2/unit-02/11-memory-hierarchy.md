# Memory hierarchy

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*Small fast memory near, big slow memory far: cache mapping, virtual memory, associative memory*

**Exam weight:** 26 questions in 14 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q45; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q45; [December 2023](../../previous-papers/2023.md?id=december-2023) Q45.

### Types of memory: volatile and non-volatile

**Memory** is where a computer keeps data and programs. The first question is what happens when the power goes off.

| Point | Volatile | Non-volatile |
|---|---|---|
| Without power | Data is lost | Data stays |
| Used for | Work in progress | Files, start-up program |
| Speed | Usually faster | Usually slower |
| Examples | Registers, cache, RAM | ROM, hard disk, SSD, CD, tape |

![Types of memory as a tree: volatile RAM and registers in blue, non-volatile ROM and secondary memory in pink](../../assets/diagrams/memory-types-tree.svg)

| Point | Primary memory | Secondary memory |
|---|---|---|
| The CPU | Reaches it directly | Must first copy the data to RAM |
| Size | Smaller | Larger |
| Cost for each bit | Higher | Lower |
| Other names | Main memory, internal memory | **Auxiliary memory, backing store**, external memory |
| Examples | RAM, ROM | Hard disk, SSD, CD, tape |

**Exam trap.** Primary does not always mean volatile. **ROM is primary and non-volatile.**

### Memory hierarchy diagram

![Memory hierarchy as a pyramid: registers, cache, main memory, SSD, hard disk, and optical disc and tape](../../assets/diagrams/memory-pyramid.svg)

**Going down the pyramid:** size grows, speed falls, and cost for each bit falls. The CPU also visits the lower levels less often.

**How the CPU looks for data**

```mermaid
flowchart TD
  C["CPU needs a word"] --> R["Register?"]
  R -->|No| L1["L1 cache?"]
  L1 -->|No| L2["L2 cache?"]
  L2 -->|No| L3["L3 cache?"]
  L3 -->|No| M["Main memory?"]
  M -->|No| D["SSD or hard disk"]
```

It stops at the first place that has the data. The block is then usually copied to the levels above, so the next use is quick.

**Registers are at the top.** The three asked most often are the **accumulator** (the number being worked on), the **program counter** (address of the next instruction) and the **instruction register** (the present instruction). Each one has a picture in [CPU registers](06-basic-computer-organization.md?id=every-register-explained).

### SRAM and DRAM

**RAM** (random access memory) can be read and written, and every box takes the same time to reach. It is volatile. There are two kinds.

![An SRAM cell stores a bit in two inverters that hold each other; a DRAM cell stores it as charge on a capacitor](../../assets/diagrams/sram-and-dram-cell.svg)

| Point | SRAM (static) | DRAM (dynamic) |
|---|---|---|
| A bit is kept in | A flip-flop, about 6 transistors | 1 transistor and 1 capacitor |
| Refresh | Not needed | Needed, every few milliseconds |
| Speed | Faster | Slower |
| Bits on one chip | Fewer | Many more |
| Cost for each bit | Higher | Lower |
| Used as | Cache | Main memory |

**SDRAM** works in step with the clock. **DDR** SDRAM moves data twice in each clock cycle.

### ROM, PROM, EPROM, EEPROM and flash

**ROM** (read only memory) keeps its data without power. It holds the **start-up program** (BIOS or firmware) of computers, washing machines and toys.

| Type | Full name | Who writes it | How it is erased |
|---|---|---|---|
| **Mask ROM** | Read only memory | The factory | Never |
| **PROM** | Programmable ROM | The user, **once**, by burning tiny fuses | Never |
| **EPROM** | Erasable PROM | The user, many times | **Ultraviolet light** through a window, the whole chip |
| **EEPROM** | Electrically erasable PROM | The user, many times | **Electricity**, one byte at a time |
| **Flash** | A kind of EEPROM | The user, many times | Electricity, one **block** at a time |

- **Advantages of ROM:** keeps data without power, and cannot be changed by accident.
- **Disadvantages:** slow or impossible to rewrite, and EPROM must be taken out to be erased.
- **Remember:** PROM once, EPROM by light, EEPROM by electricity.

### Cache levels: L1, L2 and L3

**Cache** is a small, fast SRAM between the CPU and main memory. It keeps copies of what was used lately.

![Cache levels in a two-core processor: each core has registers, L1 for instructions and data, and L2; L3 is shared; main memory is outside](../../assets/diagrams/cache-levels.svg)

| Level | Place | Typical size | Typical time | Shared? |
|---|---|---|---|---|
| **L1** | Inside each core | 32 to 64 KB each for instructions and data | About 1 ns | No |
| **L2** | Inside or beside each core | 256 KB to 2 MB | About 4 ns | Usually no |
| **L3** | On the same chip | Several MB and more | About 10 to 20 ns | Yes, by all cores |

L1 is often split in two: **L1 I** for instructions and **L1 D** for data, so both can be read at the same moment.

- **Advantages:** the CPU waits less, and there is less traffic to main memory.
- **Disadvantages:** costly, small, and copies in different cores must be kept the same (**cache coherence**).

**Worked example.** L1: 1 ns, 90% hits. L2: 4 ns, 80% of the rest. L3: 12 ns, 75% of what is left. Memory: 100 ns.

1. L3 and below: 12 + 0.25 × 100 = 37 ns
2. L2 and below: 4 + 0.2 × 37 = 11.4 ns
3. Average: 1 + 0.1 × 11.4 = **2.14 ns**

Without a cache it would be 100 ns.

### Ordering the storage hierarchy

| | Quickest and smallest → slowest and largest |
|---|---|
| Order | Registers, L1, L2, L3, main memory, SSD, magnetic disk, optical disc, tape |

Access time, size and cheapness all **grow** downwards.

**DRAM refresh overhead, worked:** 4096 rows are refreshed every 64 ms and each row takes 50 ns. 4096 × 50 ns = 0.2048 ms. Overhead = 0.2048/64 = **0.32%**.

**Two ways to read a hit-ratio question:** if the memory time is given as the time for a **miss in total**, average = h × Tc + (1 − h) × Tmiss.

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q5; [June 2023](../../previous-papers/2023.md?id=june-2023) Q87; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q33; [December 2024](../../previous-papers/2024.md?id=december-2024) Q18; [June 2026](../../previous-papers/2026.md?id=june-2026) Q66, Q74.

### Main memory and memory chips

**SRAM** keeps a bit in about 6 transistors: fast, costly, used in cache. **DRAM** keeps it as a charge that leaks, so it must be **refreshed**: slower, cheap, used as main memory.

**Interleaving** spreads addresses over several modules. In **low-order interleaving** neighbouring words lie in different modules, so they can be read almost together.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q3; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q44; [June 2026](../../previous-papers/2026.md?id=june-2026) Q71.

### Secondary memory: auxiliary memory and backing store

**Secondary memory**, **auxiliary memory** and **backing store** are names for the storage that keeps programs and files when the power is off. Data must be copied to RAM before the CPU can use it.

| Group | How a bit is kept | Examples |
|---|---|---|
| Magnetic | Direction of tiny magnets | Hard disk, tape, floppy, Zip |
| Optical | Pits read by a laser | CD, DVD, Blu-ray |
| Flash | Charge trapped in a transistor | SSD, pen drive, memory card |

**Three ways to reach data**

- **Sequential:** pass everything before it. Example: tape.
- **Direct:** jump near it, then wait a little. Example: disk.
- **Random:** every place takes the same time. Example: RAM.

### Hard disk: platters, tracks and sectors

![Hard disk: top view with a track and a sector, and side view with three platters, six heads and a cylinder](../../assets/diagrams/hard-disk-parts.svg)

- **Platter:** a round plate with a magnetic coat. A disk has one or more. Each platter usually has **2 surfaces**.
- **Head:** reads and writes one surface.
- **Track:** one ring on a surface.
- **Sector:** a small piece of a track, usually 512 bytes or 4 KB. It is the smallest unit read or written.
- **Cylinder:** the same track on all surfaces. The heads read a whole cylinder without moving.

**Capacity = surfaces × tracks × sectors in a track × bytes in a sector**

**Worked example.** 4 platters, 1024 tracks on each surface, 64 sectors in a track, 512 bytes in a sector.

1. Surfaces = 4 × 2 = 8
2. 8 × 1024 × 64 × 512 = 268,435,456 bytes = **256 MB**

**Exam trap.** The question may give platters or surfaces. Multiply by 2 only for **platters**, unless it says that the two outer surfaces are not used.

**Time to read = seek time + rotational delay + transfer time.** Average rotational delay is half a turn. Worked sums are in [Storage and files](../unit-05/08-storage-and-files.md?id=disk-capacity-and-transfer-time).

### Hard disk and SSD compared

![Hard disk has moving parts: spinning platter and arm. SSD has a controller and flash chips with no moving parts](../../assets/diagrams/hdd-and-ssd.svg)

| Point | Hard disk | SSD |
|---|---|---|
| Inside | Spinning platters, moving heads | Flash chips, no moving parts |
| Speed | Slower, milliseconds | Much faster |
| If dropped | Can be damaged | Safer |
| Noise and power | More | Less |
| Cost for each GB | Lower | Higher |
| Limit | Parts wear out | Each cell can be written only a limited number of times |
| Good for | Large files, backup | Operating system, programs, laptops |

### Magnetic tape, floppy disk and Zip disk

#### Magnetic tape

- **Feature:** a long plastic ribbon with a magnetic coat; **sequential** access.
- **Advantage:** very cheap for each bit, holds many terabytes, and lasts for years.
- **Disadvantage:** slow to find one item, because the tape must be wound to it.
- **Used in:** backup and archives of banks and data centres.

#### Floppy disk

- **Feature:** one thin, bendable disk in a case. The 3.5-inch size holds **1.44 MB**.
- **Advantage:** was cheap and easy to carry.
- **Disadvantage:** very small, slow and easily damaged. It is out of use now.
- **Used in:** old PCs.

**Worked example.** 2 sides × 80 tracks × 18 sectors × 512 bytes = 1,474,560 bytes, which is sold as 1.44 MB.

#### Zip disk

- **Feature:** a removable disk like a thick floppy, of 100, 250 or 750 MB.
- **Advantage:** held far more than a floppy.
- **Disadvantage:** needed its own drive, and was replaced by CDs and pen drives.
- **Used in:** backup in the 1990s.

### Optical discs: CD, DVD, Blu-ray and HVD

An **optical disc** is read with a **laser**. The surface has tiny **pits** and flat **lands** along one long spiral track.

![Reading an optical disc: a laser shines on pits and lands; a change between them is read as 1, no change as 0](../../assets/diagrams/optical-disc-reading.svg)

*From the laser's side, a pit looks like a small bump, as drawn here.*

| Disc | Full name | Laser | Usual size |
|---|---|---|---|
| **CD** | Compact disc | Infrared, 780 nm | 700 MB |
| **DVD** | Digital versatile disc | Red, 650 nm | 4.7 GB (one layer), 8.5 GB (two) |
| **BD** | Blu-ray disc | Blue-violet, 405 nm | 25 GB (one layer), 50 GB (two) |
| **HVD** | Holographic versatile disc | Green and red together | Planned for terabytes; never sold widely |

**Why does Blu-ray hold more?** Its laser has a **shorter wavelength**, so it can read smaller pits that are closer together.

**The letters after the name**

| Ending | Meaning | Examples |
|---|---|---|
| **-ROM** | Written in the factory; you can only read it | CD-ROM, DVD-ROM, BD-ROM |
| **-R** | **Recordable:** you can write it **once** | CD-R, DVD-R, BD-R |
| **-RW** or **-RE** | **Rewritable:** you can erase and write it many times | CD-RW, DVD-RW, BD-RE |

- **CD-R** uses a dye that the laser darkens for ever.
- **CD-RW** uses a metal layer that the laser can change between two states.
- **Advantages:** cheap, light, not harmed by magnets.
- **Disadvantages:** easily scratched, slower than a hard disk, small compared with an SSD.
- **Used in:** music, films, software, long-term copies.

### Associative memory

Ordinary memory asks "what is in box 5?". **Associative (content-addressable) memory** asks "which box holds 'Ravi'?" and checks all boxes at the same moment. A **key register** picks which bits to compare and a **match register** marks the boxes that match. It is fast but costly, so it is used for small jobs such as the TLB.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q12.

### Cache mapping, all three worked

Memory address 32 bits, cache 16 KB, block 16 bytes. Lines = 16 KB ÷ 16 = 1024.

![How a 32-bit address is split for direct, 4-way set associative and fully associative mapping](../../assets/diagrams/cache-address-split.svg)

![Where memory block 12 may go in a cache of 8 lines: line 4 only, set 0 only, or any line](../../assets/diagrams/cache-mapping.svg)

*Where block 12 may go in a small cache of 8 lines.*

| Mapping | Tag | Line or set | Offset |
|---|---|---|---|
| Direct | 18 | 10 (line) | 4 |
| 4-way set associative | 20 | 8 (256 sets) | 4 |
| Fully associative | 28 | 0 | 4 |

Offset = log₂ 16 = 4. For 4-way, 1024/4 = 256 sets = 2⁸. The tag is what is left of 32.

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q11.

### Tag, line and word bits, worked

**Worked example.** Byte-addressed memory of 2¹⁵ bytes, blocks of 16 bytes, direct-mapped cache with 64 lines.

1. Word: 16 = 2⁴: **4** bits.
2. Line: 64 = 2⁶: **6** bits.
3. Tag: 15 − 6 − 4 = **5** bits.

**Dirty bit:** the page or block was changed after loading, so it must be written back. **Mapping:** the way main memory blocks are placed in the cache.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q71; [November 2020](../../previous-papers/2020.md?id=november-2020) Q5; [September 2022](../../previous-papers/2022.md?id=september-2022) Q9; [June 2025](../../previous-papers/2025.md?id=june-2025) Q6.

### Misses, replacement and writing

**Three kinds of miss:** **compulsory** (first time), **capacity** (cache too small), **conflict** (too many blocks want the same place).

```mermaid
flowchart TD
  W["CPU writes a word"] --> T["Write-through: cache and memory now"]
  W --> B["Write-back: cache now, memory later"]
```

**Replacement:** LRU, FIFO or random. Direct mapping has no choice to make.

**Writing:** **write-through** changes memory every time. **Write-back** marks the block with a **dirty bit** and writes it later. On a write miss, **write-allocate** brings the block in and **no-write-allocate** does not.

**Worked example.** Two cache levels: L1 hit 90% at 1 ns; L2 catches 80% of the rest at 10 ns; memory 100 ns. Average = 1 + 0.1 × (10 + 0.2 × 100) = 1 + 0.1 × 30 = **4 ns**.

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q79.

### Ways to state memory performance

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

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q52, Q91, Q98; [December 2018](../../previous-papers/2018.md?id=december-2018) Q19; [December 2023](../../previous-papers/2023.md?id=december-2023) Q29; [December 2024](../../previous-papers/2024.md?id=december-2024) Q12; [June 2026](../../previous-papers/2026.md?id=june-2026) Q66.

### Virtual memory and memory management hardware

The program uses **virtual addresses**. The **MMU** changes them to real ones with a **page table**, and the **TLB** remembers recent answers.

```mermaid
flowchart TD
  N0["Virtual address"] --> N1
  N1["In the TLB? Use it"] --> N2
  N2["Else look in the page table"] --> N3
  N3["In RAM? Get the frame"] --> N4
  N4["Else page fault: load from disk"]
```

**Worked example.** Virtual address 32 bits, page 4 KB = 2¹². Pages = 2²⁰. With 4-byte entries the page table is 4 MB for each process. This is why **multilevel** page tables are used.

Protection bits in each entry say read, write or execute, so one program cannot spoil another.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Memory hierarchy

```mermaid
flowchart TD
  R["Registers: under 1 ns"] --> C["Cache: about 1 to 20 ns"]
  C --> M["Main memory: about 100 ns"]
  M --> S["SSD: about 100 µs"]
  S --> H["Hard disk: about 10 ms"]
```

Going down: larger, cheaper per bit, slower. It works because of **locality**: *temporal* (used again soon) and *spatial* (neighbours are used soon).

**Average access time.** With hit time h, miss rate m and miss penalty p: **h + m × p**. For 1 ns, 5%, 100 ns: **6 ns**.

**Trap.** Read the question. In *simultaneous* access, time = H·Tc + (1 − H)·Tm. In *hierarchical* access, time = H·Tc + (1 − H)(Tc + Tm).

### Cache mapping

**Start here.** The cache is smaller than memory, so where may a block go?

| Mapping | A block may go to | Theatre seats |
|---|---|---|
| Direct | One line: block mod lines | Numbered seat |
| Fully associative | Any line | Sit anywhere |
| k-way set | Any of k lines in one set: block mod sets | Numbered row, any seat |

**Worked example.** 32-bit addresses, 64 KB cache, 64-byte blocks. The cache has 1,024 lines.

| | Tag | Line or set | Offset |
|---|---|---|---|
| Direct | 16 | 10 | 6 |
| 4-way (256 sets) | 18 | 8 | 6 |
| Fully associative | 26 | – | 6 |

- **Misses (3 Cs):** compulsory (first use), capacity (cache too small), conflict (mapping). A fully associative cache has no conflict misses.
- **Write-through:** write to both. **Write-back:** write to memory only when a *dirty* block leaves.
- **On a write miss:** write-back usually goes with *write-allocate*; write-through with *no-write-allocate*.
- **Replacement:** LRU, FIFO, random. Direct mapping needs none.

### Associative memory

It is searched by **content**, not by address: "who has this tag?" All words are compared at once. It is fast but costly, and is used in the TLB and in cache tags. The *argument* register holds the search word, and the *key* register masks parts of it.

### Virtual memory

Programs use logical addresses. Hardware changes them to physical ones through a page table. The **TLB** keeps recent translations.

**Worked example.** TLB 10 ns, memory 100 ns, TLB hit rate 90%, one-level page table: 0.9 × 110 + 0.1 × 210 = **120 ns**.

More in [Unit 5](../05-system-software-operating-system.md). The memory management unit also checks protection: read, write, execute.

**Auxiliary memory.** Disk time = seek + rotational delay (half a turn on average) + transfer. At 7,200 rpm, half a turn is 60/7200/2 s = **4.17 ms**.

**Interleaving:** put neighbouring addresses in different modules, so that their accesses overlap.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A direct-mapped cache has 128 lines. In which line does block 1,000 go?
2. A 2-way cache of 32 KB has 32-byte blocks. How many sets are there?

<details>
<summary>Show answers</summary>

1. **104**. 1000 − 7 × 128.
2. **512**. 1,024 blocks ÷ 2.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Average time.* A cache answers in 4 ns with a hit rate of 95%. A miss costs 60 ns more. What is the average time?

- (A) 5 ns
- (B) 7 ns
- (C) 6.8 ns
- (D) 64 ns

<details><summary>Show answer</summary>

**(B)** 7 ns

4 + 0.05 × 60 = 7 ns.

</details>

**Q2.** *Address bits.* How many address and data lines has a 64K × 8 memory?

- (A) 6 and 8
- (B) 16 and 3
- (C) 16 and 8
- (D) 64 and 8

<details><summary>Show answer</summary>

**(C)** 16 and 8

64K = 2¹⁶ places, each with 8 bits.

</details>

**Q3.** *Chips.* How many 4K × 4 chips make a 32K × 8 memory?

- (A) 8
- (B) 4
- (C) 32
- (D) 16

<details><summary>Show answer</summary>

**(D)** 16

8 times as many words and 2 times as wide: 8 × 2 = 16.

</details>

**Q4.** *Set-associative.* A 4-way cache has 256 blocks of 16 bytes. Addresses have 24 bits. How many tag bits are there?

- (A) 16
- (B) 14
- (C) 12
- (D) 10

<details><summary>Show answer</summary>

**(B)** 14

256/4 = 64 sets: 6 bits. Offset: 4 bits. 24 − 6 − 4 = 14.

</details>

**Q5.** *Mapping.* Match each way of placing blocks with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Direct | **I** | Any line inside one set |
| **B** | Fully associative | **II** | Memory is updated when the line leaves |
| **C** | Set-associative | **III** | Any line, needs many comparators |
| **D** | Write-back | **IV** | Exactly one possible line |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-IV, B-II, C-I, D-III
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-IV, B-III, C-I, D-II

The last one is a way of writing, not of placing.

</details>

**Q6.** *Speed.* Order these from quickest to slowest.

- **A.** Magnetic disk
- **B.** L1 cache
- **C.** Main memory
- **D.** Register

Options:

- (A) D, B, C, A
- (B) C, D, B, A
- (C) A, B, C, D
- (D) C, B, D, A

<details><summary>Show answer</summary>

**(A)** D, B, C, A

The quicker a memory is, the smaller and dearer it is.

</details>

**Q7.** *RAM and ROM.* Which statements are true?

- **A.** DRAM must be refreshed
- **B.** SRAM is quicker than DRAM
- **C.** DRAM needs more transistors for each bit than SRAM
- **D.** EEPROM keeps its data without power

Options:

- (A) A only
- (B) All of them
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

A DRAM bit needs one transistor and a capacitor. An SRAM bit needs about six transistors.

</details>

**Q8.** *Locality.* Read the assertion and the reason, then choose.

- **Assertion A:** A small cache can answer most memory requests.
- **Reason R:** Cache memory is usually built from SRAM.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is locality: programs use the same and neighbouring addresses again soon.

</details>

**Q9.** *Memory interleaving.* A memory has 8 modules with low-order interleaving. Address 45 (decimal) lies in module

- (A) 6
- (B) 5
- (C) 0
- (D) 4

<details><summary>Show answer</summary>

**(B)** Low-order interleaving uses address mod 8, and 45 mod 8 = 5. Neighbouring addresses go to different modules, which suits vector processing.

</details>

**Q10.** *Volatile.* Which memory is primary **and** non-volatile?

- (A) DRAM
- (B) Cache
- (C) Hard disk
- (D) ROM

<details><summary>Show answer</summary>

**(D)** ROM

The CPU reaches ROM directly, and it keeps its data without power. A hard disk is secondary.

</details>

**Q11.** *Erasing.* Which chip is erased with ultraviolet light?

- (A) PROM
- (B) EPROM
- (C) EEPROM
- (D) Flash

<details><summary>Show answer</summary>

**(B)** EPROM

PROM cannot be erased. EEPROM and flash are erased with electricity.

</details>

**Q12.** *Cache levels.* In a usual multicore processor, which cache is shared by all the cores?

- (A) L1 I
- (B) L1 D
- (C) L3
- (D) None of them

<details><summary>Show answer</summary>

**(C)** L3

Each core has its own L1, and usually its own L2.

</details>

**Q13.** *Capacity.* A hard disk has 2 platters with both sides used, 500 tracks on each surface, 100 sectors in a track and 512 bytes in a sector. What is its capacity?

- (A) 102,400,000 bytes
- (B) 51,200,000 bytes
- (C) 25,600,000 bytes
- (D) 204,800,000 bytes

<details><summary>Show answer</summary>

**(A)** 102,400,000 bytes

4 surfaces × 500 × 100 × 512 = 102,400,000. Using 2 instead of 4 gives the common wrong answer.

</details>

**Q14.** *Cylinder.* What is a cylinder in a hard disk?

- (A) One ring on one surface
- (B) The same track on all surfaces
- (C) A group of sectors in one track
- (D) The motor that turns the platters

<details><summary>Show answer</summary>

**(B)** The same track on all surfaces

All its tracks can be read without moving the arm.

</details>

**Q15.** *Optical.* Which disc can be written only once by the user?

- (A) CD-ROM
- (B) CD-RW
- (C) DVD-RW
- (D) CD-R

<details><summary>Show answer</summary>

**(D)** CD-R

R means recordable once, RW means rewritable, and ROM is written in the factory.

</details>

**Q16.** *Blu-ray.* Why does a Blu-ray disc hold more than a DVD of the same size?

- (A) Its laser has a shorter wavelength
- (B) It spins without a motor
- (C) It uses magnets
- (D) It has no pits

<details><summary>Show answer</summary>

**(A)** Its laser has a shorter wavelength

405 nm against 650 nm: smaller pits, closer together.

</details>

**Q17.** *Access.* Which storage has sequential access?

- (A) Hard disk
- (B) RAM
- (C) Magnetic tape
- (D) ROM

<details><summary>Show answer</summary>

**(C)** Magnetic tape

To reach an item, the tape must pass all the items before it.

</details>

## Past papers

22 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 66, 71, 74 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 6, 11, 79 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 12, 18 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 33 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 29, 45 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 87 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 5, 44, 45 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 45 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 3, 9 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 5 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 12 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 19, 71 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q2: Which is *incorrect* for virtual memory?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q52: Hit ratio 0.40, memory 15 ns, secondary 120 ns.
- Q91: What kind of chip is the motherboard's "CMOS"?
- Q98: Which is not a cache mapping?
