# Processes, threads and synchronisation

[Back to Unit 5](../05-system-software-operating-system.md)

**Syllabus covered:** process scheduling and operations; interprocess communication; client-server communication; critical section; Peterson's solution; semaphores; threads, multicore programming, multithreading models, thread libraries, implicit threading and threading issues.

## Process

**Start here.** A program is a recipe on paper. A *process* is the cooking: ingredients, tools, and the step you are at.

| Memory part | Holds |
|---|---|
| Text | Code |
| Data | Global and static variables |
| Heap | `malloc`, `new`; grows up |
| Stack | Calls and local variables; grows down |

```mermaid
stateDiagram-v2
  New --> Ready: admitted
  Ready --> Running: dispatched
  Running --> Ready: time is up
  Running --> Waiting: asks for I/O
  Waiting --> Ready: I/O done
  Running --> Terminated: exit
```

A waiting process goes to **ready**, never directly to running.

The **process control block** (PCB) keeps the state, program counter, registers, memory limits and open files. A **context switch** saves one PCB and loads another. It is pure overhead.

| Scheduler | Chooses | Runs |
|---|---|---|
| Long-term | Which jobs enter memory | Rarely |
| Medium-term | Which to swap out | Sometimes |
| Short-term | Who gets the CPU next | Very often |

### fork

`fork()` makes a copy. It returns **0 in the child** and the child's number in the parent.

n calls in a row give **2ⁿ** processes. For `fork(); fork(); fork(); printf("x");`, x is printed **8** times.

**Worked example.** `if (fork() && fork()) printf("x");` The parent's first call is non-zero, so it calls again. Only the original parent sees two non-zero values, so x is printed **once**; there are 3 processes.

**Zombie:** has ended, but the parent has not called `wait`. **Orphan:** the parent ended first; init adopts it.

## Interprocess communication

| | Shared memory | Message passing |
|---|---|---|
| Speed | Fast after set-up | A system call each time |
| Synchronisation | Your job | Done by the kernel |
| Across machines | No | Yes |

**Client-server:** sockets (IP address + port), remote procedure calls (a *stub* packs the parameters), pipes. An ordinary pipe is one-way and joins related processes; a *named* pipe joins any.

## Threads

**Start here.** Threads are several cooks in one kitchen. They share the kitchen (code, data, heap, files), but each has a **stack, registers and program counter** of its own.

| | Process | Thread |
|---|---|---|
| Creating, switching | Slow | Fast |
| Memory | Separate | Shared |
| A crash | Stays inside | Can end all threads |

| Model | User : kernel threads | Problem |
|---|---|---|
| Many-to-one | n : 1 | One blocking call stops all; no use of several cores |
| One-to-one | 1 : 1 (Linux, Windows) | Many kernel threads cost memory |
| Many-to-many | n : m | Complex |

Java's virtual threads (since version 21) use many-to-many.

- **Concurrency:** progress on several tasks. **Parallelism:** at the same instant, which needs several cores. *Data* parallelism does the same work on parts of the data; *task* parallelism does different work.
- **Libraries:** Pthreads, Windows threads, Java threads.
- **Implicit threading:** thread pools, fork-join, OpenMP, Grand Central Dispatch. You describe tasks, and the library makes the threads.
- **Issues:** does fork copy all threads? Which thread gets a signal? Cancel at once (*asynchronous*) or at a safe point (*deferred*)?

## The critical-section problem

**Start here.** Two people take money from one account at the same time. `count++` is really three steps: read, add, write. If they mix, one update is lost. This is a **race condition**.

With count = 5, one ++ and one −− can leave 4, 5 or 6.

**A correct solution needs**

1. **Mutual exclusion:** at most one inside.
2. **Progress:** if nobody is inside, the choice is not blocked by those who do not want to enter.
3. **Bounded waiting:** nobody waits for ever.

### Peterson's solution (two processes)

```c
flag[i] = true;          // I want to enter
turn = j;                // but you may go first
while (flag[j] && turn == j) ;   // wait
/* critical section */
flag[i] = false;
```

`turn` can hold only one value, so both cannot pass. All three conditions hold. Strict alternation with only `turn` fails **progress**; only `flag` can **deadlock**. On modern CPUs it also needs memory barriers.

**Hardware help:** test-and-set, compare-and-swap. A simple test-and-set lock does not give bounded waiting.

## Semaphores

A semaphore is an integer with two *atomic* operations.

- **wait (P):** subtract 1; if the result is negative, sleep.
- **signal (V):** add 1; if someone sleeps, wake one.

With this definition a value of −3 means **3 processes are waiting**.

| Use | Start value |
|---|---|
| Mutual exclusion | 1 |
| Counting n resources | n |
| Order: B after A | 0 |

**Exam pattern.** S = 7, then 20 waits and 15 signals: 7 − 20 + 15 = **2**.

### Producer and consumer

mutex = 1, empty = n, full = 0

| Producer | Consumer |
|---|---|
| wait(empty) | wait(full) |
| wait(mutex) | wait(mutex) |
| add an item | remove an item |
| signal(mutex) | signal(mutex) |
| signal(full) | signal(empty) |

**Trap.** If the first two waits are exchanged, a producer may hold mutex while the buffer is full: **deadlock**. The order of the signals does not matter for safety.

### Other classic problems

- **Readers-writers:** many readers *or* one writer. The first version can starve writers.
- **Dining philosophers:** five people, five forks. If all take the left fork, deadlock. Cures: allow only four to sit, take both forks at once, or let one person take the right fork first.

**Monitor:** a class in which only one thread at a time can be active, with *condition variables* (wait, signal). Java's `synchronized`, `wait` and `notify` follow it.

| | Semaphore signal | Condition signal |
|---|---|---|
| Nobody waiting | Remembered (+1) | **Lost** |

**Expert note.** A **spinlock** wastes CPU, but is good for very short waits on a multicore. **Priority inversion:** a low-priority thread holds a lock that a high one needs, while a medium one runs. *Priority inheritance* cures it.

## Check yourself

1. How many *new* processes do four fork() calls in a row create?
2. Which parts does a thread not share?
3. S starts at 3. After 5 waits, how many processes are blocked?
4. A solution lets P0 and P1 enter only in strict turns. Which condition fails?

<details>
<summary>Show answers</summary>

1. **15**.
2. **Stack, registers, program counter**.
3. **2**.
4. **Progress**.

</details>
