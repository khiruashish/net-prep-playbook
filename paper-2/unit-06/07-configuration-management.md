# Configuration management

[Unit 6: Software Engineering](../06-software-engineering.md)

*Tracking every change: versions, change control, audits, maintenance*

**Exam weight:** 18 questions in 11 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

Three people edit one report by e-mail: report_final, report_final2, really_final. Nobody knows which is right. Configuration management ends this chaos.

### Words you need first

| Word | Meaning |
|---|---|
| **Configuration item** | anything kept under control |
| **Baseline** | an agreed version |
| **Version** | one state in time |
| **Repository** | the store of versions |
| **Legacy** | old but still in use |

### The whole picture

```mermaid
flowchart LR
N0["Request"]
N1["Examine"]
N2["Decide"]
N3["Change"]
N4["Test"]
N5["New version"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
N4 --> N5
```

### Software configuration management

Know which parts belong to which version, control changes and report them.

**Advantages**

- You can always go back
- Teamwork without loss

**Disadvantages and limits**

- Discipline and tools are needed

### Change control

A change is requested, judged for cost and effect, allowed or refused, done, checked.

**Picture it:** Changing the plan of a house while building it.

**Advantages**

- No surprise changes

**Disadvantages and limits**

- Too strict a procedure slows work

### Version control

Tools keep every version. Centralised: one store (Subversion). Distributed: everyone has a full copy (Git).

```mermaid
flowchart LR
V1[Version 1] --> V2[Version 2] --> V4[Version 4: merged]
V1 --> T[Trial branch] --> V4
```

**Advantages**

- Branches for safe trials

**Disadvantages and limits**

- Two people changing one line cause a conflict

### Software reuse: the basics

Use code, designs or tests again.

**Advantages**

- Quicker, already tested

**Disadvantages and limits**

- Searching and adapting takes time
- Hidden faults come along

### Software re-engineering

Study an old system and rebuild it in a better form with the same function.

**Advantages**

- Cheaper and less risky than starting again

**Disadvantages and limits**

- There is a limit to improvement

### Reverse engineering

Go from code back to design.

```mermaid
flowchart LR
D[Design] -->|forward| C[Code]
C -->|reverse| D
```

**Where it is used**

- Lost documents, old systems, study of malware

> **Common mistake:** Forward: design → code. Reverse: code → design. Re-engineering: reverse, improve, forward.

## Learn

### The basics

Software changes all the time. **Software configuration management (SCM)** keeps the changes under control, so that nobody loses work and any old version can be brought back.

```mermaid
flowchart LR
  R["Maintenance"] --> N0["Corrective: fix bugs"]
  R --> N1["Adaptive: new platform"]
  R --> N2["Perfective: new features"]
  R --> N3["Preventive: avoid future trouble"]
```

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

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q70.

### Change control, step by step

```mermaid
flowchart LR
  A[Change request] --> B[Study: cost, risk, effect] --> C{CCB decides}
  C -->|No| D[Tell the person]
  C -->|Yes| E[Check out] --> F[Change and test] --> G[Check in] --> H[Audit and release]
```

Before a baseline, changes are informal. After it, they follow this path.

### Version control in practice

```text
git clone <url>          copy the project
git checkout -b login    make a branch
git commit -m "..."      save a version
git push                 send it
git merge login          join it to the main line
```

A **conflict** appears when two people change the same line; a person must choose. **Centralised** systems (SVN) keep one main copy. **Distributed** ones (Git) give everyone the full history.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q55.

### Version, release and variant

| Word | Meaning |
|---|---|
| Version | Differs from others in some way |
| Release | A version given to customers |
| Variant | Same work on another platform or setting |

**Source code management** gives history, branches, merging and copies (forks). It does not give syntax highlighting; the editor does that.

**Refactoring** changes the structure, not the behaviour. It improves design and helps to find bugs. **Re-engineering** makes an old system easier to maintain.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q45; [November 2017](../../previous-papers/november-2017-paper-2.md) Q42; [July 2018](../../previous-papers/july-2018-paper-2.md) Q13, Q18, Q20.

### Maintenance and Lehman's laws

Of all maintenance work, perfective is usually said to be about half, and corrective only about a fifth.

**Lehman's laws:** a program in use must keep changing or it becomes less useful. As it changes, it becomes more complex, unless someone works to tidy it.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q53; [June 2019](../../previous-papers/2019.md?id=june-2019) Q58; [November 2020](../../previous-papers/2020.md?id=november-2020) Q20; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q23.

