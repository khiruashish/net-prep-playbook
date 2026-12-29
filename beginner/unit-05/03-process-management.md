# Process management

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*A running program and its life: scheduling, communication, synchronisation, critical section, semaphores*

**In this lesson:** the basics; Process states, with a picture; Creating processes; Interprocess communication; Race condition, worked; Peterson's solution, line by line; Semaphores and the classic problems.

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

## Creating processes

```c
int pid = fork();
if (pid == 0) printf("child");
else { wait(NULL); printf("parent"); }   // prints childparent
```

After fork there are two processes, each with its own copy of the variables. If one changes x, the other does not see it. Actual copying is delayed until a write (**copy-on-write**).

## Interprocess communication

| | Shared memory | Message passing |
|---|---|---|
| Speed | Fast after setup | Slower; the kernel helps each time |
| Clash handling | You must do it | Done for you |
| Across machines | No | Yes |

**Direct:** send to a named process. **Indirect:** through a mailbox. **Blocking (synchronous):** wait until done. **Non-blocking:** go on.

**Client-server:** **pipes** (parent and child on one machine), **sockets** (IP address + port), **remote procedure calls**.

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

---

[Previous: Operating system basics](../unit-05/02-operating-system-basics.md) · [Next: Threads](../unit-05/04-threads.md)
