# Basic computer organization

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*How an instruction is stored, fetched and carried out: instruction codes, timing, interrupts*

**Exam weight:** 14 questions in 10 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

A program is a list of instructions kept in memory. The processor repeats one loop for each of them, called the **instruction cycle**.

- **Fetch:** get the instruction from memory.
- **Decode:** work out what it asks for.
- **Get the address and the data** if it needs any.
- **Execute:** do it. Then move to the next one.

It is like cooking from a recipe book: read a line, understand it, take the item from the shelf, do the step.

An **instruction** has an **opcode** (what to do) and an **address** (where the data is). With a 16-bit instruction and a 12-bit address, 4 bits remain, which allow 2⁴ = 16 codes.

Important registers: **PC** (address of the next instruction), **IR** (the current instruction), **AR** (an address), **DR** (data), **AC** (accumulator, holds results).

**Worked example.** Fetch in register language: AR ← PC. Then IR ← M[AR] and PC ← PC + 1.

An **interrupt** is a signal that says "please stop and look at this", like a phone ringing while you cook. The processor saves its place, runs a short service program, and then returns.

**Hardwired control** makes the control signals with gates: fast but hard to change. **Microprogrammed control** reads them from a small memory: slower but easy to change.

**Exam tip.** Direct address: the field gives the location of the data. Indirect address: it gives the location where the address is kept, so one more memory visit is needed.

**Quick check.** A memory has 4096 words. How many address bits are needed?

<details>
<summary>Show the answer</summary>

12, because 2¹² = 4096.

</details>

### Stored program idea

In early machines, changing the job meant changing wires. **Von Neumann's idea** was to keep the program in memory like data, so that changing the job means loading other numbers. The weak point is that instructions and data share one path, which is called the **von Neumann bottleneck**. **Harvard architecture** gives them separate memories.

### Registers of the basic computer

Textbooks (Mano) use a small teaching computer with 4096 words of 16 bits.

| Register | Bits | Holds |
|---|---|---|
| PC | 12 | Address of the next instruction |
| AR | 12 | Address for memory |
| IR | 16 | The present instruction |
| DR | 16 | Data from memory |
| AC | 16 | Results |
| TR | 16 | Temporary data |
| INPR, OUTR | 8 | Input and output characters |

Its instruction has 1 bit I (direct or indirect), 3 bits of opcode and a 12-bit address.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q82.

### CPU registers, one by one

A **register** is a tiny, very fast store inside the CPU. Each special register has one job.

![CPU registers and memory: PC to MAR, MAR to memory, memory to MDR, MDR to IR or AC, and the ALU with AC](../../assets/diagrams/cpu-registers.svg)

*The numbers 1 to 4 show the path of a fetch.*

| Register | Full name | Its job |
|---|---|---|
| **PC** | Program counter | Holds the address of the **next** instruction |
| **AR** or MAR | (Memory) address register | Holds the address of the memory box to read or write |
| **DR**, MDR or MBR | (Memory) data or buffer register | Holds the word that is coming from memory or going to it |
| **IR** | Instruction register | Holds the instruction that is being carried out **now** |
| **AC** | Accumulator | Holds one number for the ALU, and then the result |
| **XR** or IX | Index register | Holds a number that is added to an address, useful for arrays |
| **SP** | Stack pointer | Holds the address of the top of the stack |

- **MDR and MBR are the same register.** Two books give it two names.
- **AR and MAR** also do the same job.
- **AC is the busiest register** in a one-address machine. ADD 500 means AC ← AC + M[500]. AC is never written in the instruction.

**Exam trap.** Some slides expand IR as "index register". In most textbooks and exam questions **IR is the instruction register**, and the index register is XR or IX. Read the options carefully.

**Size rule.** The size of AR and PC decides how many boxes can be named: 12 bits give 2¹² = 4096. The size of DR and AC is the word size.

### Fetch, decode and execute, step by step

- **Fetch:** copy the instruction from memory into IR. PC then moves to the next instruction.
- **Decode:** the control unit reads the opcode and finds what to do and which data it needs.
- **Execute:** get the data if needed, do the work in the ALU, and keep the result in AC, in another register or in memory.

Then the loop starts again. It goes on until a HALT.

**Worked example.** Box 200 holds the instruction **ADD 500**. Box 500 holds 7. AC holds 5 and PC holds 200.

