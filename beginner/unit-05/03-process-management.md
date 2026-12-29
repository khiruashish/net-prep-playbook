# Process management

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*A running program and its life: scheduling, communication, synchronisation, critical section, semaphores*

**In this lesson:** the basics; Process states, with a picture; Creating processes; Interprocess communication; Race condition, worked; Peterson's solution, line by line; Semaphores and the classic problems; Counting with semaphores, more cases; What a PCB holds, and the four schedulers; Parts of a process; when a parent ends.

**Exam weight:** 28 questions in 17 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q74; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q52, Q70; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q5.

## Process states, with a picture

```mermaid
stateDiagram-v2
  [*] --> New
  New --> Ready: admitted
  Ready --> Running: chosen by the scheduler
  Running --> Ready: time up
  Running --> Waiting: needs input or disk
  Waiting --> Ready: input arrived
  Running --> [*]: finished
```

A process cannot go straight from waiting to running, or from ready to waiting.

**Schedulers:** **long-term** (which jobs enter memory), **short-term** (which gets the CPU; runs very often), **medium-term** (swaps out and in).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q75; [June 2025](../../previous-papers/sessions/june-2025.md) Q2.

## Creating processes

```c
int pid = fork();
if (pid == 0) printf("child");
else { wait(NULL); printf("parent"); }   // prints childparent
```

After fork there are two processes, each with its own copy of the variables. If one changes x, the other does not see it. Actual copying is delayed until a write (**copy-on-write**).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q76; [November 2020](../../previous-papers/sessions/november-2020.md) Q84; [November 2021](../../previous-papers/sessions/november-2021.md) Q74.

## Interprocess communication

| | Shared memory | Message passing |
|---|---|---|
| Speed | Fast after setup | Slower; the kernel helps each time |
| Clash handling | You must do it | Done for you |
| Across machines | No | Yes |

**Direct:** send to a named process. **Indirect:** through a mailbox. **Blocking (synchronous):** wait until done. **Non-blocking:** go on.

**Client-server:** **pipes** (parent and child on one machine), **sockets** (IP address + port), **remote procedure calls**.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q29; [June 2026](../../previous-papers/sessions/june-2026.md) Q97.

## Race condition, worked

count = 5. One process adds 1, another subtracts 1. Each does: read, change, write.

1. P reads 5. Q reads 5.
2. P writes 6.
3. Q writes 4.

The right answer is 5, but we got **4**. In another order we would get 6. So the three steps must run without interruption.

## Peterson's solution, line by line

```text
flag[i] = true          / I want to enter
turn = j                / but you go first
while (flag[j] and turn == j) wait
   ... critical section ...
flag[i] = false
```

It works for two processes. If both want to enter, turn has only one value, so exactly one waits. It gives all three: mutual exclusion, progress and bounded waiting. Modern CPUs may reorder memory steps, so real systems use hardware help such as **test-and-set** or **compare-and-swap**.

## Semaphores and the classic problems

```text
Producer                 Consumer
wait(empty)              wait(full)
wait(mutex)              wait(mutex)
  add an item              take an item
signal(mutex)            signal(mutex)
signal(full)             signal(empty)
```

Swapping the first two waits can cause deadlock: the producer holds mutex and waits for space that the consumer can never make.

- **Readers-writers:** many may read together, but a writer must be alone.
- **Dining philosophers:** five people, five forks, each needs two. If all take the left fork, all starve. Fixes: allow only four at the table, or make one take the right fork first.

**Busy waiting (spinlock)** keeps checking. It is fine for very short waits on multicore systems.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q69; [June 2023](../../previous-papers/sessions/june-2023.md) Q54; [December 2023](../../previous-papers/sessions/december-2023.md) Q53; [June 2025](../../previous-papers/sessions/june-2025.md) Q58.

## Counting with semaphores, more cases

Value after = start − (number of P) + (number of V). A negative value −k means k processes are waiting (in the blocking version).

**Worked example.** Start 1, three P and two V: 1 − 3 + 2 = 0.

**Worked example.** Start 10, then 12 P and x V, final 7: 10 − 12 + x = 7, so x = 9.

P and V must be **atomic**. The **dispatcher** hands the CPU to the process that the short-term scheduler has chosen; the time it takes is the **dispatch latency**.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q36; [November 2017](../../previous-papers/november-2017-paper-2.md) Q39, Q40; [July 2018](../../previous-papers/july-2018-paper-2.md) Q51, Q60; [June 2019](../../previous-papers/sessions/june-2019.md) Q46; [December 2019](../../previous-papers/sessions/december-2019.md) Q24; [June 2023](../../previous-papers/sessions/june-2023.md) Q58.

## What a PCB holds, and the four schedulers

**In the PCB:** process ID, state, program counter, CPU registers, scheduling facts, memory facts (page tables), open files, accounting. **Not** in it: the program's code and data themselves.

| Scheduler | Does |
|---|---|
| Long-term (job) | Lets jobs into the ready queue; controls how many are in memory |
| Medium-term | Swaps processes out and in |
| Short-term (CPU) | Chooses the next to run |
| I/O | Orders the device requests |

**Monitor:** a module in which only one process can be active at a time. **Critical region:** a language form of the same idea.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q75; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q85.

## Parts of a process; when a parent ends

| Part | Holds |
|---|---|
| Text | Program code |
| Data | Global variables |
| Heap | Memory asked for while running (malloc, new) |
| Stack | Function calls, local variables |

**Cascading termination:** some systems end all children when the parent ends. In Linux an orphan is given to another process instead.

**clone()** in Linux makes a task and lets you choose what is shared: memory, files, signals. **fork()** shares the least.

**n forks in a row** make 2ⁿ processes. Example: Three forks and then one print: 8 lines.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q84; [September 2022](../../previous-papers/sessions/september-2022.md) Q22; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q18; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q17.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q36: Semaphore 1; three waits, two signals.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q39: Who hands the CPU to the chosen process?
- Q40: Two atomic semaphore operations.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q51: Semaphore 10, then 12 P and x V, final value 7.
- Q60: Where does (forced) context switching never happen?

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/05-process-management.md), in the style of the exam.

---

[Previous: Operating system basics](../unit-05/02-operating-system-basics.md) · [Next: Threads](../unit-05/04-threads.md)
