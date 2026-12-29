# Storage and files

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Disk scheduling, disk structure, file access, directories, allocation methods, free space*

**In this lesson:** the basics; Disk capacity and transfer time; All disk scheduling methods on one example; RAID levels; Directories, mounting and sharing; Allocation methods, worked; Free space, efficiency and recovery; I/O hardware and the kernel I/O subsystem; Files on tape: the best order; Linked allocation and seek facts.

## The basics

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

## Disk capacity and transfer time

**Worked example.** 4 surfaces, 1000 tracks each, 100 sectors per track, 512 bytes per sector: 4 × 1000 × 100 × 512 = 204,800,000 bytes ≈ 205 MB.

**Worked example.** 7200 turns per minute = 120 per second, so 8.33 ms per turn and 4.17 ms average wait. Reading 1 of 100 sectors takes 0.083 ms. With a 5 ms seek, the total ≈ **9.25 ms**, nearly all of it waiting.

## All disk scheduling methods on one example

Requests 98, 183, 37, 122, 14, 124, 65, 67. Head at 53. Tracks 0 to 199.

| Method | Path | Movement |
|---|---|---|
| FCFS | In the order given | 640 |
| SSTF | 65, 67, 37, 14, 98, 122, 124, 183 | 236 |
| SCAN (towards 0) | 37, 14, 0, 65, …, 183 | 236 |
| LOOK (towards 0) | 37, 14, 65, …, 183 | 208 |
| C-SCAN (upwards) | 65, …, 183, 199, 0, 14, 37 | 382 |
| C-LOOK (upwards) | 65, …, 183, 14, 37 | 322 |

C-SCAN and C-LOOK here count the return jump.

## RAID levels

| Level | Idea | Disks for 4 disks of data | Survives |
|---|---|---|---|
| 0 | Striping | 4 | Nothing |
| 1 | Mirror | 8 | One in each pair |
| 4 | Parity on one disk | 5 | Any one |
| 5 | Parity spread around | 5 | Any one |
| 6 | Two parities | 6 | Any two |

**Worked example.** Parity is XOR. Data 1011 and 0110 give parity 1101. If the first disk is lost: 0110 ⊕ 1101 = 1011. It is back.

## Directories, mounting and sharing

**Single-level:** one list; names clash. **Two-level:** one list for each user. **Tree:** folders in folders. **Acyclic graph:** one file in two folders through **links**. A **hard link** is another name for the same file. A **soft link** is a note saying where it is; if the file is deleted, the note leads nowhere.

**Mounting** joins a disk to a folder of the tree, such as a pen drive at /media/usb. **Sharing** needs an owner, a group and permissions.

## Allocation methods, worked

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

## Free space, efficiency and recovery

**Bit vector:** 0011… one bit for each block. Example: A 1 TB disk with 4 KB blocks has 2²⁸ blocks, so the map needs 2²⁸ bits = 32 MB.

**Linked list**, **grouping** and **counting** (first free block + how many) are others.

**Buffer cache** keeps recent blocks in memory. **Read-ahead** fetches the next ones early. After a crash a **consistency checker** (fsck) repairs the structure. A **journal** writes the plan first, so repair is quick.

## I/O hardware and the kernel I/O subsystem

A **controller** runs the device, and a **device driver** is the program that knows how to talk to it. **Block devices** (disk) move blocks. **Character devices** (keyboard) move single characters.

The kernel offers: **scheduling** (order), **buffering** (hold data between fast and slow), **caching** (keep a copy), **spooling** (queue print jobs on disk) and error handling.

## Files on tape: the best order

On a tape you must pass all earlier files. If all are used equally often, store them **shortest first**.

**Worked example.** Lengths 10, 5, 3. In that order the reading times are 10, 15, 18: average 14.3. Shortest first: 3, 8, 18: average **9.67**.

If they are used with different chances, sort by length ÷ chance, smallest first.

**C-SCAN** goes to the end and returns **without** serving on the way back.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q37, Q38; [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q50.

## Linked allocation and seek facts

**Linked allocation:** no external gaps; a file can grow; but jumping to block n means reading all before it, so **random access is slow**. The pointer takes a few bytes, so the data in a block is not a power of 2. A **FAT** in memory cures the slow jumps.

**SSTF with ties:** follow the rule in the question.

**Worked example.** Head 20; requests 6, 30, 22, 14. SSTF: 22 (2), then 14 and 30 are both 8 away. If you go up first: 30 (8), 14 (16), 6 (8): total 34.

**Seek time** depends on how far the arm must move and on its inertia: it has to start and stop.

**Asked in:** [June 2026](https://ntaexampapers.com/ugc-net-computer-science-and-applications-question-paper/) Q86, Q93; [December 2025](https://ntaexampapers.com/ugc-net-computer-science-and-applications-question-paper/) Q83; June 2019 Q62 (from an unofficial copy); June 2023 Q12 (from an unofficial copy).

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q50: SCAN from cylinder 23, moving down, 150 cylinders.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q37: Head goes to the end and returns without serving.
- Q38: Best order of files on a sequential device.

---

[Previous: Memory management](../unit-05/07-memory-management.md) · [Next: Security and virtual machines](../unit-05/09-security-and-virtual-machines.md)
