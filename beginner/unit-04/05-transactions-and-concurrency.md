# Transactions and concurrency

[Back to Unit 4 lessons](../unit-04.md) · [Detailed notes for this unit](../../paper-2/04-database-management-systems.md)

*Many users at once without mistakes: ACID, serializability, locks, recovery*

**In this lesson:** the basics; Transaction states; Schedules: view and conflict serialisable; Recoverable, cascadeless and strict; Locking in detail; Timestamp, optimistic and multiversion methods; Recovery with logs, worked; Isolation levels and security; The phantom problem and predicate locks; Drawing the precedence graph, worked; Intention locks; The phantom, and Thomas's write rule.

**Exam weight:** 21 questions in 15 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **transaction** is a group of steps that must all happen or none. Sending ₹500: take from A, add to B. If the power fails in between, both must be undone.

**ACID:**

- **Atomicity:** all or nothing.
- **Consistency:** the rules stay true.
- **Isolation:** transactions do not disturb each other.
- **Durability:** once saved, it stays saved.

**Problems when many run together:** **lost update** (one overwrites the other), **dirty read** (reading unsaved data), **unrepeatable read** (the value changes between two reads), **phantom** (new rows appear).

A **schedule** is the order of steps. It is **serializable** if the result equals running them one by one. **Test:** draw an arrow from Ti to Tj when an earlier step of Ti conflicts with a later step of Tj. Steps conflict if they are in different transactions, use the same item, and at least one writes. **No loop means conflict-serializable.**

**Worked example.** Schedule: R1(A), W2(A), W1(A). R1 before W2 gives T1→T2. W2 before W1 gives T2→T1. There is a loop, so it is not conflict-serializable.

**Locks:** **shared** for reading, **exclusive** for writing. **Two-phase locking (2PL):** first only take locks, then only release them. It ensures serializability, but deadlock can still happen. **Timestamp ordering** uses arrival time and has no deadlock.

**Recovery:** a **log** is written before the data. After a crash, **redo** finished work and **undo** unfinished work. A **checkpoint** shortens this.

**Exam tip.** Strict 2PL holds write locks until the end, which prevents cascading rollbacks.

**Quick check.** Which ACID property covers a crash after "payment successful"?

<details>
<summary>Show the answer</summary>

Durability.

</details>

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q73; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q49; [June 2023](../../previous-papers/sessions/june-2023.md) Q53.

## Transaction states

```mermaid
stateDiagram-v2
  [*] --> Active
  Active --> PartiallyCommitted: last step done
  PartiallyCommitted --> Committed: saved
  Active --> Failed
  PartiallyCommitted --> Failed
  Failed --> Aborted: undone
```

**Commit** makes the changes permanent. **Rollback** undoes them.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q69.

## Schedules: view and conflict serialisable

A **serial** schedule runs one transaction fully, then the next. A **conflict-serialisable** schedule can be turned into a serial one by swapping steps that do not conflict. **View-serialisable** is wider: each read sees the same value and the last writes match.

**Worked example.** The number of serial schedules of n transactions is n!. For 3 it is 6.

**Worked example.** The number of ways to mix T1 with 2 steps and T2 with 3 steps is 5!/(2! 3!) = 10.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q48; [December 2023](../../previous-papers/sessions/december-2023.md) Q49; [June 2025](../../previous-papers/sessions/june-2025.md) Q77.

## Recoverable, cascadeless and strict

If T2 reads what T1 wrote and T1 then fails, T2 used a wrong value.

- **Recoverable:** T2 commits only after T1 commits.
- **Cascadeless:** T2 reads only committed data.
- **Strict:** T2 neither reads nor overwrites uncommitted data.

Strict is inside cascadeless, which is inside recoverable.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q36.

## Locking in detail

| Held → wanted | Shared | Exclusive |
|---|---|---|
| **Shared** | Yes | No |
| **Exclusive** | No | No |

- **Basic 2PL:** take all locks before releasing any.
- **Strict 2PL:** hold exclusive locks until commit. **Rigorous 2PL:** hold all locks until commit.
- **Conservative 2PL:** take all locks before starting, so there is no deadlock.

**Deadlock rules by age:** **wait-die:** an older one waits, a younger one is restarted. **Wound-wait:** an older one forces the younger to restart, and a younger one waits.

**Granularity:** you may lock a row, page, table or whole database. Small locks allow more users but need more bookkeeping.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q69; [June 2026](../../previous-papers/sessions/june-2026.md) Q91.

