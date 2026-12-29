# Deadlocks

[Back to Unit 5 lessons](../unit-05.md) · [Detailed notes for this unit](../../paper-2/05-system-software-operating-system.md)

*Everyone waits for everyone else: four conditions, prevention, Banker’s algorithm, detection, recovery*

**In this lesson:** the basics; Resource allocation graph; Breaking each condition; Banker's algorithm, worked in full; Detection; Recovery; Questions about the Banker's algorithm.

**Exam weight:** 8 questions in 4 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Deadlock** is when everyone waits for someone else and nobody moves. Picture four cars at a crossing, each blocking the next.

**All four conditions must hold:**

- **Mutual exclusion:** a resource is used by one at a time.
- **Hold and wait:** holding one while asking for another.
- **No preemption:** it cannot be taken away.
- **Circular wait:** P1 waits for P2, P2 for P3, P3 for P1.

**Ways to handle it:**

- **Prevention:** break one condition. For example, number the resources and always ask in increasing order.
- **Avoidance:** check before giving. The **Banker's algorithm** gives only if the system stays **safe**, meaning some order lets everyone finish.
- **Detection and recovery:** let it happen, find it, then stop a process or take a resource back.
- **Ignore it:** common in ordinary computers, because it is rare.

**Worked example.** Banker's: free = 3. P1 needs 2 more and holds 1. P2 needs 4 more and holds 2. P3 needs 6 more and holds 3. P1 can finish: free = 4. P2 can finish: free = 6. P3 can finish. Safe order: P1, P2, P3.

**Resource allocation graph:** no loop means no deadlock. A loop means deadlock for sure only when each resource has one copy.

**Worked example.** 3 processes each need 2 tapes. Fewest tapes to be sure of no deadlock: each may hold 1, plus one extra: 3 × (2 − 1) + 1 = 4.

**Exam tip.** Formula: resources ≥ n(m − 1) + 1, for n processes each needing m.

**Quick check.** Is an unsafe state always a deadlock?

<details>
<summary>Show the answer</summary>

No. It means a deadlock is possible.

</details>

## Resource allocation graph

```mermaid
flowchart LR
  P1((P1)) -->|wants| R1[R1]
  R1 -->|held by| P2((P2))
  P2 -->|wants| R2[R2]
  R2 -->|held by| P1
```

P1 waits for R1, held by P2. P2 waits for R2, held by P1. A loop with single copies: deadlock.

## Breaking each condition

| Condition | How to break it | Problem |
|---|---|---|
| Mutual exclusion | Share it (read-only files) | Not possible for a printer |
| Hold and wait | Ask for all at once | Wasteful; starvation |
| No preemption | Take resources away | Only if the state can be saved |
| Circular wait | Number the resources; ask in order | The most practical |

## Banker's algorithm, worked in full

One resource type is easy; here are three: A, B, C. Free: (3, 3, 2).

| | Has | Maximum | Still needs |
|---|---|---|---|
| P0 | 0 1 0 | 7 5 3 | 7 4 3 |
| P1 | 2 0 0 | 3 2 2 | 1 2 2 |
| P2 | 3 0 2 | 9 0 2 | 6 0 0 |
| P3 | 2 1 1 | 2 2 2 | 0 1 1 |
| P4 | 0 0 2 | 4 3 3 | 4 3 1 |

1. P1 needs (1,2,2) ≤ (3,3,2). It finishes and returns (2,0,0): free (5,3,2).
2. P3: free (7,4,3).
3. P4: free (7,4,5).
4. P0: free (7,5,5).
5. P2: free (10,5,7).

Safe order: **P1, P3, P4, P0, P2**. There may be others. Needs = maximum − has.

**When a request comes:** pretend to give it, run this check, and really give it only if the state stays safe.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q28.

## Detection

With one copy of each resource, draw a **wait-for graph** (only processes) and look for a loop. With many copies, run a check like the Banker's, using the actual requests instead of the maximum needs. Run it often to find deadlock early, or seldom to save time.

## Recovery

- **Stop processes:** all of them, or one at a time until the loop breaks. Choose by priority, time already spent and resources held.
- **Take resources:** choose a victim, return it to a safe earlier point (**rollback**), and do not choose the same victim for ever (**starvation**).

## Questions about the Banker's algorithm

- **It needs to know:** what is free, what each has, and the **maximum** each may want.
- **Data structures:** vectors and matrices: Available, Max, Allocation, Need.
- **A request is granted if:** it is within the declared maximum, it is available, **and** the state stays safe.
- **Its aim:** to avoid deadlock, not to find it afterwards.

**How many processes are safe?** With R copies and each needing m: n(m − 1) + 1 ≤ R. Example: 9 drives, each process needs 3: 2n + 1 ≤ 9, so n ≤ 4.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q70; [June 2019](../../previous-papers/sessions/june-2019.md) Q48; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q96, Q97, Q98, Q99, Q100.

---

[Previous: CPU scheduling](../unit-05/05-cpu-scheduling.md) · [Next: Memory management](../unit-05/07-memory-management.md)
