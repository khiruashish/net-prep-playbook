# Linux and Windows

[Unit 5: System Software and Operating System](../05-system-software-operating-system.md)

*How two real systems do all of the above*

**Exam weight:** 14 questions in 9 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

Linux and Windows are like two cities. Both have roads, police and post, but one grew from a shared public plan and the other from one company's plan.

### Words you need first

| Word | Meaning |
|---|---|
| **Kernel module** | a part loaded while running |
| **Daemon** | a service in the background |
| **Shell** | the command program |
| **Registry** | the settings database of Windows |
| **HAL** | the layer that hides hardware differences |

### The whole picture

```mermaid
flowchart TD
R["Two systems"]
R --> A0["Linux"]
A0 --> B00["open source"]
A0 --> B01["modular kernel"]
A0 --> B02["everything is a file"]
R --> A1["Windows"]
A1 --> B10["one company"]
A1 --> B11["layered kernel"]
A1 --> B12["objects and handles"]
```

### Linux design principles

Many users, many tasks, UNIX-like, free and open source.

**Advantages**

- Free, stable, secure, can be changed

**Disadvantages and limits**

- Some programs and devices are not supported
- Many versions

**Where it is used**

- Servers, Android, supercomputers

### Kernel modules

Drivers and file systems added without restarting.

**Advantages**

- Small kernel, easy to extend

**Disadvantages and limits**

- A bad module can crash the kernel

### Linux processes and scheduling: the basics

fork copies, exec changes the program. Threads are tasks that share memory. The scheduler tries to give fair shares.

**Advantages**

- fork is cheap because of copy-on-write

### Linux memory management

Paging, buddy system for page frames, slab for small kernel objects, copy-on-write after fork.

**Advantages**

- Unused memory serves as a file cache

### Linux file systems, input and output

Everything looks like a file, even devices. VFS gives one interface for ext4, XFS and others. Devices are block, character or network.

**Example:** chmod 754 file: owner 7 (read, write, run), group 5, others 4.

**Advantages**

- One set of commands for files and devices

### Linux communication and networking

Signals, pipes, shared memory, semaphores, sockets. The network part has layers: socket, protocol, driver.

**Where it is used**

- Web servers, routers, cloud machines

### Windows design principles

Security, reliability, old programs keep working, many languages, different hardware.

**Advantages**

- Easy, large choice of software

**Disadvantages and limits**

- Licence cost
- Favourite target of malware
- Closed source

### Windows components

HAL, kernel, executive (memory, process, I/O, security managers) and subsystems.

**Advantages**

- HAL lets one system run on different hardware

### Terminal services and fast user switching: the basics

Terminal services let you use a Windows computer from another one. Fast user switching lets a second person log in while the programs of the first stay open.

**Advantages**

- Work from anywhere; several users of one computer

**Disadvantages and limits**

- Needs a good network; an open remote door attracts attackers

### Windows file system and networking

NTFS has access lists, journaling, compression and encryption. SMB shares files; domains with Active Directory manage users.

**Advantages**

- **NTFS:** safe, large files

**Disadvantages and limits**

- Some other systems support NTFS only partly

## Learn

### The basics

**Linux** is a free, open-source system modelled on UNIX. **Windows** is made by Microsoft.

**Linux ideas**

