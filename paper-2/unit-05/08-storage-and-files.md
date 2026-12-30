# Storage and files

[Unit 5: System Software and Operating System](../05-system-software-operating-system.md)

*Disk scheduling, disk structure, file access, directories, allocation methods, free space*

**Exam weight:** 35 questions in 15 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

A hard disk has spinning plates. Each has circular **tracks**, cut into **sectors**. Tracks at the same position on all plates form a **cylinder**.

**Access time = seek time** (move the arm) **+ rotational delay** (wait for the sector) **+ transfer time**.

**Worked example.** 6000 turns per minute = 100 per second, so one turn takes 10 ms. Average rotational delay is half: 5 ms.

**Disk scheduling** orders the requests to move the arm less:

- **FCFS:** in arrival order. **SSTF:** nearest first (may starve far ones).
- **SCAN (elevator):** go to one end, then back. **C-SCAN:** serve one way only, then jump back.
- **LOOK / C-LOOK:** the same, but turn at the last request instead of the end.

**Worked example.** Head at 50; requests 82, 170, 43, 140. FCFS: 32 + 88 + 127 + 97 = 344. SSTF: 50→43→82→140→170 = 7 + 39 + 58 + 30 = 134.

**File access:** **sequential** (in order, like a tape), **direct** (jump anywhere) and **indexed**. **Directories:** single-level, two-level, tree and graph.

**File allocation:**

- **Contiguous:** all together. Fast, but causes external fragmentation.
- **Linked:** each block points to the next. No gaps, but no quick jump. **FAT** keeps these links in a table.
- **Indexed:** one block lists all the others. UNIX **inodes** use this with direct and indirect pointers.

**Free space:** **bit vector** (one bit per block), linked list, grouping.

**RAID** joins disks: **0** stripes (fast, no safety), **1** mirrors, **5** spreads parity.

**Exam tip.** SSDs have no moving arm, so seek time does not matter.

**Quick check.** Which allocation gives the fastest direct access but causes external fragmentation?

<details>
<summary>Show the answer</summary>

Contiguous.

</details>

### Disk capacity and transfer time

**Worked example.** 4 surfaces, 1000 tracks each, 100 sectors per track, 512 bytes per sector: 4 × 1000 × 100 × 512 = 204,800,000 bytes ≈ 205 MB.

**Worked example.** 7200 turns per minute = 120 per second, so 8.33 ms per turn and 4.17 ms average wait. Reading 1 of 100 sectors takes 0.083 ms. With a 5 ms seek, the total ≈ **9.25 ms**, nearly all of it waiting.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q18; [November 2020](../../previous-papers/2020.md?id=november-2020) Q91, Q92, Q93, Q94, Q95; [September 2022](../../previous-papers/2022.md?id=september-2022) Q8.

### All disk scheduling methods on one example

Requests 98, 183, 37, 122, 14, 124, 65, 67. Head at 53. Tracks 0 to 199.

![Head movement for FCFS, SSTF and LOOK on the same requests, starting at track 53](../../assets/diagrams/disk-scheduling.svg)

*Read from top to bottom. A long sideways line is a long head movement.*

| Method | Path | Movement |
|---|---|---|
| FCFS | In the order given | 640 |
| SSTF | 65, 67, 37, 14, 98, 122, 124, 183 | 236 |
| SCAN (towards 0) | 37, 14, 0, 65, …, 183 | 236 |
| LOOK (towards 0) | 37, 14, 65, …, 183 | 208 |
| C-SCAN (upwards) | 65, …, 183, 199, 0, 14, 37 | 382 |
| C-LOOK (upwards) | 65, …, 183, 14, 37 | 322 |

C-SCAN and C-LOOK here count the return jump.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q41; [November 2020](../../previous-papers/2020.md?id=november-2020) Q16; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q19; [June 2023](../../previous-papers/2023.md?id=june-2023) Q78; [December 2023](../../previous-papers/2023.md?id=december-2023) Q17; [December 2024](../../previous-papers/2024.md?id=december-2024) Q27; [June 2025](../../previous-papers/2025.md?id=june-2025) Q98, Q100; [June 2026](../../previous-papers/2026.md?id=june-2026) Q93.

