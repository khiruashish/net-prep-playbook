# Multiprocessors

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*Many processors sharing work: interconnection, arbitration, cache coherence, multicore*

**Exam weight:** 12 questions in 9 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

One cashier can only be so quick. Opening more counters helps, but the cashiers must share one stock list and not sell the same item twice. That is the multiprocessor problem.

### Words you need first

| Word | Meaning |
|---|---|
| **Multiprocessor** | several CPUs that share memory |
| **Multicore** | several CPUs on one chip |
| **Shared memory** | memory used by all |
| **Coherence** | all copies agree |
| **Arbitration** | deciding who uses the bus |

### The whole picture

```mermaid
flowchart TD
P1[CPU 1 + cache] --- B[Interconnection]
P2[CPU 2 + cache] --- B
P3[CPU 3 + cache] --- B
B --- M[(Shared memory)]
```

### Characteristics of multiprocessors: the basics

Two or more CPUs work under one operating system. Tightly coupled systems share memory; loosely coupled systems send messages.

**Advantages**

- More speed
- Keeps working if one CPU fails

**Disadvantages and limits**

- Complex software
- Speed-up is less than the number of CPUs

**Where it is used**

- Servers, simulation

### Interconnection structures

The paths between CPUs and memory.

**Main points**

- **Common bus:** cheap, one at a time
- **Crossbar:** many at once, costly
- **Multistage network:** a compromise
- **Hypercube:** n links for each of 2ⁿ nodes
- Multiport memory

**Advantages**

- **Bus:** cheap
- **Crossbar:** no waiting for different memories
- **Hypercube:** short ways

**Disadvantages and limits**

- **Bus:** crowded
- **Crossbar:** very many switches
- **Hypercube:** complicated wiring

### Interprocessor arbitration: the basics

A rule for who gets the bus: fixed priority by daisy chain, or changing priority such as rotating or first come first served.

**Advantages**

- **Fixed priority:** simple
- **Rotating:** fair

**Disadvantages and limits**

- **Fixed priority:** the last one may wait for ever

> **Common mistake:** Fixed priority may starve the last unit.

### Interprocessor communication and synchronisation

CPUs leave messages in shared memory and use a lock (test-and-set, semaphore) so that only one changes data at a time.

**Picture it:** A key for a single bathroom.

**Disadvantages and limits**

- Waiting for a lock wastes time

**Where it is used**

- Shared counters, queues, parallel programs

### Cache coherence: the basics

If CPU 1 changes x in its cache, the old x in CPU 2's cache is wrong. Protocols such as MESI fix this.

**Main points**

- **Write-invalidate:** tell others to throw away their copy
- **Write-update:** send the new value
- **Snooping:** all watch the bus
- **Directory:** a list says who has a copy

**Disadvantages and limits**

- Extra traffic

### Multicore processors

Two or more complete processors on one chip.

**Advantages**

- More work without a higher clock, so less heat

**Disadvantages and limits**

- Old one-thread programs gain nothing

**Where it is used**

- Phones, laptops, servers

## Learn

### The basics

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

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q20; [June 2023](../../previous-papers/2023.md?id=june-2023) Q62; [June 2026](../../previous-papers/2026.md?id=june-2026) Q73.

### Characteristics of multiprocessors

Sharing work gives speed, and if one processor fails the others can go on. Work is shared in two ways: many separate jobs, or one job cut into parts.

| | Shared memory (tight) | Distributed memory (loose) |
|---|---|---|
| Talk through | Common variables | Messages |
| Speed of talking | Fast | Slower |
| Grows to | Tens of processors | Thousands |

**UMA:** every processor reaches all memory equally fast. **NUMA:** its own part is nearer.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q44; [September 2022](../../previous-papers/2022.md?id=september-2022) Q80; [December 2023](../../previous-papers/2023.md?id=december-2023) Q51.

### Interconnection structures compared

![Crossbar: every processor can reach every memory through its own crosspoint](../../assets/diagrams/crossbar-switch.svg)

*Crossbar: pink points are switched on. Four transfers run together.*

![Omega network for 8 processors: 3 stages of four 2 × 2 switches, joined by perfect shuffles](../../assets/diagrams/omega-network.svg)

*Omega network.*

![Hypercube of 8 nodes: neighbours differ in exactly one bit](../../assets/diagrams/hypercube.svg)

