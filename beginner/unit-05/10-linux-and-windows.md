# Linux and Windows

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*How two real systems do all of the above*

**In this lesson:** the basics; Linux design and kernel modules; Linux processes and scheduling; Linux memory, files and network; Windows design and components; Terminal services and fast user switching; NTFS and Windows networking.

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

## Linux memory, files and network

**Memory:** the **buddy system** gives page blocks in powers of 2. Example: A request for 21 KB gets a 32 KB block. **Slab allocation** keeps ready-made spaces for common kernel objects.

**Files:** the **virtual file system (VFS)** gives one common way to use ext4, NTFS or a network disk. **/proc** shows live system facts as files. **ext4** has a journal.

**Talking between processes:** signals, pipes, shared memory, semaphores, message queues, sockets. **Network:** socket layer → protocol layer (TCP/IP) → drivers.

**Permissions:** r = 4, w = 2, x = 1, for owner, group and others. chmod 754 = rwxr-xr--.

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

---

[Previous: Security and virtual machines](../unit-05/09-security-and-virtual-machines.md) · [Next: Distributed systems](../unit-05/11-distributed-systems.md)