### RAID levels

![RAID 0, 1 and 5: where the data and parity blocks go](../../assets/diagrams/raid-levels.svg)

| Level | Idea | Disks for 4 disks of data | Survives |
|---|---|---|---|
| 0 | Striping | 4 | Nothing |
| 1 | Mirror | 8 | One in each pair |
| 4 | Parity on one disk | 5 | Any one |
| 5 | Parity spread around | 5 | Any one |
| 6 | Two parities | 6 | Any two |

**Worked example.** Parity is XOR. Data 1011 and 0110 give parity 1101. If the first disk is lost: 0110 ⊕ 1101 = 1011. It is back.

### Directories, mounting and sharing

**Single-level:** one list; names clash. **Two-level:** one list for each user. **Tree:** folders in folders. **Acyclic graph:** one file in two folders through **links**. A **hard link** is another name for the same file. A **soft link** is a note saying where it is; if the file is deleted, the note leads nowhere.

```mermaid
flowchart TD
  N0["Root"] --> N1
  N1["home"] --> N2
  N2["ashish"] --> N3
  N3["notes.txt"]
```

**Mounting** joins a disk to a folder of the tree, such as a pen drive at /media/usb. **Sharing** needs an owner, a group and permissions.

### Allocation methods, worked

**Worked example.** Block 4 KB, block address 4 bytes, inode with 12 direct pointers, 1 single, 1 double and 1 triple indirect. Pointers per block = 4096/4 = 1024.

- Direct: 12 × 4 KB = 48 KB
- Single: 1024 × 4 KB = 4 MB
- Double: 1024² × 4 KB = 4 GB
- Triple: 1024³ × 4 KB = 4 TB

| | Contiguous | Linked | Indexed |
|---|---|---|---|
| Direct access | Quick | Slow | Quick |
| Growing a file | Hard | Easy | Easy |
| Waste | External gaps | Pointers | Index block |

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q72; [December 2023](../../previous-papers/2023.md?id=december-2023) Q52.

### Free space, efficiency and recovery

**Bit vector:** 0011… one bit for each block. Example: A 1 TB disk with 4 KB blocks has 2²⁸ blocks, so the map needs 2²⁸ bits = 32 MB.

**Linked list**, **grouping** and **counting** (first free block + how many) are others.

**Buffer cache** keeps recent blocks in memory. **Read-ahead** fetches the next ones early. After a crash a **consistency checker** (fsck) repairs the structure. A **journal** writes the plan first, so repair is quick.

### I/O hardware and the kernel I/O subsystem

A **controller** runs the device, and a **device driver** is the program that knows how to talk to it. **Block devices** (disk) move blocks. **Character devices** (keyboard) move single characters.

```mermaid
flowchart TD
  N0["Program"] --> N1
  N1["Kernel I/O subsystem: buffer, cache, spool"] --> N2
  N2["Device driver"] --> N3
  N3["Controller"] --> N4
  N4["Device"]
```

The kernel offers: **scheduling** (order), **buffering** (hold data between fast and slow), **caching** (keep a copy), **spooling** (queue print jobs on disk) and error handling.

### Files on tape: the best order

On a tape you must pass all earlier files. If all are used equally often, store them **shortest first**.

**Worked example.** Lengths 10, 5, 3. In that order the reading times are 10, 15, 18: average 14.3. Shortest first: 3, 8, 18: average **9.67**.

If they are used with different chances, sort by length ÷ chance, smallest first.

**C-SCAN** goes to the end and returns **without** serving on the way back.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q50; [November 2017](../../previous-papers/november-2017-paper-2.md) Q37, Q38.

### Linked allocation and seek facts

**Linked allocation:** no external gaps; a file can grow; but jumping to block n means reading all before it, so **random access is slow**. The pointer takes a few bytes, so the data in a block is not a power of 2. A **FAT** in memory cures the slow jumps.

**SSTF with ties:** follow the rule in the question.

**Worked example.** Head 20; requests 6, 30, 22, 14. SSTF: 22 (2), then 14 and 30 are both 8 away. If you go up first: 30 (8), 14 (16), 6 (8): total 34.

