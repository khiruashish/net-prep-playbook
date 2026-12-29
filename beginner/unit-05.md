# Unit 5 from zero: System Software and Operating System

[All beginner lessons](README.md) · [Detailed notes for this unit](../paper-2/05-system-software-operating-system.md)

## System software

*Helper programs: assemblers, macro processors, compilers, interpreters, linkers, loaders, debuggers*

**System software** runs the computer and helps other programs. **Application software** does jobs for you, such as a browser.

From your code to a running program:

- **Preprocessor:** handles lines such as #include.
- **Compiler:** turns C code into assembly or object code.
- **Assembler:** turns assembly into object code.
- **Linker:** joins your code with library code into one file.
- **Loader:** puts the program into memory and starts it.

A **two-pass assembler** makes two trips. **Pass 1** gives addresses and builds the **symbol table**. **Pass 2** produces the machine code. This solves the **forward reference**: using a label before it is defined.

A **macro** is a short name for a group of lines. The **macro processor** pastes the full lines wherever the name appears.

**Worked example.** Macro or function? A macro used 10 times is copied 10 times: larger program, no call delay. A function has one copy: smaller program, a small delay for each call.

**Loader jobs:** **allocation** (find space), **linking**, **relocation** (adjust the addresses) and **loading**. An **absolute loader** uses fixed addresses. A **relocating loader** can place the program anywhere. **Dynamic linking** joins library code only at run time, so programs share one copy (DLL files).

An **interpreter** runs code directly. A **debugger** pauses a program so that you can look inside, using **breakpoints**.

**Exam tip.** Table names: MOT (machine opcodes), POT (pseudo-opcodes), ST (symbols), LT (literals), MNT and MDT (macro names and definitions).

**Quick check.** Which program joins several object files into one?

<details>
<summary>Show the answer</summary>

The linker.

</details>

## Operating system basics

*The manager between you and the hardware: structure, services, system calls, booting*

The **operating system (OS)** is the manager between you and the hardware. It decides which program runs, how memory is shared, and how files are saved. Windows, Linux and Android are examples.

**Types:**

- **Batch:** jobs run in groups without a user.
- **Multiprogramming:** several programs in memory; when one waits, another runs.
- **Time-sharing (multitasking):** each gets a small turn, so all seem to run together.
- **Real-time:** must answer in time. **Hard** (airbag) can never be late; **soft** (video) may slip a little.
- **Distributed** and **multiprocessor** systems.

**Two modes:** **user mode** for ordinary programs, **kernel mode** for the OS. This stops a faulty app from damaging the system. The **mode bit** shows which: 0 for kernel, 1 for user.

A **system call** is how a program asks the OS for a service, such as opening a file. In Linux, **fork** makes a new process.

**Structures:** **monolithic** (everything in one kernel, fast), **layered**, **microkernel** (a tiny kernel, the rest outside; safer but slower), **modular** and **hybrid**.

**Booting:** power on → firmware (BIOS or UEFI) checks the hardware → the **bootstrap loader** loads the kernel → the kernel starts the services.

**Worked example.** How many processes exist after calling fork() 3 times in a row? Each call doubles them: 2³ = 8 in total, so 7 are new.

**Exam tip.** Privileged instructions (I/O, changing the timer, disabling interrupts) run only in kernel mode.

**Quick check.** Which OS type suits a pacemaker?

<details>
<summary>Show the answer</summary>

Hard real-time.

</details>

## Process management

*A running program and its life: scheduling, communication, synchronisation, critical section, semaphores*

A **program** is a recipe on paper. A **process** is the cooking itself: the program running now, with its data.

**States:** new → **ready** (waiting for the CPU) → **running** → **waiting** (for input or disk) → ready again → terminated.

The **PCB** (process control block) is its record: ID, state, program counter, registers, memory details. A **context switch** saves one PCB and loads another. No useful work is done during it.

**Communication:** **shared memory** (fast, both read one area) or **message passing** (send and receive, simpler across machines).

**Synchronisation.** If two processes change the same data together, the result may be wrong. This is a **race condition**. The code that touches shared data is the **critical section**. A solution needs: **mutual exclusion** (one at a time), **progress** (no needless blocking) and **bounded waiting** (nobody waits forever).

**Semaphore:** a counter with two actions. **wait (P)** reduces it and may block. **signal (V)** increases it and may wake someone. A **binary semaphore** is 0 or 1. A **counting semaphore** guards several copies.

**Worked example.** Semaphore S = 7. After 10 P and 4 V actions: 7 − 10 + 4 = 1.

**Famous problems:** producer-consumer (bounded buffer), readers-writers, dining philosophers, sleeping barber. A **monitor** is a safer, built-in way to protect shared data.

**Peterson's solution** works for two processes, using a flag for each and one turn variable.

**Exam tip.** For a bounded buffer of size n: mutex = 1, empty = n, full = 0.

**Quick check.** A process finishes reading from disk. Which state does it go to?

<details>
<summary>Show the answer</summary>

Ready, not running.

</details>

## Threads

*Several workers inside one process*

