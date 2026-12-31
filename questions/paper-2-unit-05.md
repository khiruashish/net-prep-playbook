# Paper 2, Unit 5 questions: System Software and Operating System

[All question pages](README.md)

67 original practice questions, topic by topic in syllabus order. They are not previous-year questions. Then take the [25-question unit test](../paper-2/05-system-software-operating-system.md?id=unit-test).

## 1. System software

[Read this topic](../paper-2/unit-05/01-system-software.md) before you try questions 1 to 4.

**Q1.** *Programs.* Match each program with its result.

| | List I | | List II |
|---|---|---|---|
| **A** | Assembler | **I** | Machine code from assembly language |
| **B** | Compiler | **II** | Translates and runs line by line |
| **C** | Interpreter | **III** | Translates a whole high-level program |
| **D** | Linker | **IV** | One program from several object files |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-II, B-III, C-IV, D-I
- (C) A-IV, B-III, C-II, D-I
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-II, D-IV

The loader then brings the program into memory.

</details>

**Q2.** *Relocation.* A program was linked for address 0 and is loaded at 4000. An address in it says 120. Which address is really used?

- (A) 120
- (B) 3880
- (C) 4000
- (D) 4120

<details><summary>Show answer</summary>

**(D)** 4120

Relocation adds the start address.

</details>

**Q3.** *Macros and subroutines.* Which are true?

- **A.** A macro is expanded before the translation
- **B.** Many uses of a macro make the program longer
- **C.** A macro call saves a return address
- **D.** A subroutine exists only once in memory

Options:

- (A) A and B only
- (B) A, B and D only
- (C) A only
- (D) B, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

So macros save time and subroutines save space.

</details>

**Q4.** *Dynamic linking.* What is an advantage of dynamic linking?

- (A) The program needs no library at all
- (B) The compiler is no longer needed
- (C) Several programs can share one copy of a library
- (D) The program can never fail because of a missing file

<details><summary>Show answer</summary>

**(C)** Several programs can share one copy of a library

The price is that the library must be there when the program starts.

</details>

## 2. Operating system basics

[Read this topic](../paper-2/unit-05/02-operating-system-basics.md) before you try questions 5 to 8.

**Q5.** *Kinds of systems.* Match each system with its aim.

| | List I | | List II |
|---|---|---|---|
| **A** | Batch | **I** | Many users get quick answers |
| **B** | Time-sharing | **II** | Jobs run one after another without the user |
| **C** | Real-time | **III** | Several computers appear as one |
| **D** | Distributed | **IV** | Answers within a fixed time |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-I, B-IV, C-II, D-III
- (C) A-I, B-III, C-IV, D-II
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-IV, D-III

An anti-lock brake needs a **hard** real-time system.

</details>

**Q6.** *System call.* Put the steps in order.

- **A.** A trap switches to kernel mode
- **B.** The mode bit goes back to user mode
- **C.** The program calls a library function
- **D.** The kernel does the work

Options:

- (A) A, C, D, B
- (B) C, D, B, A
- (C) D, A, B, C
- (D) C, A, D, B

<details><summary>Show answer</summary>

**(D)** C, A, D, B

The switch protects the hardware from faulty programs.

</details>

**Q7.** *Kernel structures.* Which are true?

- **A.** A microkernel keeps only the most necessary parts in the kernel
- **B.** A monolithic kernel has all services in one large program
- **C.** In a layered system each layer may use every layer above it
- **D.** Linux loads modules into its kernel while running

Options:

- (A) A, B and C only
- (B) A, B and D only
- (C) B only
- (D) D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

In a layered system each layer uses only the layers **below**.

</details>

**Q8.** *Privileged.* Which action must be **privileged**?

- (A) Reading the own variables
- (B) Switching off interrupts
- (C) Calling an own function
- (D) Adding two numbers

<details><summary>Show answer</summary>

**(B)** Switching off interrupts

A user program that switches off interrupts could keep the CPU for ever.

</details>

## 3. Process management

[Read this topic](../paper-2/unit-05/03-process-management.md) before you try questions 9 to 16.

**Q9.** *Counting semaphore.* A semaphore starts at 6. Then 14 wait and 11 signal operations are done. What is its value?

- (A) 3
- (B) 5
- (C) 31
- (D) 1

<details><summary>Show answer</summary>

**(A)** 3

6 − 14 + 11 = 3.

</details>