### Software maturity index

SMI = (M − (added + changed + deleted))/M, where M is the number of modules in the **present** release.

**Worked example.** Present release 500 modules: 20 added, 40 changed, 10 deleted: (500 − 70)/500 = **0.86**. When it comes near 1, the product is becoming stable.

**What belongs in version control?** Source, documents, build files, tests. **Not** output files that can be made again.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q57; [November 2021](../../previous-papers/2021.md?id=november-2021) Q16.

### Re-engineering and reverse engineering

```mermaid
flowchart TD
  N0["Old code"] --> N1
  N1["Reverse engineering: find the design"] --> N2
  N2["Restructure"] --> N3
  N3["Forward engineering"] --> N4
  N4["New code"]
```

| Term | From → to |
|---|---|
| Forward engineering | Needs → design → code |
| Reverse engineering | Code → design → needs |
| Restructuring | Better code, same level |
| Re-engineering | Old system → understood → rebuilt |

**Steps:** list the systems, rebuild the documents, reverse engineer, restructure the code, restructure the data, forward engineer.

Choose it when the software still matters to the business but is hard to change.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q58; [June 2025](../../previous-papers/2025.md?id=june-2025) Q18.

### Software reuse

Reuse code, designs, tests and even documents. **Benefits:** quicker, cheaper, already tested. **Difficulties:** finding the right part, understanding it, trusting it, and small mismatches. **Levels:** functions, classes, components, frameworks, whole products (**COTS**, commercial off-the-shelf).

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q54; [June 2023](../../previous-papers/2023.md?id=june-2023) Q19.

### What "open source" means

The Open Source Definition lists conditions for a licence. The main ones:

- Anyone may pass the software on, free or **for money**.
- The source code must be available.
- Changed versions are allowed.
- The licence may protect the author's own source, for example by asking that changes are given as patches or under another name.
- No person, group or field of work may be shut out.

So **open source does not mean that selling is forbidden.** **Freeware** costs nothing, but often gives no source code.

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q55.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Name the configuration idea

Versions, baselines, change control and maintenance.

**1.** An agreed version that can change only by a formal process.

<details><summary>Show the working</summary>

- It is a fixed point to build on.
- **Baseline**

</details>

**2.** The SRS, the code and the test plan are each put under control.

<details><summary>Show the working</summary>

- Anything that can change and matters.
- **Software configuration items (SCI)**

</details>

**3.** The group that says yes or no to a change.

<details><summary>Show the working</summary>

- It looks at the cost and effect.
- **Change control board (CCB)**

</details>

**4.** You take a file out, change it, and put it back.

<details><summary>Show the working</summary>

- Others then get the new version.
- **Check-out and check-in**

</details>

**5.** Two people changed the same line.

<details><summary>Show the working</summary>

- A person must choose.
- **Merge conflict**

</details>

**6.** A separate line of work for a new feature.

<details><summary>Show the working</summary>

- The main line stays safe.
- **Branch**

</details>

**7.** The version that is given to customers.

<details><summary>Show the working</summary>

- Not every version is a release.
- **Release**

</details>

**8.** The same product is made for Windows and for Linux.

<details><summary>Show the working</summary>

- They exist at the same time.
- **Variants**

</details>

**9.** Version 1.1 follows version 1.0.

<details><summary>Show the working</summary>

- It replaces the older one.
- **Revision**

</details>

**10.** Someone checks that the change was made as agreed.

<details><summary>Show the working</summary>

- It comes after the change.
- **Configuration audit**

</details>

**11.** A report tells who changed what and when.

<details><summary>Show the working</summary>

- It keeps the history.
- **Status accounting (status reporting)**

</details>

**12.** In version 2.4.1, a small fix is made. What is the next number in semantic versioning?

<details><summary>Show the working</summary>

- Only the last part (patch) grows.
- **2.4.2**

</details>

**13.** In version 2.4.1, a new feature is added, and old programs still work.

<details><summary>Show the working</summary>

- The middle part (minor) grows, and the patch goes to 0.
- **2.5.0**

</details>

**14.** In version 2.4.1, a change breaks old programs.

<details><summary>Show the working</summary>

- The first part (major) grows.
- **3.0.0**

</details>

**15.** A bug found by a user is repaired.

<details><summary>Show the working</summary>

- It fixes a fault.
- **Corrective maintenance**

</details>