**Seek time** depends on how far the arm must move and on its inertia: it has to start and stop.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q16; [June 2025](../../previous-papers/2025.md?id=june-2025) Q99; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q83; [June 2026](../../previous-papers/2026.md?id=june-2026) Q86, Q93.

### Layers of a file system; largest file; tape

**From program to device:** application → logical file system (names, rights) → file organisation module (logical to physical blocks) → basic file system (commands) → I/O control (drivers) → device.

**Largest file with an inode, worked:** blocks of 1 KB, addresses of 4 bytes, so 256 addresses in a block. 12 direct: 12 KB. Single indirect: 256 KB. Double indirect: 256 × 256 KB = 64 MB. Total about **64.3 MB**.

**Tape, worked:** 100 inches/s, 1000 bytes/inch, 50,000 bytes in blocks of 1000 with a gap of 0.5 inch. Data 50 inches, 50 gaps 25 inches: 75 inches: **0.75 s**. A larger blocking factor means fewer gaps.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q17; [September 2022](../../previous-papers/2022.md?id=september-2022) Q64; [June 2025](../../previous-papers/2025.md?id=june-2025) Q19.

### RAID levels to match; SCAN and LOOK

| Level | Key phrase |
|---|---|
| 0 | Striping only |
| 1 | Mirror; good for log files |
| 2 | Memory-style error-correcting code |
| 3 | Bit-interleaved parity |
| 4 | Block-interleaved parity, one parity disk |
| 5 | Block-interleaved, **distributed** parity |
| 6 | P + Q, survives two failures |

**Worked example.** Head 50, moving up, tracks 0–199, requests 10, 40, 70, 120. **C-LOOK:** 50 → 120, jump to 10, → 40: 70 + 110 + 30 = 210. **C-SCAN:** 50 → 199, 0, → 40: 149 + 199 + 40 = 388.

Some books do not count the jump: read the question.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q15, Q80; [June 2023](../../previous-papers/2023.md?id=june-2023) Q46; [December 2024](../../previous-papers/2024.md?id=december-2024) Q41; [June 2025](../../previous-papers/2025.md?id=june-2025) Q64, Q96, Q97.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Disk structure

**Start here.** A disk is a stack of spinning plates. The arm moves to the track (*seek*), waits for the sector to turn (*rotation*), then reads (*transfer*).

> Time = seek + ½ rotation + transfer

**Worked example.** Seek 5 ms, 6,000 rpm, 500 sectors a track, read 1 sector. One turn is 10 ms. 5 + 5 + 10/500 = **10.02 ms**. The mechanical part is nearly all of it.

**Capacity** = surfaces × tracks × sectors × bytes. A **cylinder** is the same track on all surfaces.

An **SSD** has no moving parts: no seek time. It must erase a whole block before rewriting, and cells wear out, so it uses *wear levelling*.

### Disk scheduling

Requests 82, 170, 43, 140, 24, 16, 190. Head at 50, moving to larger numbers, disk 0 to 199.

| Method | Order served | Head movement |
|---|---|---|
| FCFS | 82, 170, 43, 140, 24, 16, 190 | **642** |
| SSTF | 43, 24, 16, 82, 140, 170, 190 | **208** |
| SCAN | 82, 140, 170, 190, 199, 43, 24, 16 | **332** |
| C-SCAN | 82, 140, 170, 190, 199, 0, 16, 24, 43 | **391** |
| LOOK | 82, 140, 170, 190, 43, 24, 16 | **314** |
| C-LOOK | 82, 140, 170, 190, 16, 24, 43 | **341** |

| Method | Point |
|---|---|
| FCFS | Fair, slow |
| SSTF | Nearest first; far requests may starve |
| SCAN (lift) | To the end, then back |
| C-SCAN | To the end, jumps to 0, serves in one direction only: more even waiting |
| LOOK, C-LOOK | As SCAN and C-SCAN, but turn at the last request |

**Trap.** Books differ about counting the return jump in C-SCAN. Read what the question says.

**Management:** low-level formatting (sectors), partitions, logical formatting (file system), boot block, bad blocks (spare sectors).

### RAID

**Start here.** Several disks work as one: for speed, for safety, or both.