| Step | What happens | Registers after it |
|---|---|---|
| Fetch 1 | AR ← PC | AR = 200 |
| Fetch 2 | IR ← M[AR], PC ← PC + 1 | IR = ADD 500, PC = 201 |
| Decode | The opcode says ADD; AR ← 500 | AR = 500 |
| Execute 1 | DR ← M[AR] | DR = 7 |
| Execute 2 | AC ← AC + DR | AC = **12** |

Memory was read **twice**: once for the instruction and once for the number.

**Exam trap.** PC goes up during the **fetch**. So while an instruction is being executed, PC already points to the next one.

### Three kinds of instructions

- **Memory-reference:** use an address. AND, ADD, LDA (load), STA (store), BUN (jump), BSA (jump and save the return address), ISZ (add 1 and skip if zero).
- **Register-reference:** work on AC. CLA (clear), CMA (complement), INC (add 1), HLT (stop).
- **Input-output:** INP (input), OUT (output), ION and IOF (interrupts on and off).

In this machine the opcode 111 means "not a memory instruction". Then the bit I decides between register-reference (0) and input-output (1).

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q13; [November 2020](../../previous-papers/2020.md?id=november-2020) Q6; [December 2024](../../previous-papers/2024.md?id=december-2024) Q84.

### Instruction cycle with timing

The control unit counts T0, T1, T2, … Each step happens at one count.

| Time | Step |
|---|---|
| T0 | AR ← PC |
| T1 | IR ← M[AR], PC ← PC + 1 |
| T2 | Decode; AR ← address part |
| T3 | If indirect, AR ← M[AR] |
| T4 on | Execute |

**Worked example.** ADD: T4: DR ← M[AR]. T5: AC ← AC + DR, and start the next cycle.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q77; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q77; [December 2023](../../previous-papers/2023.md?id=december-2023) Q77; [December 2024](../../previous-papers/2024.md?id=december-2024) Q38; [June 2025](../../previous-papers/2025.md?id=june-2025) Q73.

### Interrupt cycle

At the end of each instruction the CPU checks: is a device calling, and are interrupts allowed? If yes:

1. Save the return address.
2. Turn further interrupts off.
3. Jump to the service program.
4. Do the job, turn interrupts on, and return.

Without interrupts the CPU would ask a slow keyboard "anything yet?" millions of times for each key press.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q60.

### Hardwired and microprogrammed control

| | Hardwired | Microprogrammed |
|---|---|---|
| Made of | Gates, decoders, counters | A control memory |
| Speed | Faster | Slower |
| To change it | Redesign the circuit | Change the stored bits |
| Usual in | RISC | CISC |

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q81.

### Skip instructions, and what happens at an interrupt

| Instruction | Skips the next one if |
|---|---|
| SPA | AC is positive |
| SNA | AC is negative |
| SZA | AC is zero |
| SZE | E is zero |
| ISZ | The memory word becomes 0 after adding 1 |
| SKI | The input flag is on |

**Interrupt, in order:** finish the present instruction → save PC and status → get the address of the service routine → run it → restore → go on.

**Inside the routine:** save registers → find which flag is set → serve that device → restore registers → turn interrupts on → return.

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q67; [December 2024](../../previous-papers/2024.md?id=december-2024) Q60; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q132.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### The basic computer

**Stored program:** instructions and data share one memory of 4096 words of 16 bits.

| Bits | 15 | 14–12 | 11–0 |
|---|---|---|---|
| Field | I (1 = indirect) | Opcode | Address |

| Register | Bits | Holds |
|---|---|---|
| PC | 12 | Address of the next instruction |
| AR | 12 | Memory address |
| IR | 16 | Current instruction |
| DR | 16 | Memory operand |
| AC | 16 | Accumulator |
| TR | 16 | Temporary data |
| INPR, OUTR | 8 | Input and output characters |

**Three instruction kinds**

- Opcode 000 to 110: **memory-reference** (7).
- Opcode 111, I = 0: **register-reference** (12, such as CLA, CMA, INC, HLT).
- Opcode 111, I = 1: **input-output** (6, such as INP, OUT, ION).

| Instruction | Does |
|---|---|
| AND, ADD | AC with the memory word |
| LDA, STA | Load AC, store AC |
| BUN | Jump: PC ← AR |
| BSA | Call: M[AR] ← PC, PC ← AR + 1 |
| ISZ | Add 1 to the word; skip the next instruction if it becomes 0 |

### Instruction cycle