*Hypercube with 2³ nodes.*

| Structure | Cost | Weak point |
|---|---|---|
| Common bus | Lowest | One transfer at a time |
| Multiport memory | High | Many wires at each memory |
| Crossbar | n × m switches | Cost grows fast |
| Multistage (omega) | (n/2) log₂ n switches | Can block |
| Hypercube | n log₂ n / 2 links | Needs 2ᵏ processors |

**Worked example.** Omega network for 8: 3 stages × 4 switches = 12 small 2 × 2 switches. A crossbar needs 64 crosspoints.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q4.

### Interprocessor arbitration

Only one may use the shared bus. **Static** priority is fixed, such as a daisy chain. **Dynamic** priority changes: **time slice** (equal turns), **rotating** (the last user goes to the end), **LRU** (the one that waited longest since its last use), **FIFO** (order of asking).

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q17.

### Communication and synchronisation

Processors leave messages for each other in shared memory, like notes in a mailbox. To stop two from changing the same thing, a **semaphore** or lock guards it.

```text
wait:  TEST-AND-SET lock    / read the old value and set 1, in one step
       if old value was 1, go to wait
       ... use the shared data ...
       lock = 0
```

Reading and setting must be a single step. If they were two, both processors might see 0 and enter together.

### Cache coherence and the MESI protocol

Processor P1 and P2 both keep a copy of x = 5. P1 writes 7. P2 still sees 5: the caches are **incoherent**.

```mermaid
flowchart TD
  M["Modified: only copy, changed"]
  E["Exclusive: only copy, clean"]
  S["Shared: others may have it"]
  I["Invalid: do not use"]
  E -->|"write"| M
  E -->|"other reads"| S
  M -->|"other reads"| S
  S -->|"other writes"| I
  I -->|"read miss"| S
```

| State | Meaning |
|---|---|
| Modified | Only copy, changed, memory is old |
| Exclusive | Only copy, same as memory |
| Shared | Others may have it, same as memory |
| Invalid | Do not use |

When P1 writes, its copy becomes Modified and P2's becomes Invalid. When P2 reads again, P1 supplies the new value and both become Shared.

**Directory-based** schemes keep a list of who has each block. They suit large machines with no shared bus to watch.

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q88.

### Multicore processors and false sharing

A **multicore** chip has several full processors that usually have their own L1 and L2 caches and share an L3. More cores help only if the program is split into threads.

**False sharing:** two cores change different variables that happen to lie in the same cache block. The block keeps jumping between them and the program slows down.

### Gustafson's law and measuring supercomputers

**Amdahl:** the problem size is fixed. Example: 5% sequential, endless processors: at most 1/0.05 = **20** times. With 20 processors: 1/(0.05 + 0.95/20) ≈ 10.3.

**Gustafson:** with more processors we solve bigger problems, so speed-up = n − s(n − 1). Example: 20 processors, s = 5%: 20 − 0.95 = 19.05.

**FLOPS** counts floating-point operations per second: tera 10¹², peta 10¹⁵, exa 10¹⁸. The **TOP500** list ranks machines twice a year, so check the newest list and do not learn an old name.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q46, Q50.

### Finishing time with n processors

Time = serial part + parallel part ÷ n.

**Worked example.** Serial 300 cycles, parallel 900 cycles, 9 processors: 300 + 100 = **400**. Speed-up = 1200/400 = 3.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q84.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Hypercube, crossbar and omega network

Count nodes, links and switches from the size.

**1.** In a 4-cube, how many steps are there from node 1100 to node 0000?

<details><summary>Show the working</summary>

- Each step changes one bit, so count the bits that differ.
- 1100 ⊕ 0000 = 1100
- **2 steps**

</details>

**2.** In a 3-cube, how many steps are there from node 110 to node 101?

<details><summary>Show the working</summary>

- Each step changes one bit, so count the bits that differ.
- 110 ⊕ 101 = 011
- **2 steps**

</details>

**3.** How many processors, links and at most how many steps are there in a 7-dimensional hypercube?

<details><summary>Show the working</summary>

- Processors = 2⁷ = **128**
- Each has 7 links, and each link joins two: 128 × 7 ÷ 2 = **448 links**
- Longest shortest path = **7 steps**, one for each bit

</details>

