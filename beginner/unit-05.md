# Unit 5 from zero: System Software and Operating System

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/05-system-software-operating-system.md)

This unit has 11 lessons and 91 detailed sub-topics.

**Practise the whole unit:** [56 questions in the same order](../practice/units/paper-2-unit-05.md).

## [1. System software](unit-05/01-system-software.md)

Helper programs: assemblers, macro processors, compilers, interpreters, linkers, loaders, debuggers

- Machine, assembly and high-level languages
- From source to running program
- Compiler and interpreter compared
- Linking and relocation, worked
- Macros in detail
- Loaders and debuggers
- Lex, YACC and what the linker does
- Matching the system programs
- Load-and-go assembler

## [2. Operating system basics](unit-05/02-operating-system-basics.md)

The manager between you and the hardware: structure, services, system calls, booting

- What the operating system does for you
- System calls, step by step
- Structures compared
- Policy and mechanism
- System boot
- Memory-mapped I/O and protection
- Real-time operating systems
- Passing values to a system call, and layers

## [3. Process management](unit-05/03-process-management.md)

A running program and its life: scheduling, communication, synchronisation, critical section, semaphores

- Process states, with a picture
- Creating processes
- Interprocess communication
- Race condition, worked
- Peterson's solution, line by line
- Semaphores and the classic problems
- Counting with semaphores, more cases
- What a PCB holds, and the four schedulers
- Parts of a process; when a parent ends

## [4. Threads](unit-05/04-threads.md)

Several workers inside one process

- Process and thread compared
- Multicore programming
- Multithreading models
- Thread libraries
- Implicit threading
- Threading issues
- User threads, kernel threads and Pthreads

## [5. CPU scheduling](unit-05/05-cpu-scheduling.md)

Who uses the processor next: FCFS, SJF, priority, round robin, multilevel queues

- Scheduling criteria
- Jobs with different arrival times, worked
- Guessing the next burst
- Priority scheduling, worked
- Thread and multiprocessor scheduling
- Real-time scheduling
- Fair-share scheduling and starvation
- HRRN, weighted turnaround and Little's rule

## [6. Deadlocks](unit-05/06-deadlocks.md)

Everyone waits for everyone else: four conditions, prevention, Banker’s algorithm, detection, recovery

- Resource allocation graph
- Breaking each condition
- Banker's algorithm, worked in full
- Detection
- Recovery
- Questions about the Banker's algorithm

## [7. Memory management](unit-05/07-memory-management.md)

Sharing memory: allocation, paging, segmentation, demand paging, page replacement, thrashing

- Swapping and contiguous allocation
- Paging: address arithmetic
- Segmentation, worked
- Demand paging and its cost
- Page replacement, worked three ways
- Frame allocation, thrashing and memory-mapped files
- Swap time and page table entries
- Rows or columns first? Page faults, worked
- Page tables for very large memories
- Which page is best to throw out?

## [8. Storage and files](unit-05/08-storage-and-files.md)

Disk scheduling, disk structure, file access, directories, allocation methods, free space

- Disk capacity and transfer time
- All disk scheduling methods on one example
- RAID levels
- Directories, mounting and sharing
- Allocation methods, worked
- Free space, efficiency and recovery
- I/O hardware and the kernel I/O subsystem
- Files on tape: the best order
- Linked allocation and seek facts
- Layers of a file system; largest file; tape
- RAID levels to match; SCAN and LOOK

## [9. Security and virtual machines](unit-05/09-security-and-virtual-machines.md)

Protection, access control, authentication, attacks, hypervisors

- Access matrix, worked
- Taking rights back
- Program, system and network threats
- Passwords and user authentication
- Cryptography and defences
- Virtual machines in detail

## [10. Linux and Windows](unit-05/10-linux-and-windows.md)

How two real systems do all of the above

- Linux design and kernel modules
- Linux processes and scheduling
- Linux memory, files and network
- Windows design and components
- Terminal services and fast user switching
- NTFS and Windows networking
- The UNIX file system on disk
- UNIX commands and vi
- The four objects of Linux VFS
- Interrupt levels and small facts about Linux

## [11. Distributed systems](unit-05/11-distributed-systems.md)

Many computers acting as one: network operating systems, clocks, remote calls, distributed files

- Network OS and distributed OS compared
- Network and communication structure
- Robustness
- Design issues
- Clocks and ordering, worked
- Distributed file systems
- Three words about growth and failure
