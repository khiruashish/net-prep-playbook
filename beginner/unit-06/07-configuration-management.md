# Configuration management

[Back to Unit 6 lessons](../unit-06.md) · [Detailed notes for this unit](../../paper-2/06-software-engineering.md)

*Tracking every change: versions, change control, audits, maintenance*

**In this lesson:** the basics; Change control, step by step; Version control in practice; Software reuse; Maintenance and Lehman's laws; Re-engineering and reverse engineering; Version, release and variant; Software maturity index; What "open source" means.

**Exam weight:** 18 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

Software changes all the time. **Software configuration management (SCM)** keeps the changes under control, so that nobody loses work and any old version can be brought back.

- **Configuration item:** anything we track: code, documents, tests.
- **Baseline:** an approved version. After that, changes need permission.
- **Version control:** stores every version. **Git** is the common tool. A **branch** is a separate line of work, and **merge** joins it back.
- **Change control:** request → study the effect → a **change control board (CCB)** decides → make the change → check → release.
- **Audit:** checks that the approved change was really made. **Status report:** what happened, who did it, when.

**Check-out** takes a copy to work on. **Check-in** puts it back. Locking or merging stops two people overwriting each other.

**Maintenance** is work after delivery, and often costs more than building:

- **Corrective:** fix bugs.
- **Adaptive:** fit a new system or law.
- **Perfective:** add or improve features. Usually the largest share.
- **Preventive:** tidy up to avoid future trouble.

**Re-engineering** rebuilds old software. **Reverse engineering** recovers the design from the code. **Refactoring** improves the inside without changing what it does.

**Worked example.** Tax rules change, so the billing program is updated. That is adaptive maintenance. Fixing a wrong total is corrective.

**Exam tip.** A **version** differs in function; a **release** is a version given to customers.

**Quick check.** Moving an app from Windows 10 to Windows 11 is which maintenance?

<details>
<summary>Show the answer</summary>

Adaptive.

</details>

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q70.

## Change control, step by step

```mermaid
flowchart LR
  A[Change request] --> B[Study: cost, risk, effect] --> C{CCB decides}
  C -->|No| D[Tell the person]
  C -->|Yes| E[Check out] --> F[Change and test] --> G[Check in] --> H[Audit and release]
```

Before a baseline, changes are informal. After it, they follow this path.

## Version control in practice

```text
git clone <url>          copy the project
git checkout -b login    make a branch
git commit -m "..."      save a version
git push                 send it
git merge login          join it to the main line
```

A **conflict** appears when two people change the same line; a person must choose. **Centralised** systems (SVN) keep one main copy. **Distributed** ones (Git) give everyone the full history.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q55.

## Software reuse

Reuse code, designs, tests and even documents. **Benefits:** quicker, cheaper, already tested. **Difficulties:** finding the right part, understanding it, trusting it, and small mismatches. **Levels:** functions, classes, components, frameworks, whole products (**COTS**, commercial off-the-shelf).

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q54; [June 2023](../../previous-papers/sessions/june-2023.md) Q19.

## Maintenance and Lehman's laws

Of all maintenance work, perfective is usually said to be about half, and corrective only about a fifth.

**Lehman's laws:** a program in use must keep changing or it becomes less useful. As it changes, it becomes more complex, unless someone works to tidy it.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q53; [June 2019](../../previous-papers/sessions/june-2019.md) Q58; [November 2020](../../previous-papers/sessions/november-2020.md) Q20; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q23.

## Re-engineering and reverse engineering

| Term | From → to |
|---|---|
| Forward engineering | Needs → design → code |
| Reverse engineering | Code → design → needs |
| Restructuring | Better code, same level |
| Re-engineering | Old system → understood → rebuilt |

**Steps:** list the systems, rebuild the documents, reverse engineer, restructure the code, restructure the data, forward engineer.

Choose it when the software still matters to the business but is hard to change.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q58; [June 2025](../../previous-papers/sessions/june-2025.md) Q18.

## Version, release and variant

| Word | Meaning |
|---|---|
| Version | Differs from others in some way |
| Release | A version given to customers |
| Variant | Same work on another platform or setting |

**Source code management** gives history, branches, merging and copies (forks). It does not give syntax highlighting; the editor does that.

**Refactoring** changes the structure, not the behaviour. It improves design and helps to find bugs. **Re-engineering** makes an old system easier to maintain.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q45; [November 2017](../../previous-papers/november-2017-paper-2.md) Q42; [July 2018](../../previous-papers/july-2018-paper-2.md) Q13, Q18, Q20.

## Software maturity index

SMI = (M − (added + changed + deleted))/M, where M is the number of modules in the **present** release.

**Worked example.** Present release 500 modules: 20 added, 40 changed, 10 deleted: (500 − 70)/500 = **0.86**. When it comes near 1, the product is becoming stable.

**What belongs in version control?** Source, documents, build files, tests. **Not** output files that can be made again.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q57; [November 2021](../../previous-papers/sessions/november-2021.md) Q16.

## What "open source" means

The Open Source Definition lists conditions for a licence. The main ones:

- Anyone may pass the software on, free or **for money**.
- The source code must be available.
- Changed versions are allowed.
- The licence may protect the author's own source, for example by asking that changes are given as patches or under another name.
- No person, group or field of work may be shut out.

So **open source does not mean that selling is forbidden.** **Freeware** costs nothing, but often gives no source code.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q55.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q45: Version, release, variant.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q42: What is software re-engineering?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q13: What does source code management *not* usually provide?
- Q18: Why re-engineer software?
- Q20: Two statements on refactoring.

---

[Previous: Testing](../unit-06/06-testing.md) · [Next: Arrays, stacks, queues, linked lists](../unit-07/01-arrays-stacks-queues-linked-lists.md)