**4.** How many crosspoints does a crossbar switch need for 15 processors and 26 memory modules?

<details><summary>Show the working</summary>

- There is one switch wherever a processor line crosses a memory line.
- 15 × 26 = **390**

</details>

**5.** In a 2-cube, how many steps are there from node 10 to node 11?

<details><summary>Show the working</summary>

- Each step changes one bit, so count the bits that differ.
- 10 ⊕ 11 = 01
- **1 step**

</details>

**6.** How many processors, links and at most how many steps are there in a 4-dimensional hypercube?

<details><summary>Show the working</summary>

- Processors = 2⁴ = **16**
- Each has 4 links, and each link joins two: 16 × 4 ÷ 2 = **32 links**
- Longest shortest path = **4 steps**, one for each bit

</details>

**7.** How many processors, links and at most how many steps are there in a 2-dimensional hypercube?

<details><summary>Show the working</summary>

- Processors = 2² = **4**
- Each has 2 links, and each link joins two: 4 × 2 ÷ 2 = **4 links**
- Longest shortest path = **2 steps**, one for each bit

</details>

**8.** How many stages and 2×2 switches does a 16×16 omega network need?

<details><summary>Show the working</summary>

- Stages = log₂ 16 = **4**
- Switches in each stage = 16 ÷ 2 = 8
- 4 × 8 = **32 switches**

</details>

**9.** How many stages and 2×2 switches does a 64×64 omega network need?

<details><summary>Show the working</summary>

- Stages = log₂ 64 = **6**
- Switches in each stage = 64 ÷ 2 = 32
- 6 × 32 = **192 switches**

</details>

**10.** How many crosspoints does a crossbar switch need for 26 processors and 6 memory modules?

<details><summary>Show the working</summary>

- There is one switch wherever a processor line crosses a memory line.
- 26 × 6 = **156**

</details>

**11.** How many stages and 2×2 switches does a 32×32 omega network need?

<details><summary>Show the working</summary>

- Stages = log₂ 32 = **5**
- Switches in each stage = 32 ÷ 2 = 16
- 5 × 16 = **80 switches**

</details>

**12.** How many crosspoints does a crossbar switch need for 14 processors and 22 memory modules?

<details><summary>Show the working</summary>

- There is one switch wherever a processor line crosses a memory line.
- 14 × 22 = **308**

</details>

**13.** In a 6-cube, how many steps are there from node 111101 to node 110000?

<details><summary>Show the working</summary>

- Each step changes one bit, so count the bits that differ.
- 111101 ⊕ 110000 = 001101
- **3 steps**

</details>

**14.** How many crosspoints does a crossbar switch need for 16 processors and 24 memory modules?

<details><summary>Show the working</summary>

- There is one switch wherever a processor line crosses a memory line.
- 16 × 24 = **384**

</details>

**15.** How many crosspoints does a crossbar switch need for 8 processors and 20 memory modules?

<details><summary>Show the working</summary>

- There is one switch wherever a processor line crosses a memory line.
- 8 × 20 = **160**

</details>

**16.** In a 4-cube, how many steps are there from node 1001 to node 0011?

<details><summary>Show the working</summary>

- Each step changes one bit, so count the bits that differ.
- 1001 ⊕ 0011 = 1010
- **2 steps**

</details>

**17.** How many processors, links and at most how many steps are there in a 5-dimensional hypercube?

<details><summary>Show the working</summary>

- Processors = 2⁵ = **32**
- Each has 5 links, and each link joins two: 32 × 5 ÷ 2 = **80 links**
- Longest shortest path = **5 steps**, one for each bit

</details>

**18.** How many stages and 2×2 switches does a 128×128 omega network need?

<details><summary>Show the working</summary>

- Stages = log₂ 128 = **7**
- Switches in each stage = 128 ÷ 2 = 64
- 7 × 64 = **448 switches**

</details>

**19.** In a 7-cube, how many steps are there from node 0111000 to node 0011110?

<details><summary>Show the working</summary>

- Each step changes one bit, so count the bits that differ.
- 0111000 ⊕ 0011110 = 0100110
- **3 steps**

</details>

**20.** In a 6-cube, how many steps are there from node 011101 to node 011110?

<details><summary>Show the working</summary>

- Each step changes one bit, so count the bits that differ.
- 011101 ⊕ 011110 = 000011
- **2 steps**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Multiprocessors