```mermaid
flowchart TD
  T0["T0: AR ← PC"] --> T1["T1: IR ← M[AR], PC ← PC + 1"]
  T1 --> T2["T2: decode, AR ← IR(0–11), I ← IR(15)"]
  T2 --> D{Opcode 111?}
  D -->|Yes| R["T3: register or I/O instruction"]
  D -->|No| I{"I = 1?"}
  I -->|Yes| J["T3: AR ← M[AR]"]
  I -->|No| K["T3: nothing"]
  J --> X["T4 onwards: execute"]
  K --> X
  X --> T0
  R --> T0
```

A **sequence counter** and decoder produce T0, T1, …; the last step of each instruction clears it.

**LDA:** T4: DR ← M[AR]. T5: AC ← DR, SC ← 0.

**Memory reads.** ADD direct needs 2 (fetch, operand). ADD indirect needs **3** (fetch, address, operand).

### Input-output and interrupt

- **Flags:** FGI = 1 means a character has arrived. FGO = 1 means the output device is free.
- **Polling:** the program keeps testing the flag and wastes time.
- **Interrupt:** the device signals. If IEN = 1, the computer finishes the current instruction, stores PC at address **0**, sets PC to **1**, and clears IEN.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many memory accesses does STA with indirect addressing need?
2. Why does PC have 12 bits here?

<details>
<summary>Show answers</summary>

1. **3**: fetch, read the address, write the data.
2. Memory has 4096 = 2¹² words.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Registers.* Match each register with its content.

| | List I | | List II |
|---|---|---|---|
| **A** | PC | **I** | The instruction being done |
| **B** | IR | **II** | Address for the memory |
| **C** | AR | **III** | Address of the next instruction |
| **D** | AC | **IV** | Result of the calculation |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-I, B-IV, C-II, D-III
- (C) A-I, B-III, C-II, D-IV
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

The data register DR holds the operand from memory.

</details>

**Q2.** *Fetch and execute.* Put the steps in order.

- **A.** AR ← PC
- **B.** Find the effective address
- **C.** Execute
- **D.** Decode the operation code
- **E.** IR ← M[AR], PC ← PC + 1

Options:

- (A) A, C, E, B, D
- (B) E, A, D, C, B
- (C) E, C, D, A, B
- (D) A, E, D, B, C

<details><summary>Show answer</summary>

**(D)** A, E, D, B, C

The effective address is needed only by instructions that use memory.

</details>

**Q3.** *Stored program.* Read the assertion and the reason, then choose.

- **Assertion A:** Instructions and data can lie in the same memory.
- **Reason R:** Both are stored as binary words.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

This is the idea of the stored-program (von Neumann) computer.

</details>

**Q4.** *Control unit.* Compared with a hardwired control unit, a microprogrammed one is

- (A) easier to change but slower
- (B) faster but harder to change
- (C) slower and harder to change
- (D) faster and easier to change

<details><summary>Show answer</summary>

**(A)** easier to change but slower

Its control signals are read from a control memory, and this costs time.

</details>

**Q5.** *Which register.* Which register holds the address of the instruction that will be fetched next?

- (A) IR
- (B) AC
- (C) PC
- (D) MDR

<details><summary>Show answer</summary>

**(C)** PC

IR holds the present instruction, and PC points to the next one.

</details>

**Q6.** *Names.* Which pair is two names for the same register?

- (A) PC and SP
- (B) MDR and MBR
- (C) IR and PC
- (D) AC and AR

<details><summary>Show answer</summary>

**(B)** MDR and MBR

Memory data register and memory buffer register are the same.

</details>

**Q7.** *Trace.* PC = 300. Box 300 holds LDA 600 (load AC from 600) and box 600 holds 25. Each instruction takes one box. What are PC and AC after this instruction?

- (A) PC = 301, AC = 25
- (B) PC = 300, AC = 600
- (C) PC = 601, AC = 25
- (D) PC = 301, AC = 600

<details><summary>Show answer</summary>

**(A)** PC = 301, AC = 25

The fetch adds 1 to PC. The execute step puts the contents of box 600 in AC.

</details>

**Q8.** *Decode.* What happens in the decode step?

- (A) The result is written to memory
- (B) The next instruction is copied to IR
- (C) The ALU adds two numbers
- (D) The control unit works out which operation the opcode asks for

<details><summary>Show answer</summary>

**(D)** The control unit works out which operation the opcode asks for

Copying to IR is the fetch. The ALU works in the execute step.

</details>

## Past papers

14 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 132 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 73 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 38, 60, 84 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 82 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 67, 77 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 77 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 77 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 60 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 6, 81 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 13 |