## Timestamp, optimistic and multiversion methods

**Timestamp ordering:** each transaction gets a number at the start. A read is refused if a younger one has already written the item. A write is refused if a younger one has already read or written it. **Thomas's write rule** simply ignores an outdated write.

**Optimistic (validation):** work freely on private copies, check for clashes at the end. Good when clashes are rare.

**Multiversion (MVCC):** keep old versions, so readers never wait for writers.

## Recovery with logs, worked

The log holds: T1 start; T1 A: 100 → 50; T1 commit; T2 start; T2 B: 20 → 70; **crash**.

- T1 committed, so **redo** it: A = 50.
- T2 did not, so **undo** it: B = 20.

**Deferred update** writes data only after commit: only redo is needed. **Immediate update** may write earlier: both undo and redo are needed. **Shadow paging** keeps an old page table to return to. **ARIES** works in three phases: analysis, redo, undo.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q83.

## Isolation levels and security

| SQL level | Dirty read | Unrepeatable read | Phantom |
|---|---|---|---|
| Read uncommitted | Possible | Possible | Possible |
| Read committed | No | Possible | Possible |
| Repeatable read | No | No | Possible |
| Serializable | No | No | No |

**Security:** **discretionary** control uses GRANT and REVOKE. **Mandatory** control gives labels such as secret and top secret: no read up, no write down (**Bell-LaPadula**). **Role-based** control gives rights to jobs, not people. **Statistical database security** stops people from working out one person's data from totals.

## The phantom problem and predicate locks

T1 counts all employees with salary above 50,000. T2 adds a new one. T1 counts again and finds one more: a **phantom**. Locking the rows that exist does not help, because the new row was not there to lock.

**Cures:** **predicate lock** (lock the condition "salary > 50,000"), **index locking** (lock that part of the index), or lock the whole table.

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q25.

## Drawing the precedence graph, worked

S: R1(X), R2(Y), W1(Y), W2(X).

- R2(Y) before W1(Y): T2 → T1.
- R1(X) before W2(X): T1 → T2.

A loop: **not** conflict-serialisable.

S′: R1(X), W1(X), R2(X), W2(X), R1(Y), W1(Y). The only conflicts are on X: T1 → T2. No loop: it equals T1, T2.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q7; [July 2018](../../previous-papers/july-2018-paper-2.md) Q65; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q79; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q36.

## Intention locks

Locking one row should warn those who want the whole table. **Intention locks** are put on the bigger item first.

- **IS:** I will read some rows. **IX:** I will write some rows. **SIX:** I read all and write some.

| Held → wanted | IS | IX | S | SIX | X |
|---|---|---|---|---|---|
| **IS** | Yes | Yes | Yes | Yes | No |
| **IX** | Yes | Yes | No | No | No |
| **S** | Yes | No | Yes | No | No |
| **SIX** | Yes | No | No | No | No |
| **X** | No | No | No | No | No |

Lock from the top down (table, page, row) and release from the bottom up.

**Steps of write_item(X):** find the disk block → copy it to a buffer if it is not there → change X in the buffer → write the buffer to disk, now or later.

**Wait-for graph** finds deadlocks; **precedence graph** tests serialisability.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q72, Q75; [June 2026](../../previous-papers/sessions/june-2026.md) Q91.

## The phantom, and Thomas's write rule

**Phantom:** you count the rows with "city = Pune", another transaction **inserts** one, and your second count is different. Locking the rows you saw does not help, because the new row was not there. Lock the index range.

**Timestamp ordering:** never a deadlock, because nobody waits. **Thomas's rule:** an old write that a newer write has already replaced is skipped. This allows some schedules that are not conflict serialisable.

**Conservative 2PL** takes all locks at the start: no deadlock. **Strict 2PL** keeps write locks to the end.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q88; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q69; [June 2023](../../previous-papers/sessions/june-2023.md) Q63; [December 2024](../../previous-papers/sessions/december-2024.md) Q25; [June 2026](../../previous-papers/sessions/june-2026.md) Q91.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q7: Conflict serializability of two schedules.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q65: Are two schedules conflict serializable?
- Q68: Which is *false* when a DBMS uses the operating system's authorisation?

---

[Previous: Normalisation](../unit-04/04-normalisation.md) · [Next: Query processing and optimization](../unit-04/06-query-processing-and-optimization.md)
