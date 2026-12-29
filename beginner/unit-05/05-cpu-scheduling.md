# CPU scheduling

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Who uses the processor next: FCFS, SJF, priority, round robin, multilevel queues*

**In this lesson:** the basics; Scheduling criteria; Jobs with different arrival times, worked; Guessing the next burst; Priority scheduling, worked; Thread and multiprocessor scheduling; Real-time scheduling; Fair-share scheduling and starvation; HRRN, weighted turnaround and Little's rule.

**Exam weight:** 25 questions in 15 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q73; [November 2021](../../previous-papers/sessions/november-2021.md) Q75; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q51; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q51, Q88; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q55; [December 2024](../../previous-papers/sessions/december-2024.md) Q98.

## Scheduling criteria

Good scheduling means **high** CPU use and throughput, and **low** turnaround, waiting and response times. Batch systems care about turnaround. Interactive systems care about response.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q74.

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

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q45; [December 2019](../../previous-papers/sessions/december-2019.md) Q30; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q52; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q20; [June 2023](../../previous-papers/sessions/june-2023.md) Q42; [December 2024](../../previous-papers/sessions/december-2024.md) Q99; [June 2025](../../previous-papers/sessions/june-2025.md) Q67.

## Guessing the next burst

SJF needs the length of the next burst, so we estimate it: next = α × last real + (1 − α) × last guess.

**Worked example.** α = 0.5, last guess 10, real 6: next guess = 3 + 5 = 8.

## Priority scheduling, worked

Smaller number = more important. P1 (burst 10, priority 3), P2 (1, 1), P3 (2, 4), P4 (1, 5), P5 (5, 2), all at time 0.

Order: P2, P5, P1, P3, P4. Waits: P2 0, P5 1, P1 6, P3 16, P4 18. Average = 41/5 = **8.2**.

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q77, Q96; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q81.

## Thread and multiprocessor scheduling

**Process contention scope:** threads of one process compete, managed by the library. **System contention scope:** all threads compete, managed by the OS.

With several processors: **asymmetric** (one master decides) or **symmetric** (each decides for itself). **Processor affinity** keeps a process on the same CPU, because its cache is warm. **Load balancing** moves work from busy to idle ones: **push** or **pull** migration.

## Real-time scheduling

Jobs repeat with a period and must finish in time.

- **Rate monotonic:** a shorter period gets a higher fixed priority. Surely safe if use ≤ n(2^(1/n) − 1): 0.83 for two jobs, about 0.69 for many.
- **Earliest deadline first (EDF):** the nearest deadline runs first. Works up to 100% use.

**Worked example.** Jobs (time 20, period 50) and (35, 100): use = 0.4 + 0.35 = 0.75, which is below 0.83. Rate monotonic works.

**Worked example.** Jobs (25, 50) and (35, 80): use = 0.5 + 0.4375 = 0.94. Above 0.83, so rate monotonic is not guaranteed (here it fails), but EDF works.

**Asked in:** [June 2026](../../previous-papers/sessions/june-2026.md) Q92.

## Fair-share scheduling and starvation

**Fair share:** the CPU is divided among **groups** first, then among the group's processes. If user A runs 9 programs and user B runs 1, plain round robin gives A 90%. Fair share gives each 50%.

**Can starve:** SJF, SRTF, priority without ageing, multilevel queues. **Cannot starve:** FCFS, round robin.

**Lottery scheduling:** give tickets and draw one; more tickets, more CPU.

**Worked example.** SRTF: A (arrives 0, burst 5), B (1, 2), C (3, 1). A 0–1, B 1–3, C 3–4, A 4–8. Waits: A 3, B 0, C 0. Average 1.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q52; [December 2016](../../previous-papers/december-2016-paper-2.md) Q39; [July 2018](../../previous-papers/july-2018-paper-2.md) Q59.

## HRRN, weighted turnaround and Little's rule

**Highest response ratio next:** choose the largest (waiting + burst)/burst. Long waiting raises the ratio, so nobody starves.

**Worked example.** A waited 9 ms, burst 3: 12/3 = 4. B waited 4 ms, burst 1: 5/1 = 5. **B** runs first.

**Weighted turnaround** = turnaround ÷ burst. Example: Turnaround 12, burst 4: 3.

**Little's rule:** jobs in the queue = arrivals per second × waiting time. Example: 12 waiting, 4 arrive each second: 3 seconds.

**Aging** also cures starvation: the priority of a waiting process slowly rises.

**Rate monotonic, worked:** period 50 ms, work 20 ms: use 20/50 = 0.4, rate 1/0.05 = 20 Hz.

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q97, Q100; [June 2025](../../previous-papers/sessions/june-2025.md) Q4; [June 2026](../../previous-papers/sessions/june-2026.md) Q92.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q39: Which scheduling can cause starvation?

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q52: What does fair-share scheduling use?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q59: Preemptive SJF for three processes.

---

[Previous: Threads](../unit-05/04-threads.md) · [Next: Deadlocks](../unit-05/06-deadlocks.md)