- **Kernel** (the core) and **shell** (takes your typed commands, such as bash).
- Almost everything is treated as a file. There is one tree starting at **/**. Important folders: /home (users), /etc (settings), /bin (programs), /dev (devices).
- Process calls: **fork** (copy a process), **exec** (run a new program), **wait** (wait for a child), **exit**. The first process has ID 1.
- The kernel is **monolithic but modular**: pieces can be added while running.
- An **inode** stores details of a file, but not its name.

**Worked example.** Useful commands: ls (list), cd (change folder), pwd (where am I), cp (copy), mv (move), rm (delete), cat (show), grep (find text), chmod (change permission), ps (show processes), kill (stop one). The sign | passes one command's output to the next: ls | wc -l counts files.

**Windows ideas**

- **Layers:** hardware abstraction layer (HAL), kernel, executive, then user programs.
- **NTFS** file system: permissions, encryption and a journal for recovery.
- The **registry** stores settings.
- Threads are scheduled by priority, from 0 to 31, with preemption.

**Zombie process:** finished, but its parent has not collected its result. **Orphan process:** its parent ended first; process 1 (or a helper) adopts it.

**Exam tip.** fork returns 0 to the child, the child's ID to the parent, and a negative value on failure.

**Quick check.** Which Linux command finds a word inside files?

<details>
<summary>Show the answer</summary>

grep.

</details>

### Linux design and kernel modules

Linux follows UNIX ideas: many users, small tools that work together, text as the common form. Three parts: **kernel**, **system libraries**, **system utilities**.

```mermaid
flowchart TD
  N0["User programs"] --> N1
  N1["Shell and libraries"] --> N2
  N2["System call interface"] --> N3
  N3["Linux kernel and modules"] --> N4
  N4["Hardware"]
```

A **loadable module** is a piece of kernel, such as a driver, that is added or removed while running (insmod, rmmod). So the kernel stays small and need not be rebuilt.

### Linux processes and scheduling

Linux makes a thread and a process with nearly the same call, **clone**; flags say what is shared.

For normal jobs Linux long used the **completely fair scheduler (CFS)**: the job that has had the least CPU time runs next, kept in a red-black tree. Recent kernels (6.6 onwards) use a related method called EEVDF. The **nice** value from −20 (most favoured) to 19 changes the share. Real-time jobs use FIFO or round robin and come first.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q26.

### Linux memory, files and network

**Memory:** the **buddy system** gives page blocks in powers of 2. Example: A request for 21 KB gets a 32 KB block. **Slab allocation** keeps ready-made spaces for common kernel objects.

**Files:** the **virtual file system (VFS)** gives one common way to use ext4, NTFS or a network disk. **/proc** shows live system facts as files. **ext4** has a journal.

**Talking between processes:** signals, pipes, shared memory, semaphores, message queues, sockets. **Network:** socket layer → protocol layer (TCP/IP) → drivers.

**Permissions:** r = 4, w = 2, x = 1, for owner, group and others. chmod 754 = rwxr-xr--.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q23.

### The four objects of Linux VFS

| Object | Stands for |
|---|---|
| **Superblock** | A whole mounted file system |
| **Inode** | One file |
| **Dentry** | One part of a path, such as "home" |
| **File** | One **open** file |

**Shell patterns:** \* any letters, ? one letter, [abc] one of these. Example: ls ?a\*.c lists bat.c and max.c, not a.c.

**Pipes:** ls ∣ wc -l counts files.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q50; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q80.

### The UNIX file system on disk

| Block | Holds |
|---|---|
| Boot block | The program that starts the system |
| Superblock | Facts about the file system: size, free blocks |
| Inode list | One inode for each file: owner, size, times, block addresses |
| Data blocks | The contents |

A file **name** is in the directory, not in the inode.

**init** is process 1: the first **user** process and the ancestor of all others. Process 0 (swapper or idle) comes before it. Modern Linux uses **systemd** as process 1.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q51, Q54.

### UNIX commands and vi

| Command | Does |
|---|---|
| chmod a+x f | Everyone may run f |
| chmod -R a+x d | The same for a whole folder tree |
| head -3 f ∣ tr '[a-z]' '[A-Z]' | First three lines in capitals |
| sed 's/old/new/g' f | Replace words |
| wc -l f | Count lines |
| sort f ∣ uniq | Remove repeated lines |
| > and >> | Write to a file; add to a file |
| vi key | Does |
|---|---|
| i, a | Insert before, after the cursor |
| Esc | Back to command mode |
| x, dd | Delete a letter, a line |
| yy, p | Copy a line, paste |
| r, R | Replace one letter, many |
| u | Undo |
| :w, :q, :wq | Save, quit, both |

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q74, Q75; [July 2018](../../previous-papers/july-2018-paper-2.md) Q55.

### Interrupt levels and small facts about Linux

**Priority, low to high:** user programs → kernel system service routines → **bottom half** handlers → **top half** handlers.

The **top half** answers the device quickly. The **bottom half** does the slow rest later.

**Users** are listed in /etc/passwd. The secret (hashed) passwords are today kept in /etc/shadow, which only root can read. Exams often still give /etc/passwd as the answer.