| Level | Method | Useful space (n disks) | Survives |
|---|---|---|---|
| 0 | Striping | n | **No** failure |
| 1 | Mirroring | n/2 | 1 disk in each pair |
| 2 | Bits, Hamming code | – | 1 (not used today) |
| 3 | Bytes, one parity disk | n − 1 | 1 |
| 4 | Blocks, one parity disk | n − 1 | 1; the parity disk is a bottleneck |
| **5** | Blocks, parity **spread** | n − 1 | 1 |
| 6 | Two parities | n − 2 | **2** |
| 10 | Stripe of mirrors | n/2 | 1 in each pair |

**Parity is XOR.** Data 1010, 0110, 1100 have parity 0000. If the second disk fails: 1010 ⊕ 1100 ⊕ 0000 = **0110**, recovered.

A small write in RAID 5 costs **4** I/Os: read old data and old parity, write new data and new parity. **RAID is not a backup:** a wrong delete is copied at once.

### Files and directories

| Access | How |
|---|---|
| Sequential | One after another; tape, logs |
| Direct | Any block by number |
| Indexed | Through an index |

| Directory | Note |
|---|---|
| Single level | All names must differ |
| Two level | One for each user |
| Tree | Folders in folders |
| Acyclic graph | Sharing by links |
| General graph | Cycles possible; needs garbage collection |

**Hard link:** another name for the same inode; the file lives until the last name is removed. **Symbolic link:** a small file with a path; it breaks if the target is deleted, but can cross file systems.

**Mounting** joins a file system to a folder of the tree. **Sharing and protection:** Unix gives r = 4, w = 2, x = 1 for owner, group and others. **754** means rwx, r-x, r--.

### Inside a file system

```mermaid
flowchart TD
  A[Application] --> L["Logical file system: names, directories, inodes"]
  L --> O["File organisation: logical to physical blocks"]
  O --> B[Basic file system: buffers and cache]
  B --> D[Device driver]
  D --> H[(Disk)]
```

#### Allocation methods

| | Contiguous | Linked | Indexed |
|---|---|---|---|
| Idea | Neighbouring blocks | Each block points to the next | One block holds all pointers |
| Direct access | Yes | **No** | Yes |
| External fragmentation | **Yes** | No | No |
| Growing | Hard | Easy | Easy up to the limit |
| Weak point | Finding space | One bad pointer loses the rest | Index space for small files |

**FAT** is linked allocation with all the pointers kept in one table.

**Unix inode.** 12 direct pointers, then single, double and triple indirect. For 4 KB blocks and 4-byte pointers, one block holds 1,024 pointers:

| Part | Size |
|---|---|
| 12 direct | 48 KB |
| Single | 4 MB |
| Double | 4 GB |
| Triple | **4 TB** |

#### Free space

- **Bit vector:** one bit per block. A 1 TB disk with 4 KB blocks needs 2²⁸ bits = **32 MB**.
- **Linked list, grouping, counting** (start block and length).

**Directory implementation:** a linear list is simple but slow; a hash table is fast.

#### Efficiency and recovery

- A buffer cache, read-ahead and delayed writes improve speed.
- After a crash, `fsck` compares directories with blocks. **Journaling** (ext4, NTFS) writes the change to a log first, so recovery is fast. **Copy-on-write** systems (ZFS, Btrfs) never overwrite old data.

### I/O systems

| Hardware part | Job |
|---|---|
| Port, bus | Connection |
| Controller | Electronics of the device: status, control and data registers |
| Driver | Software that hides the differences |

**Kernel I/O subsystem:** scheduling, **buffering** (speeds differ), **caching** (a faster copy), **spooling** (a queue for a device that serves one job at a time, such as a printer), error handling.

| | Meaning |
|---|---|
| Block device | Disk: blocks, seek |
| Character device | Keyboard: a stream |
| Blocking call | Waits for the result |
| Non-blocking | Returns at once with what there is |
| Asynchronous | Returns at once; tells you later when all is done |

**From read() to the hardware:** check the cache → if absent, block the process → driver sets up the controller → DMA → interrupt → driver marks completion → process becomes ready.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Which RAID level with 5 disks of 1 TB gives 3 TB?
2. What is the average rotational delay at 7,200 rpm?
3. Which allocation method supports direct access without external fragmentation?
4. What does `chmod 640` allow for the group?