A **thread** is a path of work inside a process. One process can have many. In a word processor, one thread takes your typing, one checks spelling, and one saves.

**Shared by all threads of a process:** code, global data, heap and open files. **Private to each thread:** stack, registers and program counter.

**Why use threads?** They are quick to create, quick to switch, share data easily, and can use several processor cores.

**Process or thread?** Processes are separate houses. Threads are people in one house: they share the kitchen, but one careless person can affect everyone.

- **User-level threads:** managed by a library. Fast, but if one makes a blocking call, the whole process may stop.
- **Kernel-level threads:** managed by the OS. Slower to switch, but others continue when one waits, and they can run on different cores.

**Models:** **many-to-one** (many user threads on one kernel thread), **one-to-one** (used by Linux and Windows) and **many-to-many**.

**Thread pool:** make some threads in advance and reuse them, so that a busy server does not create thousands.

**Worked example.** A web server gets 3 requests. With one thread, the third waits for the first two. With 3 threads, all three progress together, and while one waits for the disk the others use the CPU.

**Exam tip.** Threads share the heap and global data but not the stack. This is a frequent question.

**Quick check.** Which model lets threads of one process run on different cores and is used by Linux?

<details>
<summary>Show the answer</summary>

One-to-one.

</details>

## CPU scheduling

*Who uses the processor next: FCFS, SJF, priority, round robin, multilevel queues*

Many processes are ready but the CPU can run only one at a time. **CPU scheduling** chooses the next, like a clerk with a queue.

**Measures:** **turnaround time** = finish − arrival. **Waiting time** = turnaround − CPU time needed (burst). **Response time** = first run − arrival.

- **FCFS:** first come, first served. Simple, but one long job delays everyone (**convoy effect**).
- **SJF:** shortest job first. Gives the least average waiting time, but you must guess the length.
- **SRTF:** SJF that may interrupt a job for a shorter one.
- **Priority:** most important first. Low ones may wait forever (**starvation**). Fix: **ageing**, which slowly raises priority.
- **Round robin:** each gets a fixed turn (**quantum**). Fair, good for time-sharing.
- **Multilevel queue:** separate queues for different kinds. With **feedback**, processes can move between queues.

**Worked example.** P1 = 6, P2 = 3, P3 = 1, all arriving at 0. **FCFS** waits: 0, 6, 9, average 5. **SJF** order P3, P2, P1 waits: 0, 1, 4, average 1.67.

**Worked example.** Same jobs, round robin with quantum 2: P1 0–2, P2 2–4, P3 4–5, P1 5–7, P2 7–8, P1 8–10. Waits: P1 = 10 − 6 = 4, P2 = 8 − 3 = 5, P3 = 5 − 1 = 4. Average 4.33.

**Preemptive** means the CPU can be taken away. FCFS and SJF are non-preemptive.

**Exam tip.** A very large quantum makes round robin behave like FCFS. A very small one wastes time on switching.

**Quick check.** Which algorithm gives the minimum average waiting time when all jobs arrive together?

<details>
<summary>Show the answer</summary>

SJF.

</details>

## Deadlocks

*Everyone waits for everyone else: four conditions, prevention, Banker’s algorithm, detection, recovery*

**Deadlock** is when everyone waits for someone else and nobody moves. Picture four cars at a crossing, each blocking the next.

**All four conditions must hold:**

- **Mutual exclusion:** a resource is used by one at a time.
- **Hold and wait:** holding one while asking for another.
- **No preemption:** it cannot be taken away.
- **Circular wait:** P1 waits for P2, P2 for P3, P3 for P1.

**Ways to handle it:**

- **Prevention:** break one condition. For example, number the resources and always ask in increasing order.
- **Avoidance:** check before giving. The **Banker's algorithm** gives only if the system stays **safe**, meaning some order lets everyone finish.
- **Detection and recovery:** let it happen, find it, then stop a process or take a resource back.
- **Ignore it:** common in ordinary computers, because it is rare.

**Worked example.** Banker's: free = 3. P1 needs 2 more and holds 1. P2 needs 4 more and holds 2. P3 needs 6 more and holds 3. P1 can finish: free = 4. P2 can finish: free = 6. P3 can finish. Safe order: P1, P2, P3.

**Resource allocation graph:** no loop means no deadlock. A loop means deadlock for sure only when each resource has one copy.

**Worked example.** 3 processes each need 2 tapes. Fewest tapes to be sure of no deadlock: each may hold 1, plus one extra: 3 × (2 − 1) + 1 = 4.

**Exam tip.** Formula: resources ≥ n(m − 1) + 1, for n processes each needing m.

**Quick check.** Is an unsafe state always a deadlock?

<details>
<summary>Show the answer</summary>

No. It means a deadlock is possible.

</details>

## Memory management

*Sharing memory: allocation, paging, segmentation, demand paging, page replacement, thrashing*

Many programs share one memory. The OS gives each its place and keeps them apart. The program uses **logical addresses**; the **MMU** hardware turns them into **physical addresses**.

**Contiguous allocation:** one continuous block each. **First fit** (first hole that works), **best fit** (smallest that works), **worst fit** (largest).

