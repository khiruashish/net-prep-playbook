# Multiprocessors

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Many processors sharing work: interconnection, arbitration, cache coherence, multicore*

**In this lesson:** the basics; Characteristics of multiprocessors; Interconnection structures compared; Interprocessor arbitration; Communication and synchronisation; Cache coherence and the MESI protocol; Multicore processors and false sharing; Gustafson's law and measuring supercomputers; Finishing time with n processors.

**Exam weight:** 12 questions in 9 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **multiprocessor** is one computer with several processors sharing the work, like several cooks in one kitchen.

- **Tightly coupled:** they share one memory. Fast, but they compete for it.
- **Loosely coupled:** each has its own memory, and they send messages.

**Ways to connect them:** a **common bus** (cheap, only one transfer at a time), a **crossbar switch** (a switch at every crossing, fast but costly), a **multistage network** (small switches in steps), and a **hypercube** (2ⁿ processors, each joined to n neighbours).

**Worked example.** A hypercube with 16 processors: 2⁴ = 16, so each has 4 neighbours, and the longest route is 4 steps.

**Arbitration** decides who uses the bus next: daisy chain, polling, or a fixed or rotating priority.

**Synchronisation** stops two processors changing the same data together. A **test-and-set** instruction checks and locks a variable in one step that cannot be interrupted.

**Cache coherence:** each processor has its own cache. If one changes a value, the others may hold an old copy. **Snooping** makes every cache watch the bus. **Write-invalidate** tells the others to throw their copy away, and **write-update** sends them the new value. **MESI** labels each block Modified, Exclusive, Shared or Invalid.

**Multicore** means several processors on one chip.

**Amdahl's law:** speed-up = 1 / (s + (1 − s)/n), where s is the part that cannot be shared.

**Worked example.** 20% cannot be shared and there are 4 processors: 1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5 times.

**Exam tip.** Even with endless processors, Amdahl's limit is 1/s. For s = 20% that is 5.

**Quick check.** A crossbar joins 8 processors to 8 memories. How many crossing points?

<details>
<summary>Show the answer</summary>

8 × 8 = 64.

</details>

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q20; [June 2023](../../previous-papers/sessions/june-2023.md) Q62; [June 2026](../../previous-papers/sessions/june-2026.md) Q73.

## Characteristics of multiprocessors

Sharing work gives speed, and if one processor fails the others can go on. Work is shared in two ways: many separate jobs, or one job cut into parts.

| | Shared memory (tight) | Distributed memory (loose) |
|---|---|---|
| Talk through | Common variables | Messages |
| Speed of talking | Fast | Slower |
| Grows to | Tens of processors | Thousands |

**UMA:** every processor reaches all memory equally fast. **NUMA:** its own part is nearer.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q44; [September 2022](../../previous-papers/sessions/september-2022.md) Q80; [December 2023](../../previous-papers/sessions/december-2023.md) Q51.

## Interconnection structures compared

| Structure | Cost | Weak point |
|---|---|---|
| Common bus | Lowest | One transfer at a time |
| Multiport memory | High | Many wires at each memory |
| Crossbar | n × m switches | Cost grows fast |
| Multistage (omega) | (n/2) log₂ n switches | Can block |
| Hypercube | n log₂ n / 2 links | Needs 2ᵏ processors |

**Worked example.** Omega network for 8: 3 stages × 4 switches = 12 small 2 × 2 switches. A crossbar needs 64 crosspoints.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q4.

## Interprocessor arbitration

Only one may use the shared bus. **Static** priority is fixed, such as a daisy chain. **Dynamic** priority changes: **time slice** (equal turns), **rotating** (the last user goes to the end), **LRU** (the one that waited longest since its last use), **FIFO** (order of asking).

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q17.

## Communication and synchronisation

Processors leave messages for each other in shared memory, like notes in a mailbox. To stop two from changing the same thing, a **semaphore** or lock guards it.

```text
wait:  TEST-AND-SET lock    / read the old value and set 1, in one step
       if old value was 1, go to wait
       ... use the shared data ...
       lock = 0
```

Reading and setting must be a single step. If they were two, both processors might see 0 and enter together.

## Cache coherence and the MESI protocol

Processor P1 and P2 both keep a copy of x = 5. P1 writes 7. P2 still sees 5: the caches are **incoherent**.

| State | Meaning |
|---|---|
| Modified | Only copy, changed, memory is old |
| Exclusive | Only copy, same as memory |
| Shared | Others may have it, same as memory |
| Invalid | Do not use |

When P1 writes, its copy becomes Modified and P2's becomes Invalid. When P2 reads again, P1 supplies the new value and both become Shared.

**Directory-based** schemes keep a list of who has each block. They suit large machines with no shared bus to watch.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q88.

## Multicore processors and false sharing

A **multicore** chip has several full processors that usually have their own L1 and L2 caches and share an L3. More cores help only if the program is split into threads.

**False sharing:** two cores change different variables that happen to lie in the same cache block. The block keeps jumping between them and the program slows down.

## Gustafson's law and measuring supercomputers

**Amdahl:** the problem size is fixed. Example: 5% sequential, endless processors: at most 1/0.05 = **20** times. With 20 processors: 1/(0.05 + 0.95/20) ≈ 10.3.

**Gustafson:** with more processors we solve bigger problems, so speed-up = n − s(n − 1). Example: 20 processors, s = 5%: 20 − 0.95 = 19.05.

**FLOPS** counts floating-point operations per second: tera 10¹², peta 10¹⁵, exa 10¹⁸. The **TOP500** list ranks machines twice a year, so check the newest list and do not learn an old name.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q46, Q50.

## Finishing time with n processors

Time = serial part + parallel part ÷ n.

**Worked example.** Serial 300 cycles, parallel 900 cycles, 9 processors: 300 + 100 = **400**. Speed-up = 1200/400 = 3.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q84.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q46: Fastest supercomputer (2017).
- Q50: Amdahl's law with a 5% sequential part.

---

[Previous: Memory hierarchy](../unit-02/11-memory-hierarchy.md) · [Next: Language design and translation](../unit-03/01-language-design-and-translation.md)