**lpr** prints a file. **kill** sends a signal. **exec** loads a new program into the present process.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q68; [November 2021](../../previous-papers/2021.md?id=november-2021) Q74; [December 2023](../../previous-papers/2023.md?id=december-2023) Q19, Q80; [June 2025](../../previous-papers/2025.md?id=june-2025) Q30.

### Windows design and components

Goals: security, reliability, running old programs, speed, portability and many languages.

```mermaid
flowchart TD
  A[Apps and subsystems, user mode] --> E[Executive: processes, memory, I/O, security]
  E --> K[Kernel: threads, interrupts] --> H[HAL] --> W[Hardware]
```

The **HAL** hides differences between machines. The **executive** includes the object manager, memory manager, process manager, I/O manager and security monitor.

### Terminal services and fast user switching

**Terminal services (remote desktop)** let you use a Windows computer from another place: only the screen, keyboard and mouse travel. **Fast user switching** lets a second person log in while the first person's programs stay open.

### NTFS and Windows networking

In **NTFS** everything is a file, described in the **master file table (MFT)**. Very small files are kept inside the MFT itself. It has a log for recovery, compression, encryption (EFS) and access lists.

**Networking:** **SMB** for shared folders and printers, **domains** and **Active Directory** for managing many computers together.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q67.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Linux file permissions

Read = 4, write = 2, execute = 1. Add them for the owner, the group and others.

**1.** What does chmod 453 allow?

<details><summary>Show the working</summary>

- Owner 4: read
- Group 5: read and execute
- Others 3: write and execute
- **`r--r-x-wx`**

</details>

**2.** Write the permissions `--xr--rwx` as a number.

<details><summary>Show the working</summary>

- `--x` = 1
- `r--` = 4
- `rwx` = 7
- **147**

</details>

**3.** Write the permissions `-wx-w----` as a number.

<details><summary>Show the working</summary>

- `-wx` = 3
- `-w-` = 2
- `---` = 0
- **320**

</details>

**4.** Write the permissions `---rwx-w-` as a number.

<details><summary>Show the working</summary>

- `---` = 0
- `rwx` = 7
- `-w-` = 2
- **072**

</details>

**5.** What does chmod 362 allow?

<details><summary>Show the working</summary>

- Owner 3: write and execute
- Group 6: read and write
- Others 2: write
- **`-wxrw--w-`**

</details>

**6.** Write the permissions `--x--xr--` as a number.

<details><summary>Show the working</summary>

- `--x` = 1
- `--x` = 1
- `r--` = 4
- **114**

</details>

**7.** What does chmod 333 allow?

<details><summary>Show the working</summary>

- Owner 3: write and execute
- Group 3: write and execute
- Others 3: write and execute
- **`-wx-wx-wx`**

</details>

**8.** What does chmod 371 allow?

<details><summary>Show the working</summary>

- Owner 3: write and execute
- Group 7: read and write and execute
- Others 1: execute
- **`-wxrwx--x`**

</details>

**9.** What does chmod 351 allow?

<details><summary>Show the working</summary>

- Owner 3: write and execute
- Group 5: read and execute
- Others 1: execute
- **`-wxr-x--x`**

</details>

**10.** What does chmod 711 allow?

<details><summary>Show the working</summary>

- Owner 7: read and write and execute
- Group 1: execute
- Others 1: execute
- **`rwx--x--x`**

</details>

**11.** Write the permissions `--xr-x---` as a number.

<details><summary>Show the working</summary>

- `--x` = 1
- `r-x` = 5
- `---` = 0
- **150**

</details>

**12.** Write the permissions `rw--wx-wx` as a number.

<details><summary>Show the working</summary>

- `rw-` = 6
- `-wx` = 3
- `-wx` = 3
- **633**

</details>

**13.** What does chmod 626 allow?

<details><summary>Show the working</summary>

- Owner 6: read and write
- Group 2: write
- Others 6: read and write
- **`rw--w-rw-`**

</details>

**14.** Write the permissions `------rwx` as a number.

<details><summary>Show the working</summary>

- `---` = 0
- `---` = 0
- `rwx` = 7
- **007**

</details>

**15.** What does chmod 561 allow?

<details><summary>Show the working</summary>

- Owner 5: read and execute
- Group 6: read and write
- Others 1: execute
- **`r-xrw---x`**

