# CPU scheduling and deadlocks

[Back to Unit 5](../05-system-software-operating-system.md)

**Syllabus covered:** scheduling criteria and algorithms; thread, multiprocessor and real-time scheduling; deadlock characterisation, prevention, avoidance, detection and recovery.

## Measures

**Start here.** Think of a bank with one counter.

| Measure | Meaning | Want |
|---|---|---|
| Turnaround | Finish − arrival | Small |
| Waiting | Turnaround − burst | Small |
| Response | First service − arrival | Small |
| Throughput | Jobs finished per second | Large |
| CPU use | Busy ÷ total | Large |

## Algorithms on one example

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

## Threads, multiprocessors, real time

- **Contention scope:** *process scope* (threads of one process compete, chosen by the library) or *system scope* (all threads, chosen by the kernel).
- **Multiprocessor:** one queue for all, or one for each CPU. **Processor affinity** keeps a thread near its warm cache. **Load balancing** moves threads by *push* or *pull*. The two aims pull against each other.

| Real-time method | Priority | Guaranteed if |
|---|---|---|
| **Rate monotonic** (static) | Shorter period = higher | Use ≤ n(2^(1/n) − 1): 83% for 2 tasks, 69% for many |
| **Earliest deadline first** (dynamic) | Nearest deadline | Use ≤ **100%** |

*Example.* Tasks (run 25, period 50) and (run 35, period 80): 0.5 + 0.4375 = 94%. Rate monotonic does not promise it; earliest deadline first meets it. The rate monotonic test is *sufficient*, not necessary.

## Deadlock

**Start here.** Four cars at a crossing, each waits for the next. Nobody can move.

**All four conditions are needed at the same time (Coffman):** mutual exclusion, hold and wait, no preemption, circular wait.

```mermaid
flowchart LR
  R1[R1] -->|held by| P1((P1))
  P1 -->|wants| R2[R2]
  R2 -->|held by| P2((P2))
  P2 -->|wants| R1
```

In a resource graph: no cycle = no deadlock. A cycle = deadlock **if each resource has one copy**; with several copies it is only *possible*.

| Strategy | How |
|---|---|
| Prevention | Break one condition, such as numbering resources and asking in rising order |
| Avoidance | Grant only if the state stays *safe* (banker) |
| Detection and recovery | Let it happen, find it, end or roll back a process |
| Ignore (ostrich) | Restart if needed; most general systems do this |

**Least resources that rule out deadlock.** n processes, each needs up to k of the same resource: **n(k − 1) + 1**. For 3 processes that need 4 each: **10**.

### Banker's algorithm

**Start here.** A banker lends only if there is some order in which every customer can still finish and pay back.

> Need = Max − Allocation

Available = (3, 3, 2):

| | Allocation | Max | Need |
|---|---|---|---|
| P0 | 0 1 0 | 7 5 3 | 7 4 3 |
| P1 | 2 0 0 | 3 2 2 | 1 2 2 |
| P2 | 3 0 2 | 9 0 2 | 6 0 0 |
| P3 | 2 1 1 | 2 2 2 | 0 1 1 |
| P4 | 0 0 2 | 4 3 3 | 4 3 1 |

(This is the standard textbook data set.) Find a process whose need ≤ available, let it finish, and add its allocation.

| Runs | Available after |
|---|---|
| P1 | 5 3 2 |
| P3 | 7 4 3 |
| P4 | 7 4 5 |
| P0 | 7 5 5 |
| P2 | 10 5 7 |

All finish, so the state is **safe**. There can be several safe orders.

**Trap.** *Unsafe* does not mean deadlocked. It means that deadlock cannot be ruled out.

**Recovery:** end processes one by one, or take resources away. Choose the cheapest victim, roll it back, and count the times it was chosen so that it does not starve.

**Livelock:** processes keep changing state but make no progress, like two people who step aside to the same side in a corridor.

## Check yourself

1. Burst times 6, 8, 7, 3 all arrive at 0. Find the average waiting time in SJF.
2. 5 processes each need 2 tape drives. What is the least number that rules out deadlock?
3. Round robin with 10 processes, quantum 20 ms and switch 1 ms. What share of time is overhead when all are long?
4. Which condition is broken by asking for all resources at the start?

<details>
<summary>Show answers</summary>

1. **7**. Order 3, 6, 7, 8: waits 0, 3, 9, 16.
2. **6**.
3. **1/21**, about 4.8%.
4. **Hold and wait**.

</details>
