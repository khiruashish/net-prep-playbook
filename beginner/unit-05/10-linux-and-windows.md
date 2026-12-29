# Linux and Windows

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*How two real systems do all of the above*

**In this lesson:** the basics; Linux design and kernel modules; Linux processes and scheduling; Linux memory, files and network; Windows design and components; Terminal services and fast user switching; NTFS and Windows networking; The UNIX file system on disk; UNIX commands and vi; The four objects of Linux VFS; Interrupt levels and small facts about Linux.

**Exam weight:** 14 questions in 9 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Linux design and kernel modules

Linux follows UNIX ideas: many users, small tools that work together, text as the common form. Three parts: **kernel**, **system libraries**, **system utilities**.

A **loadable module** is a piece of kernel, such as a driver, that is added or removed while running (insmod, rmmod). So the kernel stays small and need not be rebuilt.

## Linux processes and scheduling

Linux makes a thread and a process with nearly the same call, **clone**; flags say what is shared.

For normal jobs Linux long used the **completely fair scheduler (CFS)**: the job that has had the least CPU time runs next, kept in a red-black tree. Recent kernels (6.6 onwards) use a related method called EEVDF. The **nice** value from −20 (most favoured) to 19 changes the share. Real-time jobs use FIFO or round robin and come first.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q26.

## Linux memory, files and network

**Memory:** the **buddy system** gives page blocks in powers of 2. Example: A request for 21 KB gets a 32 KB block. **Slab allocation** keeps ready-made spaces for common kernel objects.

**Files:** the **virtual file system (VFS)** gives one common way to use ext4, NTFS or a network disk. **/proc** shows live system facts as files. **ext4** has a journal.

**Talking between processes:** signals, pipes, shared memory, semaphores, message queues, sockets. **Network:** socket layer → protocol layer (TCP/IP) → drivers.

**Permissions:** r = 4, w = 2, x = 1, for owner, group and others. chmod 754 = rwxr-xr--.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q23.

## Windows design and components

Goals: security, reliability, running old programs, speed, portability and many languages.

```mermaid
flowchart TD
  A[Apps and subsystems, user mode] --> E[Executive: processes, memory, I/O, security]
  E --> K[Kernel: threads, interrupts] --> H[HAL] --> W[Hardware]
```

The **HAL** hides differences between machines. The **executive** includes the object manager, memory manager, process manager, I/O manager and security monitor.

## Terminal services and fast user switching

**Terminal services (remote desktop)** let you use a Windows computer from another place: only the screen, keyboard and mouse travel. **Fast user switching** lets a second person log in while the first person's programs stay open.

## NTFS and Windows networking

In **NTFS** everything is a file, described in the **master file table (MFT)**. Very small files are kept inside the MFT itself. It has a log for recovery, compression, encryption (EFS) and access lists.

**Networking:** **SMB** for shared folders and printers, **domains** and **Active Directory** for managing many computers together.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q67.

## The UNIX file system on disk

| Block | Holds |
|---|---|
| Boot block | The program that starts the system |
| Superblock | Facts about the file system: size, free blocks |
| Inode list | One inode for each file: owner, size, times, block addresses |
| Data blocks | The contents |

A file **name** is in the directory, not in the inode.

**init** is process 1: the first **user** process and the ancestor of all others. Process 0 (swapper or idle) comes before it. Modern Linux uses **systemd** as process 1.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q51, Q54.

## UNIX commands and vi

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

## The four objects of Linux VFS

| Object | Stands for |
|---|---|
| **Superblock** | A whole mounted file system |
| **Inode** | One file |
| **Dentry** | One part of a path, such as "home" |
| **File** | One **open** file |

**Shell patterns:** \* any letters, ? one letter, [abc] one of these. Example: ls ?a\*.c lists bat.c and max.c, not a.c.

**Pipes:** ls ∣ wc -l counts files.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q50; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q80.

## Interrupt levels and small facts about Linux

**Priority, low to high:** user programs → kernel system service routines → **bottom half** handlers → **top half** handlers.

The **top half** answers the device quickly. The **bottom half** does the slow rest later.

**Users** are listed in /etc/passwd. The secret (hashed) passwords are today kept in /etc/shadow, which only root can read. Exams often still give /etc/passwd as the answer.

**lpr** prints a file. **kill** sends a signal. **exec** loads a new program into the present process.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q68; [November 2021](../../previous-papers/sessions/november-2021.md) Q74; [December 2023](../../previous-papers/sessions/december-2023.md) Q19, Q80; [June 2025](../../previous-papers/sessions/june-2025.md) Q30.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q51: Match blocks of the UNIX file system.
- Q54: Which is wrong about init?
- Q74: Change the first three lines to capitals.
- Q75: Match vi commands.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q55: Make a directory tree executable by all.

---

[Previous: Security and virtual machines](../unit-05/09-security-and-virtual-machines.md) · [Next: Distributed systems](../unit-05/11-distributed-systems.md)