**Q10.** *Waiting processes.* A semaphore has the value −4. What does this mean, if negative values are allowed?

- (A) 4 places are free
- (B) 4 processes are inside
- (C) An error has happened
- (D) 4 processes are waiting

<details><summary>Show answer</summary>

**(D)** 4 processes are waiting

The size of a negative value is the number of processes in the queue.

</details>

**Q11.** *Child processes.* What does this program print?

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void) {
    int x = 5;
    if (fork() == 0) { x = x + 3; return 0; }
    wait(0);
    printf("%d", x);
    return 0;
}
```

- (A) 8
- (B) 13
- (C) 5
- (D) 58

<details><summary>Show answer</summary>

**(C)** 5

The child has its own copy of x. Its change does not reach the parent.

</details>

**Q12.** *Life of a process.* Put the states in the order of a process that waits once for the disk.

- **A.** New
- **B.** Waiting
- **C.** Running
- **D.** Ready

Options:

- (A) B, D, A, C
- (B) C, A, D, B
- (C) A, D, C, B
- (D) D, C, A, B

<details><summary>Show answer</summary>

**(C)** A, D, C, B

After waiting it goes back to ready, not directly to running.

</details>

**Q13.** *Schedulers.* Match each scheduler with its job.

| | List I | | List II |
|---|---|---|---|
| **A** | Long-term | **I** | Swaps processes out and in again |
| **B** | Medium-term | **II** | Lets jobs into memory |
| **C** | Short-term | **III** | Gives the CPU to a ready process |
| **D** | Dispatcher | **IV** | Does the actual switch |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-II, B-I, C-IV, D-III
- (C) A-IV, B-I, C-III, D-II
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-I, C-III, D-IV

The short-term scheduler works most often, so it must be quick.

</details>

**Q14.** *Ways to talk.* Match each way of communication with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Shared memory | **I** | Quickest, but needs synchronisation |
| **B** | Pipe | **II** | A short notice, such as "stop" |
| **C** | Message queue | **III** | One-way stream between related processes |
| **D** | Signal | **IV** | Messages wait until they are read |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-III, C-I, D-II
- (C) A-IV, B-III, C-II, D-I
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-IV, D-II

Shared memory is quick because the kernel helps only at the start.

</details>

**Q15.** *Busy waiting.* Which statements are true?

- **A.** A spinlock keeps testing in a loop
- **B.** A spinlock is useful when the wait is very short
- **C.** A spinlock is a good choice on a machine with one CPU
- **D.** A blocked process uses no CPU time

Options:

- (A) B and D only
- (B) A, B and D only
- (C) B only
- (D) B, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

With one CPU the waiting loop only keeps the owner of the lock from running.

</details>

**Q16.** *Context switch.* Read the assertion and the reason, then choose.

- **Assertion A:** Very frequent context switches make a system slower.
- **Reason R:** The PCB stores the program counter of a process.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is that no user work is done during a switch, and the caches have to be filled again.

</details>

## 4. Threads

[Read this topic](../paper-2/unit-05/04-threads.md) before you try questions 17 to 22.

**Q17.** *Shared by threads.* Which do the threads of one process share?

- **A.** Global variables
- **B.** Open files
- **C.** The stack
- **D.** The program code

Options:

- (A) D only
- (B) B and D only
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

Each thread has its own stack, registers and program counter.

</details>

**Q18.** *Models.* Match each model with its weak or strong point.

| | List I | | List II |
|---|---|---|---|
| **A** | Many-to-one | **I** | Each user thread needs a kernel thread |
| **B** | One-to-one | **II** | One blocking call stops all threads |
| **C** | Many-to-many | **III** | Threads are made beforehand and used again |
| **D** | Thread pool | **IV** | Flexible, but hard to build |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-II, B-IV, C-III, D-I
- (C) A-II, B-I, C-IV, D-III
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

Linux and Windows use one-to-one.

</details>

**Q19.** *Speed-up.* A task is 75% parallel. What is the speed-up with 3 cores?

- (A) 2.25
- (B) 2
- (C) 4
- (D) 3

<details><summary>Show answer</summary>

**(B)** 2

1/(0.25 + 0.75/3) = 1/0.5 = 2.

</details>

**Q20.** *User threads.* Read the assertion and the reason, then choose.

- **Assertion A:** Switching between user-level threads is very quick.
- **Reason R:** The kernel is not involved in the switch.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

The library in the program does it alone. The price is that the kernel sees only one thread.

</details>

**Q21.** *Thread cancellation.* In deferred cancellation, the target thread

- (A) Is stopped at once by the calling thread
- (B) Checks at certain points whether it should stop
- (C) Is never stopped
- (D) Is changed into a process

<details><summary>Show answer</summary>

**(B)** This lets the thread release its resources in a safe place. Stopping it at once is asynchronous cancellation.

</details>

**Q22.** *Implicit threading.* Which is an example of implicit threading?

- (A) A call to `fork()` for each task
- (B) An OpenMP directive that runs a loop in parallel
- (C) A direct call to `pthread_create` for each task
- (D) A signal handler

<details><summary>Show answer</summary>

**(B)** In implicit threading the compiler or run-time library creates and manages the threads.

</details>

## 5. CPU scheduling

[Read this topic](../paper-2/unit-05/05-cpu-scheduling.md) before you try questions 23 to 29.

**Q23.** *SJF.* Four processes arrive at 0 and need 7, 3, 9 and 5 ms. What is the average waiting time with shortest job first?

- (A) 6.5 ms
- (B) 8 ms
- (C) 6 ms
- (D) 12.5 ms

<details><summary>Show answer</summary>

**(A)** 6.5 ms

Order 3, 5, 7, 9. Waits 0, 3, 8, 15: 26/4 = 6.5.

</details>

**Q24.** *Methods.* Match each method with its typical problem.

| | List I | | List II |
|---|---|---|---|
| **A** | FCFS | **I** | Short jobs wait behind a long one |
| **B** | SJF | **II** | The length of the next burst is not known |
| **C** | Priority | **III** | Too many context switches |
| **D** | Round robin with a tiny slice | **IV** | Low priorities may starve |

Options:

- (A) A-III, B-II, C-IV, D-I
- (B) A-I, B-II, C-IV, D-III
- (C) A-IV, B-II, C-III, D-I
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

The first problem is called the convoy effect.

</details>

**Q25.** *Next burst.* The last guess was 10 ms and the last burst 6 ms. With α = 0.5, what is the next guess?

- (A) 16 ms
- (B) 10 ms
- (C) 8 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 8 ms

0.5 × 6 + 0.5 × 10 = 8.

</details>

**Q26.** *Goals.* What should a scheduler make **small**?

- **A.** Waiting time
- **B.** Response time
- **C.** CPU use
- **D.** Turnaround time

Options:

- (A) A and D only
- (B) A only
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

CPU use and throughput should be large.

</details>

**Q27.** *Real-time scheduling.* Two periodic tasks have (computation, period) = (25, 50) and (35, 80), with deadlines at the end of each period. On one preemptive processor

- (A) Rate monotonic meets all deadlines but EDF does not
- (B) EDF meets all deadlines but rate monotonic does not
- (C) Neither meets all deadlines
- (D) Both meet all deadlines

<details><summary>Show answer</summary>

**(B)** U = 0.5 + 0.4375 = 0.9375, which is at most 1, so EDF works. Under rate monotonic, task 2 gets only 25 + 5 = 30 of its 35 units before time 80.

</details>

**Q28.** *Priority inversion.* A low-priority task holds a lock needed by a high-priority task and is kept from running by medium-priority tasks. The usual remedy is

- (A) A larger time quantum
- (B) Load balancing
- (C) Aging of the medium-priority tasks
- (D) Priority inheritance

<details><summary>Show answer</summary>

**(D)** The lock holder temporarily takes the priority of the waiting task, finishes its critical section and releases the lock.

</details>

**Q29.** *Processor affinity.* A scheduler tries to keep a process on the same CPU mainly to

- (A) Prevent deadlock
- (B) Balance the load among CPUs
- (C) Reuse data already in that CPU's cache
- (D) Reduce the size of the page table

<details><summary>Show answer</summary>

**(C)** Moving a process makes its old cache contents useless. Load balancing is the opposite pressure.

</details>

## 6. Deadlocks

[Read this topic](../paper-2/unit-05/06-deadlocks.md) before you try questions 30 to 33.

**Q30.** *Four conditions.* Match each condition of deadlock with a way to break it.

| | List I | | List II |
|---|---|---|---|
| **A** | Mutual exclusion | **I** | Ask for everything at the start |
| **B** | Hold and wait | **II** | Take resources away |
| **C** | No preemption | **III** | Make the resource shareable |
| **D** | Circular wait | **IV** | Number the resources and ask in that order |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-III, C-II, D-I
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

If one condition is missing, a deadlock is impossible.

</details>

**Q31.** *Enough resources.* 6 processes need at most 4 units each of the same resource. How many units make a deadlock impossible?

- (A) 18
- (B) 24
- (C) 23
- (D) 19

<details><summary>Show answer</summary>

**(D)** 19

6 × (4 − 1) + 1 = 19.

</details>

**Q32.** *Resource graph.* Which are true?

- **A.** Without a cycle there is no deadlock
- **B.** With one unit of each resource, a cycle means deadlock
- **C.** With several units, a cycle always means deadlock
- **D.** An arrow from a process to a resource means a request

Options:

- (A) B only
- (B) A, C and D only
- (C) A, B and D only
- (D) A and B only

<details><summary>Show answer</summary>

**(C)** A, B and D only

With several units, another process may still give one back.

</details>

**Q33.** *Recovery.* Which is a way to **recover** from a deadlock?

- (A) End one of the processes
- (B) Number the resources
- (C) Use the Banker's algorithm
- (D) Ask for all resources at the start

<details><summary>Show answer</summary>

**(A)** End one of the processes

The Banker's algorithm avoids and the other two prevent a deadlock.

</details>

## 7. Memory management

[Read this topic](../paper-2/unit-05/07-memory-management.md) before you try questions 34 to 42.

**Q34.** *Page number bits.* Logical addresses have 20 bits and a page has 2 KB. How many pages can a process have?

- (A) 256
- (B) 512
- (C) 2048
- (D) 1024

<details><summary>Show answer</summary>

**(B)** 512

2 KB = 2¹¹, so 11 bits are the offset. 20 − 11 = 9 bits: 2⁹ = 512 pages.

</details>

**Q35.** *Address translation.* Pages have 1000 bytes. Page 3 is in frame 7. Where is logical address 3250?

- (A) 10250
- (B) 3725
- (C) 7250
- (D) 7325

<details><summary>Show answer</summary>

**(C)** 7250

3250 is page 3, offset 250. Frame 7 starts at 7000.

</details>

**Q36.** *FIFO faults.* References 2, 5, 1, 2, 4, 5, 2 with 3 empty frames and FIFO. How many page faults?

- (A) 4
- (B) 5
- (C) 7
- (D) 6

<details><summary>Show answer</summary>

**(B)** 5

2, 5, 1 fault. 2 hits. 4 replaces 2. 5 hits. 2 faults again: 5 faults.

</details>

**Q37.** *TLB time.* TLB search takes 10 ns, memory 100 ns, hit rate 90%, one-level page table. What is the average access time?

- (A) 111 ns
- (B) 110 ns
- (C) 210 ns
- (D) 120 ns

<details><summary>Show answer</summary>

**(D)** 120 ns

Hit: 10 + 100 = 110. Miss: 10 + 200 = 210. 0.9 × 110 + 0.1 × 210 = 120.

</details>

**Q38.** *Best fit.* Free holes in order: 300, 120, 500, 200 KB. Which hole does best fit give to a 180 KB process?

- (A) 200 KB
- (B) 120 KB
- (C) 300 KB
- (D) 500 KB

<details><summary>Show answer</summary>

**(A)** 200 KB

Best fit takes the smallest hole that is large enough. First fit would take 300 and worst fit 500.

</details>

**Q39.** *Paging and segmentation.* Which statements are true?

- **A.** Paging has no external gaps
- **B.** Paging has no internal gaps
- **C.** Segments can have different sizes
- **D.** Segmentation can have external gaps

Options:

- (A) A, C and D only
- (B) B, C and D only
- (C) A only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(A)** A, C and D only

The last page of a process is usually not full, so paging wastes a little space inside.

</details>

**Q40.** *Page replacement.* Match each method with its rule for the page to remove.

| | List I | | List II |
|---|---|---|---|
| **A** | FIFO | **I** | The one that came in first |
| **B** | LRU | **II** | The oldest one whose reference bit is 0 |
| **C** | Optimal | **III** | The one that will not be needed for the longest time |
| **D** | Second chance | **IV** | The one not used for the longest time |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-III, D-II

Optimal needs to know the future, so it is used only for comparison.

</details>

**Q41.** *Thrashing.* Read the assertion and the reason, then choose.

- **Assertion A:** When a system is thrashing, starting more processes raises CPU use.
- **Reason R:** With more processes, each one has fewer frames and waits longer for pages.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

CPU use falls further. The cure is to run fewer processes or add memory.

</details>

**Q42.** *Allocation of frames.* 60 frames are shared in proportion to size by two processes of 30 and 90 pages. They receive

- (A) 30 and 30 frames
- (B) 20 and 40 frames
- (C) 15 and 45 frames
- (D) 30 and 90 frames

<details><summary>Show answer</summary>

**(C)** The total size is 120 pages. 30/120 × 60 = 15 and 90/120 × 60 = 45.

</details>

## 8. Storage and files

[Read this topic](../paper-2/unit-05/08-storage-and-files.md) before you try questions 43 to 52.

**Q43.** *FCFS.* The head is at track 40. Requests in order: 60, 20, 90. How far does the head move with FCFS?

- (A) 110
- (B) 120
- (C) 130
- (D) 90

<details><summary>Show answer</summary>

**(C)** 130

20 + 40 + 70 = 130.

</details>

**Q44.** *SSTF.* The head is at 40. Requests: 60, 25, 90, 10. How far does the head move with SSTF?

- (A) 80
- (B) 130
- (C) 145
- (D) 110

<details><summary>Show answer</summary>

**(D)** 110

Nearest first: 25 (15), 10 (15), then 60 (50), 90 (30). Total 110.

</details>

**Q45.** *Rotation.* A disk turns 6000 times a minute. What is the average rotational delay?

- (A) 2.5 ms
- (B) 10 ms
- (C) 5 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 5 ms

100 turns a second: 10 ms for one turn. On average, half a turn: 5 ms.

</details>

**Q46.** *RAID 5 space.* Five disks of 2 TB form RAID 5. How much data can be stored?

- (A) 6 TB
- (B) 10 TB
- (C) 5 TB
- (D) 8 TB

<details><summary>Show answer</summary>

**(D)** 8 TB

One disk's worth of space goes to parity: 4 × 2 = 8 TB.

</details>

**Q47.** *Bitmap.* A disk of 64 GB has blocks of 4 KB. How large is the free-space bitmap?

- (A) 2 MB
- (B) 4 MB
- (C) 512 KB
- (D) 16 MB

<details><summary>Show answer</summary>

**(A)** 2 MB

2³⁶/2¹² = 2²⁴ blocks, one bit each. 2²⁴/8 = 2²¹ bytes = 2 MB.

</details>

**Q48.** *File allocation.* Match each method with its main property.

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

**Q49.** *Disk scheduling.* Which statements are true?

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

**Q50.** *Tape.* Read the assertion and the reason, then choose.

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

**Q51.** *File sharing.* In session semantics, the writes made to an open file become visible to other users

- (A) Only after the system restarts
- (B) Immediately
- (C) Never, because shared files cannot be changed
- (D) In sessions opened after the file is closed

<details><summary>Show answer</summary>

**(D)** Under UNIX semantics, in contrast, writes are visible at once.

</details>

**Q52.** *Buffer and spool.* Read the two statements. **I.** A buffer can be an area of RAM that holds data between a fast part and a slow part. **II.** Spooling lets several programs print to the same printer page by page at the same moment.

- (A) Both are true
- (B) Only I is true
- (C) Only II is true
- (D) Both are false

<details><summary>Show answer</summary>

**(B)** Only I is true

The spool keeps whole jobs in a queue. The printer still prints one job at a time.

</details>

## 9. Security and virtual machines

[Read this topic](../paper-2/unit-05/09-security-and-virtual-machines.md) before you try questions 53 to 58.

**Q53.** *Access list.* In an access matrix the rows are users and the columns are files. Storing it by **rows** gives

- (A) capability lists
- (B) log files
- (C) access control lists
- (D) page tables

<details><summary>Show answer</summary>

**(A)** capability lists

By columns, each file has its access control list.

</details>

**Q54.** *Threats.* Match each threat with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Trapdoor | **I** | A hidden entrance left by the programmer |
| **B** | Buffer overflow | **II** | Writing beyond the end of an array |
| **C** | Denial of service | **III** | Asking for a password under a false name |
| **D** | Phishing | **IV** | Flooding a server with requests |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-III, B-I, C-IV, D-II
- (C) A-II, B-IV, C-I, D-III
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(D)** A-I, B-II, C-IV, D-III

A buffer overflow can overwrite the return address.

</details>

**Q55.** *Passwords.* Which are good ideas?

- **A.** Store only a hash with a random salt
- **B.** Use a second factor, such as a code on the phone
- **C.** Send forgotten passwords by e-mail as plain text
- **D.** Slow down after several wrong tries

Options:

- (A) B and D only
- (B) A only
- (C) A, B and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

The salt makes ready-made tables of hashes useless.

</details>

**Q56.** *Virtual machines.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Type 1 hypervisor | **I** | The operating system inside |
| **B** | Type 2 hypervisor | **II** | Runs directly on the hardware |
| **C** | Guest | **III** | Runs as a program on an operating system |
| **D** | Paravirtualisation | **IV** | The guest knows that it is virtual |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-II, D-IV
- (C) A-II, B-I, C-III, D-IV
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-I, D-IV

Containers share the kernel of the host and are lighter.

</details>

**Q57.** *Access rights.* Revoking a right is generally harder with capability lists than with access lists because

- (A) Capabilities cannot be protected
- (B) Access lists are kept with each user
- (C) Capabilities have no object names
- (D) Capabilities for one object are spread over many domains

<details><summary>Show answer</summary>

**(D)** An access list sits with the object, so one search finds the entry. Capabilities must be traced in each domain.

</details>

**Q58.** *User authentication.* The main purpose of adding a random salt to each password before hashing is to

- (A) Remove the need to protect the password file
- (B) Make the hash shorter
- (C) Make equal passwords give different hashes and defeat precomputed tables
- (D) Allow the system to recover a forgotten password

<details><summary>Show answer</summary>

**(C)** An attacker must attack each password separately. The salt is not secret and hashes still cannot be reversed.

</details>

## 10. Linux and Windows

[Read this topic](../paper-2/unit-05/10-linux-and-windows.md) before you try questions 59 to 62.

**Q59.** *chmod.* What does chmod 640 file allow?

- (A) Owner reads, group writes, others run
- (B) Owner reads and writes, group reads, others nothing
- (C) Everyone reads and writes
- (D) Owner does all, group nothing

<details><summary>Show answer</summary>

**(B)** Owner reads and writes, group reads, others nothing

6 = rw, 4 = r, 0 = nothing.

</details>

**Q60.** *Commands.* Match each UNIX command with its use.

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

**Q61.** *Pipe.* What does the command line ls ∣ wc -l give?

- (A) The longest file name
- (B) The size of the folder in bytes
- (C) The number of entries in the folder
- (D) The number of words in all files

<details><summary>Show answer</summary>

**(C)** The number of entries in the folder

ls writes one name on each line, and wc -l counts lines.

</details>

**Q62.** *Linux.* Which are true?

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

## 11. Distributed systems

[Read this topic](../paper-2/unit-05/11-distributed-systems.md) before you try questions 63 to 67.

**Q63.** *Distributed words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Location transparency | **I** | The user does not see where a file lies |
| **B** | Scalability | **II** | Several copies of the data |
| **C** | Fault tolerance | **III** | It goes on after a failure |
| **D** | Replication | **IV** | The system can grow |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-III, D-II

Copies help against failures, but they must be kept equal.

</details>

**Q64.** *Lamport clock.* A process has the clock value 7 and receives a message with the time stamp 12. What is its new value?

- (A) 8
- (B) 12
- (C) 13
- (D) 20

<details><summary>Show answer</summary>

**(C)** 13

max(7, 12) + 1 = 13.

</details>

**Q65.** *Mutual exclusion.* How many messages does Ricart-Agrawala need for one entry with 8 processes?

- (A) 21
- (B) 16
- (C) 7
- (D) 14

<details><summary>Show answer</summary>

**(D)** 14

2 × (8 − 1) = 14: 7 requests and 7 replies.

</details>

**Q66.** *Stateless servers.* Read the assertion and the reason, then choose.

- **Assertion A:** A stateless file server recovers easily after a crash.
- **Reason R:** It keeps no facts about its clients between two requests.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Each request brings everything that is needed. NFS worked in this way for a long time.

</details>

**Q67.** *Distributed file systems.* A file keeps the same name when it is moved to another server. This property is

- (A) Statelessness
- (B) Location independence
- (C) Location transparency only
- (D) Session semantics

<details><summary>Show answer</summary>

**(B)** Transparency means that the name does not *show* where the file is. Independence is stronger: the name does not *change* when the file moves.

</details>