</details>

**16.** Write the permissions `rwx---rwx` as a number.

<details><summary>Show the working</summary>

- `rwx` = 7
- `---` = 0
- `rwx` = 7
- **707**

</details>

**17.** Write the permissions `--x-w-r--` as a number.

<details><summary>Show the working</summary>

- `--x` = 1
- `-w-` = 2
- `r--` = 4
- **124**

</details>

**18.** Write the permissions `---rwxr-x` as a number.

<details><summary>Show the working</summary>

- `---` = 0
- `rwx` = 7
- `r-x` = 5
- **075**

</details>

**19.** Write the permissions `rw-------` as a number.

<details><summary>Show the working</summary>

- `rw-` = 6
- `---` = 0
- `---` = 0
- **600**

</details>

**20.** What does chmod 200 allow?

<details><summary>Show the working</summary>

- Owner 2: write
- Group 0: nothing
- Others 0: nothing
- **`-w-------`**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Linux

| Area | Point |
|---|---|
| Design | Multiuser, Unix-like, speed and standards (POSIX) |
| Kernel | Monolithic with **loadable modules** |
| Processes | fork, exec; `clone()` makes threads that share chosen parts |
| Scheduling | Completely Fair Scheduler: least *virtual run time* first, red-black tree. Newer kernels (from 6.6) use EEVDF |
| Memory | Buddy system, slab; demand paging |
| Files | Virtual File System over ext4 and others; ext3 and ext4 have a journal; `/proc` shows kernel data |
| I/O | Block, character and network devices |
| IPC | Signals, pipes, shared memory, semaphores, sockets |
| Network | Socket layer, protocols, drivers |

**VFS objects:** inode (a file), file (an open file), superblock (a file system), dentry (a name in a path).

### Windows

| Area | Point |
|---|---|
| Design | Security, reliability, compatibility, portability |
| HAL | Hides hardware differences |
| Kernel | Thread scheduling with **32 priorities**: 16 to 31 real-time, 1 to 15 variable, 0 for memory |
| Executive | Object, memory, process, I/O and security managers; local procedure calls |
| Terminal services, fast user switching | Several users have sessions on one machine |
| **NTFS** | Master File Table, journal, access control lists, compression, encryption |
| Registry | Central configuration store |
| Network | SMB file sharing, domains, Active Directory |

## Practice

### Questions

Original practice questions, not previous-year questions.

**Q1.** *chmod.* What does chmod 640 file allow?

- (A) Owner reads, group writes, others run
- (B) Owner reads and writes, group reads, others nothing
- (C) Everyone reads and writes
- (D) Owner does all, group nothing

<details><summary>Show answer</summary>

**(B)** Owner reads and writes, group reads, others nothing

6 = rw, 4 = r, 0 = nothing.

</details>

**Q2.** *Commands.* Match each UNIX command with its use.

| | List I | | List II |
|---|---|---|---|
| **A** | ls | **I** | Find lines with a pattern |
| **B** | grep | **II** | Show processes |
| **C** | ps | **III** | Change permissions |
| **D** | chmod | **IV** | List files |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-III, B-IV, C-II, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(A)** A-IV, B-I, C-II, D-III

cat shows a file and cp copies one.

</details>

**Q3.** *Pipe.* What does the command line ls ∣ wc -l give?

- (A) The longest file name
- (B) The size of the folder in bytes
- (C) The number of entries in the folder
- (D) The number of words in all files

<details><summary>Show answer</summary>

**(C)** The number of entries in the folder

ls writes one name on each line, and wc -l counts lines.

</details>

**Q4.** *Linux.* Which are true?

- **A.** The kernel can load modules while running
- **B.** Devices appear as files in /dev
- **C.** fork() starts a new program file by itself
- **D.** An inode does not hold the file name

Options:

- (A) A, B and D only
- (B) All of them
- (C) A and B only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

fork copies the process. exec loads a new program.

</details>

## Past papers

9 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 80 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 30 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 19, 80 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 23 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 26 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 50 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 67, 68 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q51: Match blocks of the UNIX file system.
- Q54: Which is wrong about init?
- Q74: Change the first three lines to capitals.
- Q75: Match vi commands.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q55: Make a directory tree executable by all.
