# CPU scheduling

[Unit 5: System Software and Operating System](../05-system-software-operating-system.md)

*Who uses the processor next: FCFS, SJF, priority, round robin, multilevel queues*

**Exam weight:** 25 questions in 15 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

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

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q73; [November 2021](../../previous-papers/2021.md?id=november-2021) Q75; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q51; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q51, Q88; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q55; [December 2024](../../previous-papers/2024.md?id=december-2024) Q98.

### Scheduling criteria

Good scheduling means **high** CPU use and throughput, and **low** turnaround, waiting and response times. Batch systems care about turnaround. Interactive systems care about response.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q74.

### Jobs with different arrival times, worked

| Process | Arrival | Burst |
|---|---|---|
| P1 | 0 | 7 |
| P2 | 2 | 4 |
| P3 | 4 | 1 |
| P4 | 5 | 4 |

**SRTF (shortest remaining time):** P1 0–2, P2 2–4, P3 4–5, P2 5–7, P4 7–11, P1 11–16.

| | Finish | Turnaround | Waiting |
|---|---|---|---|
| P1 | 16 | 16 | 9 |
| P2 | 7 | 5 | 1 |
| P3 | 5 | 1 | 0 |
| P4 | 11 | 6 | 2 |

Average waiting = 12/4 = **3**. With non-preemptive SJF the order is P1, P3, P2, P4 and the average is 4.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q45; [December 2019](../../previous-papers/2019.md?id=december-2019) Q30; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q52; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q20; [June 2023](../../previous-papers/2023.md?id=june-2023) Q42; [December 2024](../../previous-papers/2024.md?id=december-2024) Q99; [June 2025](../../previous-papers/2025.md?id=june-2025) Q67.

### Guessing the next burst

SJF needs the length of the next burst, so we estimate it: next = α × last real + (1 − α) × last guess.

**Worked example.** α = 0.5, last guess 10, real 6: next guess = 3 + 5 = 8.

### Priority scheduling, worked

Smaller number = more important. P1 (burst 10, priority 3), P2 (1, 1), P3 (2, 4), P4 (1, 5), P5 (5, 2), all at time 0.

```mermaid
flowchart TD
  N0["Waiting too long: starvation"] --> N1
  N1["Aging: raise the priority slowly"] --> N2
  N2["The process runs at last"]
```

Order: P2, P5, P1, P3, P4. Waits: P2 0, P5 1, P1 6, P3 16, P4 18. Average = 41/5 = **8.2**.

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q77, Q96; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q81.

### Thread and multiprocessor scheduling

**Process contention scope:** threads of one process compete, managed by the library. **System contention scope:** all threads compete, managed by the OS.

With several processors: **asymmetric** (one master decides) or **symmetric** (each decides for itself). **Processor affinity** keeps a process on the same CPU, because its cache is warm. **Load balancing** moves work from busy to idle ones: **push** or **pull** migration.

### Real-time scheduling

Jobs repeat with a period and must finish in time.

```mermaid
flowchart LR
  R["Real-time"] --> N0["Hard: a late answer is a failure"]
  R --> N1["Soft: a late answer is only bad"]
  R --> N2["Rate monotonic: shortest period first"]
  R --> N3["EDF: earliest deadline first"]
```

- **Rate monotonic:** a shorter period gets a higher fixed priority. Surely safe if use ≤ n(2^(1/n) − 1): 0.83 for two jobs, about 0.69 for many.
- **Earliest deadline first (EDF):** the nearest deadline runs first. Works up to 100% use.

**Worked example.** Jobs (time 20, period 50) and (35, 100): use = 0.4 + 0.35 = 0.75, which is below 0.83. Rate monotonic works.

**Worked example.** Jobs (25, 50) and (35, 80): use = 0.5 + 0.4375 = 0.94. Above 0.83, so rate monotonic is not guaranteed (here it fails), but EDF works.

**Asked in:** [June 2026](../../previous-papers/2026.md?id=june-2026) Q92.

### Fair-share scheduling and starvation