<details>
<summary>Show answers</summary>

1. **RAID 6**.
2. **4.17 ms**.
3. **Indexed**.
4. **Read only**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *FCFS.* The head is at track 40. Requests in order: 60, 20, 90. How far does the head move with FCFS?

- (A) 110
- (B) 120
- (C) 130
- (D) 90

<details><summary>Show answer</summary>

**(C)** 130

20 + 40 + 70 = 130.

</details>

**Q2.** *SSTF.* The head is at 40. Requests: 60, 25, 90, 10. How far does the head move with SSTF?

- (A) 80
- (B) 130
- (C) 145
- (D) 110

<details><summary>Show answer</summary>

**(D)** 110

Nearest first: 25 (15), 10 (15), then 60 (50), 90 (30). Total 110.

</details>

**Q3.** *Rotation.* A disk turns 6000 times a minute. What is the average rotational delay?

- (A) 2.5 ms
- (B) 10 ms
- (C) 5 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 5 ms

100 turns a second: 10 ms for one turn. On average, half a turn: 5 ms.

</details>

**Q4.** *RAID 5 space.* Five disks of 2 TB form RAID 5. How much data can be stored?

- (A) 6 TB
- (B) 10 TB
- (C) 5 TB
- (D) 8 TB

<details><summary>Show answer</summary>

**(D)** 8 TB

One disk's worth of space goes to parity: 4 × 2 = 8 TB.

</details>

**Q5.** *Bitmap.* A disk of 64 GB has blocks of 4 KB. How large is the free-space bitmap?

- (A) 2 MB
- (B) 4 MB
- (C) 512 KB
- (D) 16 MB

<details><summary>Show answer</summary>

**(A)** 2 MB

2³⁶/2¹² = 2²⁴ blocks, one bit each. 2²⁴/8 = 2²¹ bytes = 2 MB.

</details>

**Q6.** *File allocation.* Match each method with its main property.

| | List I | | List II |
|---|---|---|---|
| **A** | Contiguous | **I** | Very quick, but external gaps appear |
| **B** | Linked | **II** | No external gaps, but slow jumps |
| **C** | Indexed | **III** | Linked list kept in one table |
| **D** | FAT | **IV** | Quick jumps, but needs an index block |

Options:

- (A) A-II, B-III, C-IV, D-I
- (B) A-I, B-II, C-IV, D-III
- (C) A-I, B-III, C-II, D-IV
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

FAT makes the jumps of the linked method faster, because the links are together.

</details>

**Q7.** *Disk scheduling.* Which statements are true?

- **A.** SSTF can make a far request wait very long
- **B.** C-SCAN serves requests in one direction only
- **C.** LOOK always goes to the last track of the disk
- **D.** FCFS never starves a request

Options:

- (A) A, C and D only
- (B) A, B and D only
- (C) A, B and C only
- (D) A and B only

<details><summary>Show answer</summary>

**(B)** A, B and D only

LOOK turns round at the last **request**. SCAN goes to the end of the disk.

</details>

**Q8.** *Tape.* Read the assertion and the reason, then choose.

- **Assertion A:** A tape is a poor place for data that must be reached in random order.
- **Reason R:** Tapes are a cheap way to keep large backups.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The real reason for A is that a tape has to be wound past all the data in between.

</details>

**Q9.** *File sharing.* In session semantics, the writes made to an open file become visible to other users

- (A) Only after the system restarts
- (B) Immediately
- (C) Never, because shared files cannot be changed
- (D) In sessions opened after the file is closed

<details><summary>Show answer</summary>

**(D)** Under UNIX semantics, in contrast, writes are visible at once.

</details>

## Past papers

32 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 86, 93 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 83 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 19, 64, 96, 97, 98, 99, 100 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 27, 41 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 17, 52 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 46, 78 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 19 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 15, 80 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 8, 64 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 72 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 16, 17, 91, 92, 93, 94, 95 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 16, 41 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 18 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q50: SCAN from cylinder 23, moving down, 150 cylinders.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q37: Head goes to the end and returns without serving.
- Q38: Best order of files on a sequential device.