| | Tightly coupled | Loosely coupled |
|---|---|---|
| Memory | Shared | Each has its own |
| Talk by | Shared variables | Messages |
| Example | Multicore PC | Cluster |

**UMA:** equal memory time for all processors. **NUMA:** near memory is faster.

#### Interconnection for p processors

| Network | Switches or links | Note |
|---|---|---|
| Shared bus | 1 | Cheap; becomes a bottleneck |
| Crossbar | p² switches | Non-blocking, costly |
| Omega (multistage) | (p/2) log₂ p switches of 2 × 2 | Can block |
| Hypercube, p = 2ⁿ | degree n, longest path n | Route by XOR of the addresses |
| Mesh, √p × √p | longest path 2(√p − 1) | Simple to build |

For p = 8: the Omega network has 3 stages of 4 = **12** switches. In a hypercube, from 010 to 111 the XOR is 101, so there are **2** hops.

**Arbitration** decides who gets the bus: daisy chain, parallel priority, or rotating priority.

#### Synchronisation

Two processors must not enter a critical section together. Hardware gives an *atomic* instruction: test-and-set or compare-and-swap. Java's `AtomicInteger` uses compare-and-swap.

#### Cache coherence

**Start here.** Two cores hold a copy of x = 5. One writes 6. The other still sees 5. Coherence stops this.

- **Snooping:** every cache watches the bus. Good for small systems.
- **Directory:** a table records who has a copy. Good for large systems.

**MESI states**

| State | Only copy? | Same as memory? |
|---|---|---|
| Modified | Yes | No |
| Exclusive | Yes | Yes |
| Shared | No | Yes |
| Invalid | – | – |

```mermaid
stateDiagram-v2
  I --> E: read miss, no other copy
  I --> S: read miss, others have it
  I --> M: write miss
  E --> M: write, no bus message
  S --> M: write, invalidate others
  M --> S: another core reads, write back
  E --> S: another core reads
  M --> I: another core writes
  S --> I: another core writes
```

**Expert note.** *False sharing:* two cores use different variables in the same cache block, so the block jumps between them. Java's `@Contended` adds padding to avoid it. **Coherence** is about one address; **consistency** is about the order of accesses to *different* addresses.

**Multicore:** several cores on one chip, usually with private L1 and L2 and a shared L3 cache.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many 2 × 2 switches are in a 16 × 16 Omega network?

<details>
<summary>Show answers</summary>

1. **32**. 8 × 4.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Connections.* Match each network with its property.

| | List I | | List II |
|---|---|---|---|
| **A** | Shared bus | **I** | Small switches in several steps |
| **B** | Crossbar | **II** | Any free pair can talk, but it is costly |
| **C** | Hypercube | **III** | 2ⁿ nodes with n neighbours each |
| **D** | Multistage network | **IV** | Cheap, but only one transfer at a time |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-IV, B-II, C-III, D-I
- (C) A-IV, B-II, C-I, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

The Omega network is a multistage network.

</details>

**Q2.** *Amdahl.* 90% of a program can run in parallel. What is the speed-up with 9 processors?

- (A) 10
- (B) 8.1
- (C) 5
- (D) 9

<details><summary>Show answer</summary>

**(C)** 5

1/(0.1 + 0.9/9) = 1/0.2 = 5.

</details>

**Q3.** *Memory of multiprocessors.* Which are true?

- **A.** In UMA, all memory is equally far from every processor
- **B.** In NUMA, the own memory is quicker
- **C.** In a loosely coupled system all processors share one memory
- **D.** Private caches can cause coherence problems

Options:

- (A) A, B and D only
- (B) A only
- (C) D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Loosely coupled processors have their own memory and send messages.

</details>

**Q4.** *Test and set.* Why must "test and set" be one step that cannot be divided?

- (A) So that the clock can be slower
- (B) So that the program becomes shorter
- (C) So that two processors cannot both see the lock free
- (D) So that the cache is emptied

<details><summary>Show answer</summary>

**(C)** So that two processors cannot both see the lock free

Between a separate test and a separate set, another processor could slip in.

</details>

## Past papers

10 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 73 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 84 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 51 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 62 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 4, 80 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 88 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 44 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 17, 20 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q46: Fastest supercomputer (2017).
- Q50: Amdahl's law with a 5% sequential part.
