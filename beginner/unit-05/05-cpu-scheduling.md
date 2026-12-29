# CPU scheduling

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Who uses the processor next: FCFS, SJF, priority, round robin, multilevel queues*

**In this lesson:** the basics; Scheduling criteria; Jobs with different arrival times, worked; Guessing the next burst; Priority scheduling, worked; Thread and multiprocessor scheduling; Real-time scheduling.

## The basics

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

## Scheduling criteria

Good scheduling means **high** CPU use and throughput, and **low** turnaround, waiting and response times. Batch systems care about turnaround. Interactive systems care about response.

## Jobs with different arrival times, worked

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

## Guessing the next burst

SJF needs the length of the next burst, so we estimate it: next = α × last real + (1 − α) × last guess.

**Worked example.** α = 0.5, last guess 10, real 6: next guess = 3 + 5 = 8.

## Priority scheduling, worked

Smaller number = more important. P1 (burst 10, priority 3), P2 (1, 1), P3 (2, 4), P4 (1, 5), P5 (5, 2), all at time 0.

Order: P2, P5, P1, P3, P4. Waits: P2 0, P5 1, P1 6, P3 16, P4 18. Average = 41/5 = **8.2**.

## Thread and multiprocessor scheduling

**Process contention scope:** threads of one process compete, managed by the library. **System contention scope:** all threads compete, managed by the OS.

With several processors: **asymmetric** (one master decides) or **symmetric** (each decides for itself). **Processor affinity** keeps a process on the same CPU, because its cache is warm. **Load balancing** moves work from busy to idle ones: **push** or **pull** migration.

## Real-time scheduling

Jobs repeat with a period and must finish in time.

- **Rate monotonic:** a shorter period gets a higher fixed priority. Surely safe if use ≤ n(2^(1/n) − 1): 0.83 for two jobs, about 0.69 for many.
- **Earliest deadline first (EDF):** the nearest deadline runs first. Works up to 100% use.

**Worked example.** Jobs (time 20, period 50) and (35, 100): use = 0.4 + 0.35 = 0.75, which is below 0.83. Rate monotonic works.

**Worked example.** Jobs (25, 50) and (35, 80): use = 0.5 + 0.4375 = 0.94. Above 0.83, so rate monotonic is not guaranteed (here it fails), but EDF works.

---

[Previous: Threads](../unit-05/04-threads.md) · [Next: Deadlocks](../unit-05/06-deadlocks.md)