**Fair share:** the CPU is divided among **groups** first, then among the group's processes. If user A runs 9 programs and user B runs 1, plain round robin gives A 90%. Fair share gives each 50%.

**Can starve:** SJF, SRTF, priority without ageing, multilevel queues. **Cannot starve:** FCFS, round robin.

**Lottery scheduling:** give tickets and draw one; more tickets, more CPU.

**Worked example.** SRTF: A (arrives 0, burst 5), B (1, 2), C (3, 1). A 0–1, B 1–3, C 3–4, A 4–8. Waits: A 3, B 0, C 0. Average 1.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q52; [December 2016](../../previous-papers/december-2016-paper-2.md) Q39; [July 2018](../../previous-papers/july-2018-paper-2.md) Q59.

### HRRN, weighted turnaround and Little's rule

**Highest response ratio next:** choose the largest (waiting + burst)/burst. Long waiting raises the ratio, so nobody starves.

**Worked example.** A waited 9 ms, burst 3: 12/3 = 4. B waited 4 ms, burst 1: 5/1 = 5. **B** runs first.

**Weighted turnaround** = turnaround ÷ burst. Example: Turnaround 12, burst 4: 3.

**Little's rule:** jobs in the queue = arrivals per second × waiting time. Example: 12 waiting, 4 arrive each second: 3 seconds.

**Aging** also cures starvation: the priority of a waiting process slowly rises.

**Rate monotonic, worked:** period 50 ms, work 20 ms: use 20/50 = 0.4, rate 1/0.05 = 20 Hz.

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q97, Q100; [June 2025](../../previous-papers/2025.md?id=june-2025) Q4; [June 2026](../../previous-papers/2026.md?id=june-2026) Q92.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Measures

**Start here.** Think of a bank with one counter.

| Measure | Meaning | Want |
|---|---|---|
| Turnaround | Finish − arrival | Small |
| Waiting | Turnaround − burst | Small |
| Response | First service − arrival | Small |
| Throughput | Jobs finished per second | Large |
| CPU use | Busy ÷ total | Large |

### Algorithms on one example

![Gantt charts for FCFS, SJF, SRTF and round robin on the same four processes](../../assets/diagrams/gantt-scheduling.svg)

| Process | Arrival | Burst |
|---|---|---|
| P1 | 0 | 7 |
| P2 | 2 | 4 |
| P3 | 4 | 1 |
| P4 | 5 | 4 |

| Algorithm | Order (finish times) | Average turnaround | Average waiting |
|---|---|---|---|
| FCFS | P1 (7), P2 (11), P3 (12), P4 (16) | 8.75 | **4.75** |
| SJF, non-preemptive | P1 (7), P3 (8), P2 (12), P4 (16) | 8 | **4** |
| SRTF, preemptive | P1 (2), P2 (4), P3 (5), P2 (7), P4 (11), P1 (16) | 7 | **3** |
| Round robin, quantum 2 | P1 (2), P2 (4), P1 (6), P3 (7), P2 (9), P4 (11), P1 (13), P4 (15), P1 (16) | 9 | **5** |