**Fragmentation** is wasted space. **External:** many small holes between blocks. **Internal:** unused space inside a block.

**Paging:** cut the program into equal **pages** and memory into equal **frames**. Any page goes to any frame, as listed in the **page table**. No external fragmentation. **Segmentation** cuts by meaning (code, data, stack) with different sizes.

**Worked example.** Page size 1 KB, logical address 2100: page = 2100 / 1024 = 2, offset = 2100 − 2048 = 52. If page 2 is in frame 5, the physical address is 5 × 1024 + 52 = 5172.

**TLB** remembers recent page entries. = TLB 10 ns, memory 100 ns, hit rate 80%: 0.8 × 110 + 0.2 × 210 = 130 ns.

**Virtual memory / demand paging:** load a page only when needed. If it is missing, a **page fault** brings it from the disk.

**Page replacement:** **FIFO** (oldest out), **LRU** (least recently used out), **Optimal** (not needed for the longest time; ideal only).

**Worked example.** Pages 1, 2, 3, 1, 4, 2 with 3 frames, FIFO: 1, 2, 3 fault; 1 hits; 4 faults and removes 1; 2 hits. Total 4 faults.

**Thrashing:** so many page faults that the system mostly swaps. Fix with fewer programs or the **working set** model.

**Exam tip.** **Belady's anomaly:** in FIFO, more frames can cause more faults. LRU and Optimal never do this.

**Quick check.** Which has internal fragmentation, paging or segmentation?

<details>
<summary>Show the answer</summary>

Paging, in the last page.

</details>

## Storage and files

*Disk scheduling, disk structure, file access, directories, allocation methods, free space*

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

## Security and virtual machines

*Protection, access control, authentication, attacks, hypervisors*

**Protection** controls what each user or program may do inside the system. **Security** defends it from attackers. The goals are **CIA: confidentiality** (no secrets leak), **integrity** (no wrong changes) and **availability** (it works when needed).

**Authentication** checks who you are: something you know (password), have (phone) or are (fingerprint). Using two kinds is two-factor. **Authorization** decides what you may do.

**Access matrix:** rows are users, columns are files, cells are rights (read, write, run).

- **Access control list (ACL):** kept with the file: who may use it. A column of the matrix.
- **Capability list:** kept with the user: what they may use. A row of the matrix.

**Principle of least privilege:** give only the rights needed.

**Threats, for recognition:** a **virus** attaches to programs, a **worm** spreads by itself, a **Trojan horse** pretends to be useful, **ransomware** locks files for money, and **denial of service** floods a system. Defences: updates, antivirus, firewalls, backups, encryption.

**Virtual machine:** a complete computer made in software, so one real machine can run several systems.

- **Type 1 hypervisor** runs directly on the hardware (servers). **Type 2** runs on top of an OS (your laptop).
- **Para-virtualization:** the guest OS knows and cooperates. **Full virtualization:** it does not know.
- **Containers** share the host's kernel, so they are lighter than virtual machines.

**Worked example.** File permission rwxr-x--- in Linux: owner 7 (4+2+1), group 5 (4+1), others 0. Written as 750.

**Exam tip.** Salting adds random text to a password before hashing it, so equal passwords do not look equal.

**Quick check.** An ACL is stored with the file or with the user?

<details>
<summary>Show the answer</summary>

With the file.

</details>

## Linux and Windows

*How two real systems do all of the above*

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

## Distributed systems

*Many computers acting as one: network operating systems, clocks, remote calls, distributed files*

A **distributed system** is many computers that work together and look like one. Web search and online banking are examples.

**Why?** Share resources, work faster, and keep running if one machine fails. **Difficulties:** no shared clock, messages may be late, parts fail on their own.

**Network OS:** you know there are many machines and log in to each. **Distributed OS:** it feels like a single machine.

**Remote procedure call (RPC):** call a function on another computer as if it were local. A **stub** packs (**marshals**) the inputs and unpacks the result.

**Time.** Clocks differ, so we care about order. **Lamport's clock:** add 1 for each event; send the number with a message; the receiver sets its clock to max(own, received) + 1.

**Worked example.** A's clock is 5 and it sends a message at 6. B's clock is 3. On receiving, B becomes max(3, 6) + 1 = 7.

**Vector clocks** can also tell when two events are unrelated.

**Mutual exclusion:** **centralised** (ask one leader, 3 messages), **Ricart-Agrawala** (ask everyone, 2(n − 1) messages), **token ring** (only the token holder may enter).

**Choosing a leader:** the **bully algorithm** (highest ID wins) or the **ring algorithm**.

**Distributed files:** **NFS** and **AFS** let you use far files as if they were near. **Caching** gives speed; keeping copies equal is the hard part.

**Transparency** hides location, copies, movement and failure from users.

**Exam tip.** If a → b then L(a) &lt; L(b). The reverse is not always true for Lamport clocks.

**Quick check.** In the bully algorithm, who becomes leader?

<details>
<summary>Show the answer</summary>

The running process with the highest ID.

</details>

[Previous unit](unit-04.md) · [Next unit](unit-06.md)