**16.** The program is changed to work on a new operating system.

<details><summary>Show the working</summary>

- The surroundings changed.
- **Adaptive maintenance**

</details>

**17.** A new report is added because users asked for it.

<details><summary>Show the working</summary>

- It improves the product.
- **Perfective maintenance**

</details>

**18.** Code is cleaned so that later problems do not come.

<details><summary>Show the working</summary>

- It acts before a fault.
- **Preventive maintenance**

</details>

**19.** The design is found again from the old code.

<details><summary>Show the working</summary>

- From low level to high level.
- **Reverse engineering**

</details>

**20.** The code is made cleaner, but its behaviour stays the same.

<details><summary>Show the working</summary>

- Users see no difference.
- **Refactoring (restructuring)**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Maintenance

| Type | Reason | Share |
|---|---|---|
| Corrective | A fault | About a fifth |
| Adaptive | New environment or law | About a quarter |
| **Perfective** | New wishes, better speed | The largest, about half |
| Preventive | Easier future changes | Small |

### Configuration management

**Start here.** "It worked yesterday. What changed, who changed it, and why?" Configuration management can answer.

- **Configuration item:** anything under control: code, documents, tests, data.
- **Baseline:** an agreed version; it changes only by a formal procedure.

**Five tasks:** identification, version control, change control, configuration audit, status reporting.

```mermaid
flowchart LR
  R[Change request] --> E[Study effect and cost] --> C{Change control board}
  C -->|No| N[Inform the user]
  C -->|Yes| O[Check out] --> M[Change and test] --> I[Check in] --> B[New baseline]
```

**Version** = a changed copy in time. **Variant** = for another platform at the same time. **Release** = given to customers. *Access control* decides who may change; *synchronisation control* prevents overwriting. **Git** is distributed; Subversion is centralised.

### Reuse and re-engineering

| Term | Direction |
|---|---|
| Forward engineering | Design → code |
| **Reverse engineering** | Code → design, to understand |
| Restructuring | Better code at the same level |
| **Re-engineering** | Reverse + restructure + forward |

Steps of re-engineering: inventory analysis, document restructuring, reverse engineering, code restructuring, data restructuring, forward engineering.

**Reuse** saves time and brings tested parts, but the part must be found, understood and trusted. Levels: code, design (patterns), architecture (product lines), whole products (COTS).

**Lehman's laws:** a used program must keep changing, and its complexity grows unless work is done to reduce it.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. The tax law changes, and the program is changed too. Which maintenance is it?

<details>
<summary>Show answers</summary>

1. **Adaptive**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Change control.* Put the steps of a change in order.

- **A.** Request for a change
- **B.** New version is released
- **C.** Change and test
- **D.** Study of the effects
- **E.** Decision by the change board

Options:

- (A) A, D, E, C, B
- (B) A, C, E, B, D
- (C) B, D, A, C, E
- (D) A, B, C, D, E

<details><summary>Show answer</summary>

**(A)** A, D, E, C, B

The change board (CCB) prevents uncontrolled changes.

</details>

**Q2.** *Words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Baseline | **I** | Agreed state that needs control |
| **B** | Version | **II** | Version for another platform or customer |
| **C** | Release | **III** | Version given to customers |
| **D** | Variant | **IV** | One state in the life of an item |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-III, C-II, D-IV
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-III, D-II

A tool such as Git keeps all versions.

</details>

**Q3.** *Reverse engineering.* Which belong to reverse engineering?

- **A.** Recovering a class diagram from code
- **B.** Finding out how a data file is built
- **C.** Writing new requirements for a new product
- **D.** Understanding a program without documents

Options:

- (A) All of them
- (B) B only
- (C) A, B and D only
- (D) B, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Changing the system afterwards is part of **re-engineering**.

</details>

**Q4.** *Lehman.* One of Lehman's laws says that a program in use

- (A) becomes simpler by itself
- (B) never needs a change
- (C) loses its bugs with time
- (D) must be changed again and again to stay useful

<details><summary>Show answer</summary>

**(D)** must be changed again and again to stay useful

Another law says that it grows more complex unless work is done against it.

</details>

## Past papers

13 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 18 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 70 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 19 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 23, 55 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 16 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 20 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 54, 55, 58 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 53, 57, 58 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q45: Version, release, variant.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q42: What is software re-engineering?

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q13: What does source code management *not* usually provide?
- Q18: Why re-engineer software?
- Q20: Two statements on refactoring.
