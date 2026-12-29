# Transactions, concurrency, recovery and security

[Back to Unit 4](../04-database-management-systems.md)

**Syllabus covered:** transaction processing; concurrency control; recovery; database security and authorisation.

## Transactions

**Start here.** Moving ₹500 from A to B has two steps. If the power fails between them, ₹500 disappears. A *transaction* makes the two steps one: all or nothing.

| Letter | Property | Kept by |
|---|---|---|
| A | Atomicity: all or nothing | Recovery (undo) |
| C | Consistency: rules stay true | Constraints and the programmer |
| I | Isolation: as if alone | Concurrency control |
| D | Durability: a commit survives a crash | Recovery (redo) |

```mermaid
stateDiagram-v2
  [*] --> Active
  Active --> PartlyCommitted: last step done
  PartlyCommitted --> Committed: log is on disk
  Active --> Failed
  PartlyCommitted --> Failed
  Failed --> Aborted: undone
```

## What goes wrong without isolation

| Problem | Story |
|---|---|
| Lost update | Both read 100. One writes 110, the other 120. The 110 is lost |
| Dirty read | T2 reads what T1 wrote; then T1 aborts |
| Unrepeatable read | T1 reads a row twice and gets two values |
| Phantom | T1 counts rows twice; a *new* row has appeared |

| SQL level | Dirty | Unrepeatable | Phantom |
|---|---|---|---|
| Read uncommitted | Possible | Possible | Possible |
| Read committed | No | Possible | Possible |
| Repeatable read | No | No | Possible |
| Serializable | No | No | No |

## Serializability

A schedule is *serializable* if its effect equals some one-after-another order.

**Conflict:** two operations of *different* transactions on the *same* item, at least one a **write**.

**Test.** Draw an arrow Ti → Tj for each conflict in which Ti comes first. **No cycle = conflict serializable.** A topological order gives the serial order.

**Worked example.** S: r1(A), w2(A), r2(B), w1(B)

- r1(A) before w2(A): T1 → T2.
- r2(B) before w1(B): T2 → T1.

```mermaid
flowchart LR
  T1((T1)) -->|A| T2((T2))
  T2 -->|B| T1
```

There is a cycle, so S is **not** conflict serializable.

**View serializable** is a wider class, but testing it is NP-complete. A schedule that is view but not conflict serializable always has a *blind write* (a write without reading).

## Recoverability

If T2 reads a value written by T1:

| Class | Rule |
|---|---|
| Recoverable | T1 commits before T2 commits |
| Cascadeless | T2 reads only after T1 has committed |
| Strict | T2 neither reads nor overwrites until T1 ends |

Strict ⊂ cascadeless ⊂ recoverable. Serializability is a *separate* question: a schedule can have one without the other.

## Locks

Shared (S) for reading, exclusive (X) for writing. Only S with S is compatible.

**Two-phase locking (2PL):** first only take locks (growing), then only release (shrinking).

| Kind | Rule | Serializable | No cascade | No deadlock |
|---|---|---|---|---|
| Basic | Two phases | Yes | No | No |
| Strict | X locks kept to the end | Yes | Yes | No |
| Rigorous | All locks kept to the end | Yes | Yes | No |
| Conservative | All locks taken at the start | Yes | No | **Yes** |

**Multiple granularity:** intention locks (IS, IX, SIX) on a table show that rows inside are locked.

## Deadlock

T1 has A and wants B. T2 has B and wants A. Detect it by a cycle in the *wait-for graph*. To prevent it, use age (timestamp):

| T asks for a lock that U holds | Wait-die | Wound-wait |
|---|---|---|
| T older | T waits | U is aborted (*wounded*) |
| T younger | T dies | T waits |

In both, the **younger** is the one aborted, and it restarts with its *old* timestamp so that it does not starve.

## Without locks

**Timestamp ordering.** Each item keeps its largest read time R and write time W.

- T reads X: refuse if TS(T) < W.
- T writes X: refuse if TS(T) < R or TS(T) < W. **Thomas write rule:** if only TS(T) < W, just skip the write.

There is no deadlock, but there may be starvation.

**Optimistic:** read, validate, write. Good when conflicts are rare. JPA's `@Version` is this idea. **MVCC:** keep old versions, so readers never block writers.

## Recovery

**Start here.** Memory is lost in a crash; the disk is not. So write what you are *going to do* in a log first: **write-ahead logging**.

**Worked example.** At the crash, the log has:

| Transaction | Log | Action |
|---|---|---|
| T1 | Committed **before** the checkpoint | Nothing |
| T2 | Active at the checkpoint, committed after | **Redo** |
| T3 | Active at the checkpoint, no commit | **Undo** |
| T4 | Started and committed after it | **Redo** |
| T5 | Started after it, no commit | **Undo** |

Undo goes *backwards*; redo goes *forwards*.

| Method | Undo | Redo |
|---|---|---|
| Deferred update | No | Yes |
| Immediate update | Yes | Yes |
| Shadow paging | No | No |

**ARIES:** analysis → redo (repeats *all* history) → undo.

**Steal** (uncommitted pages may go to disk) needs undo. **No-force** (committed pages may wait) needs redo.

## Security and authorisation

| Model | Who decides | Example |
|---|---|---|
| Discretionary (DAC) | The owner | GRANT SELECT ON emp TO ravi WITH GRANT OPTION |
| Mandatory (MAC) | Labels | Secret, confidential, public |
| Role-based (RBAC) | Job role | GRANT teller TO asha |

**Bell-LaPadula** protects *secrecy*: no read up, no write down. **Biba** protects *integrity*: no read down, no write up.

Also: views to hide columns, encryption, audit trails. **Statistical databases** must stop *inference*: an average over one person reveals that person.

**Expert note.** Snapshot isolation (used in MVCC products) stops all four problems in the first table, yet is not fully serializable: it allows *write skew*. Two doctors both check that another doctor is on call, and both go off duty.

## Check yourself

1. Is r1(X), w1(X), r2(X), w2(X), r1(Y), w1(Y), r2(Y), w2(Y) conflict serializable?
2. How many conflicting pairs are in r1(A), w2(A), w1(A)?
3. In wound-wait, an older transaction asks for a lock held by a younger one. What happens?
4. Which 2PL is free from deadlock?

<details>
<summary>Show answers</summary>

1. **Yes**, equal to T1, T2.
2. **2**: r1–w2 and w2–w1. The pair r1–w1 is one transaction.
3. The **younger is aborted**.
4. **Conservative**.

</details>
