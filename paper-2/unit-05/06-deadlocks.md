# Deadlocks

[Unit 5: System Software and Operating System](../05-system-software-operating-system.md)

*Everyone waits for everyone else: four conditions, prevention, Banker’s algorithm, detection, recovery*

**Exam weight:** 8 questions in 4 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Deadlock** is when everyone waits for someone else and nobody moves. Picture four cars at a crossing, each blocking the next.

```mermaid
flowchart LR
  R["Four conditions, all needed"] --> N0["Mutual exclusion"]
  R --> N1["Hold and wait"]
  R --> N2["No preemption"]
  R --> N3["Circular wait"]
```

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

### Resource allocation graph

```mermaid
flowchart LR
  P1((P1)) -->|wants| R1[R1]
  R1 -->|held by| P2((P2))
  P2 -->|wants| R2[R2]
  R2 -->|held by| P1
```

P1 waits for R1, held by P2. P2 waits for R2, held by P1. A loop with single copies: deadlock.

### Breaking each condition

| Condition | How to break it | Problem |
|---|---|---|
| Mutual exclusion | Share it (read-only files) | Not possible for a printer |
| Hold and wait | Ask for all at once | Wasteful; starvation |
| No preemption | Take resources away | Only if the state can be saved |
| Circular wait | Number the resources; ask in order | The most practical |

### Banker's algorithm, worked in full

One resource type is easy; here are three: A, B, C. Free: (3, 3, 2).

```mermaid
flowchart TD
  N0["Need = Max − Allocation"] --> N1
  N1["Find a process with Need ≤ Available"] --> N2
  N2["Let it finish, take back its resources"] --> N3
  N3["Repeat"] --> N4
  N4["All finish? Safe"]
```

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

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q28.

### Detection

With one copy of each resource, draw a **wait-for graph** (only processes) and look for a loop. With many copies, run a check like the Banker's, using the actual requests instead of the maximum needs. Run it often to find deadlock early, or seldom to save time.

### Recovery

- **Stop processes:** all of them, or one at a time until the loop breaks. Choose by priority, time already spent and resources held.
- **Take resources:** choose a victim, return it to a safe earlier point (**rollback**), and do not choose the same victim for ever (**starvation**).

### Questions about the Banker's algorithm

- **It needs to know:** what is free, what each has, and the **maximum** each may want.
- **Data structures:** vectors and matrices: Available, Max, Allocation, Need.
- **A request is granted if:** it is within the declared maximum, it is available, **and** the state stays safe.
- **Its aim:** to avoid deadlock, not to find it afterwards.

**How many processes are safe?** With R copies and each needing m: n(m − 1) + 1 ≤ R. Example: 9 drives, each process needs 3: 2n + 1 ≤ 9, so n ≤ 4.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q70; [June 2019](../../previous-papers/2019.md?id=june-2019) Q48; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q96, Q97, Q98, Q99, Q100.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Deadlock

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

#### Banker's algorithm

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

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. 5 processes each need 2 tape drives. What is the least number that rules out deadlock?
2. Which condition is broken by asking for all resources at the start?

<details>
<summary>Show answers</summary>

1. **6**.
2. **Hold and wait**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Four conditions.* Match each condition of deadlock with a way to break it.

| | List I | | List II |
|---|---|---|---|
| **A** | Mutual exclusion | **I** | Ask for everything at the start |
| **B** | Hold and wait | **II** | Take resources away |
| **C** | No preemption | **III** | Make the resource shareable |
| **D** | Circular wait | **IV** | Number the resources and ask in that order |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-III, C-II, D-I
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

If one condition is missing, a deadlock is impossible.

</details>

**Q2.** *Enough resources.* 6 processes need at most 4 units each of the same resource. How many units make a deadlock impossible?

- (A) 18
- (B) 24
- (C) 23
- (D) 19

<details><summary>Show answer</summary>

**(D)** 19

6 × (4 − 1) + 1 = 19.

</details>

**Q3.** *Resource graph.* Which are true?

- **A.** Without a cycle there is no deadlock
- **B.** With one unit of each resource, a cycle means deadlock
- **C.** With several units, a cycle always means deadlock
- **D.** An arrow from a process to a resource means a request

Options:

- (A) B only
- (B) A, C and D only
- (C) A, B and D only
- (D) A and B only

<details><summary>Show answer</summary>

**(C)** A, B and D only

With several units, another process may still give one back.

</details>

**Q4.** *Recovery.* Which is a way to **recover** from a deadlock?

- (A) End one of the processes
- (B) Number the resources
- (C) Use the Banker's algorithm
- (D) Ask for all resources at the start

<details><summary>Show answer</summary>

**(A)** End one of the processes

The Banker's algorithm avoids and the other two prevent a deadlock.

</details>

## Past papers

8 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 96, 97, 98, 99, 100 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 28 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 48 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 70 |