(In round robin, a process that arrives at the moment when another's time is up goes into the queue first.)

| Algorithm | Good | Bad |
|---|---|---|
| FCFS | Simple | **Convoy effect:** short jobs behind a long one |
| SJF | Least average wait if all arrive together | Long jobs may starve; bursts must be guessed |
| SRTF | Least average wait of all | More switches, starvation |
| Priority | Important jobs first | Starvation; cure: **aging** |
| Round robin | Quick response | Depends on the quantum |

**Quantum.** Very large = FCFS. Very small = the CPU mostly switches. A common rule: 80% of bursts should be shorter than it.

**Guess the next burst:** τₙ₊₁ = αtₙ + (1 − α)τₙ. With α = 0.5, a guess of 10 and a real 6, the next guess is **8**.

**HRRN** picks the largest (waiting + burst)/burst. It favours short jobs but does not starve long ones.

**Multilevel queue:** fixed classes. **Multilevel feedback queue:** a process that uses its whole quantum moves down; one that waits long moves up. It is the most general scheme.

### Threads, multiprocessors, real time

- **Contention scope:** *process scope* (threads of one process compete, chosen by the library) or *system scope* (all threads, chosen by the kernel).
- **Multiprocessor:** one queue for all, or one for each CPU. **Processor affinity** keeps a thread near its warm cache. **Load balancing** moves threads by *push* or *pull*. The two aims pull against each other.

| Real-time method | Priority | Guaranteed if |
|---|---|---|
| **Rate monotonic** (static) | Shorter period = higher | Use ≤ n(2^(1/n) − 1): 83% for 2 tasks, 69% for many |
| **Earliest deadline first** (dynamic) | Nearest deadline | Use ≤ **100%** |

*Example.* Tasks (run 25, period 50) and (run 35, period 80): 0.5 + 0.4375 = 94%. Rate monotonic does not promise it; earliest deadline first meets it. The rate monotonic test is *sufficient*, not necessary.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Burst times 6, 8, 7, 3 all arrive at 0. Find the average waiting time in SJF.
2. Round robin with 10 processes, quantum 20 ms and switch 1 ms. What share of time is overhead when all are long?

<details>
<summary>Show answers</summary>

1. **7**. Order 3, 6, 7, 8: waits 0, 3, 9, 16.
2. **1/21**, about 4.8%.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *SJF.* Four processes arrive at 0 and need 7, 3, 9 and 5 ms. What is the average waiting time with shortest job first?

- (A) 6.5 ms
- (B) 8 ms
- (C) 6 ms
- (D) 12.5 ms

<details><summary>Show answer</summary>

**(A)** 6.5 ms

Order 3, 5, 7, 9. Waits 0, 3, 8, 15: 26/4 = 6.5.

</details>

**Q2.** *Methods.* Match each method with its typical problem.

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

**Q3.** *Next burst.* The last guess was 10 ms and the last burst 6 ms. With α = 0.5, what is the next guess?

- (A) 16 ms
- (B) 10 ms
- (C) 8 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 8 ms

0.5 × 6 + 0.5 × 10 = 8.

</details>

**Q4.** *Goals.* What should a scheduler make **small**?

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

**Q5.** *Real-time scheduling.* Two periodic tasks have (computation, period) = (25, 50) and (35, 80), with deadlines at the end of each period. On one preemptive processor

- (A) Rate monotonic meets all deadlines but EDF does not
- (B) EDF meets all deadlines but rate monotonic does not
- (C) Neither meets all deadlines
- (D) Both meet all deadlines

<details><summary>Show answer</summary>

**(B)** U = 0.5 + 0.4375 = 0.9375, which is at most 1, so EDF works. Under rate monotonic, task 2 gets only 25 + 5 = 30 of its 35 units before time 80.

</details>

**Q6.** *Priority inversion.* A low-priority task holds a lock needed by a high-priority task and is kept from running by medium-priority tasks. The usual remedy is

- (A) A larger time quantum
- (B) Load balancing
- (C) Aging of the medium-priority tasks
- (D) Priority inheritance

<details><summary>Show answer</summary>

**(D)** The lock holder temporarily takes the priority of the waiting task, finishes its critical section and releases the lock.

</details>

**Q7.** *Processor affinity.* A scheduler tries to keep a process on the same CPU mainly to

- (A) Prevent deadlock
- (B) Balance the load among CPUs
- (C) Reuse data already in that CPU's cache
- (D) Reduce the size of the page table

<details><summary>Show answer</summary>

**(C)** Moving a process makes its old cache contents useless. Load balancing is the opposite pressure.

</details>

## Past papers

22 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 92 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 81 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 4, 67 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 77, 96, 97, 98, 99, 100 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 55 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 42 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 20, 51, 88 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 51, 52 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 75 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 30, 74 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 45 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 73 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q39: Which scheduling can cause starvation?

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q52: What does fair-share scheduling use?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q59: Preemptive SJF for three processes.
