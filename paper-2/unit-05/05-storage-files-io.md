# Storage, files and input-output

[Back to Unit 5](../05-system-software-operating-system.md)

**Syllabus covered:** mass-storage and disk structure; disk scheduling and management; RAID; access methods; directory structure; mounting; sharing; file-system structure; allocation methods; free-space management; recovery; I/O hardware, interface and kernel subsystem.

## Disk structure

**Start here.** A disk is a stack of spinning plates. The arm moves to the track (*seek*), waits for the sector to turn (*rotation*), then reads (*transfer*).

> Time = seek + ½ rotation + transfer

**Worked example.** Seek 5 ms, 6,000 rpm, 500 sectors a track, read 1 sector. One turn is 10 ms. 5 + 5 + 10/500 = **10.02 ms**. The mechanical part is nearly all of it.

**Capacity** = surfaces × tracks × sectors × bytes. A **cylinder** is the same track on all surfaces.

An **SSD** has no moving parts: no seek time. It must erase a whole block before rewriting, and cells wear out, so it uses *wear levelling*.

## Disk scheduling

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

## RAID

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

## Files and directories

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

## Inside a file system

```mermaid
flowchart TD
  A[Application] --> L["Logical file system: names, directories, inodes"]
  L --> O["File organisation: logical to physical blocks"]
  O --> B[Basic file system: buffers and cache]
  B --> D[Device driver]
  D --> H[(Disk)]
```

### Allocation methods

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

### Free space

- **Bit vector:** one bit per block. A 1 TB disk with 4 KB blocks needs 2²⁸ bits = **32 MB**.
- **Linked list, grouping, counting** (start block and length).

**Directory implementation:** a linear list is simple but slow; a hash table is fast.

### Efficiency and recovery

- A buffer cache, read-ahead and delayed writes improve speed.
- After a crash, `fsck` compares directories with blocks. **Journaling** (ext4, NTFS) writes the change to a log first, so recovery is fast. **Copy-on-write** systems (ZFS, Btrfs) never overwrite old data.

## I/O systems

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

## Check yourself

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
