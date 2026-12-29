# Basic computer organization

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*How an instruction is stored, fetched and carried out: instruction codes, timing, interrupts*

**In this lesson:** the basics; Stored program idea; Registers of the basic computer; Three kinds of instructions; Instruction cycle with timing; Interrupt cycle; Hardwired and microprogrammed control; Skip instructions, and what happens at an interrupt.

**Exam weight:** 14 questions in 10 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Stored program idea

In early machines, changing the job meant changing wires. **Von Neumann's idea** was to keep the program in memory like data, so that changing the job means loading other numbers. The weak point is that instructions and data share one path, which is called the **von Neumann bottleneck**. **Harvard architecture** gives them separate memories.

## Registers of the basic computer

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

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q82.

## Three kinds of instructions

- **Memory-reference:** use an address. AND, ADD, LDA (load), STA (store), BUN (jump), BSA (jump and save the return address), ISZ (add 1 and skip if zero).
- **Register-reference:** work on AC. CLA (clear), CMA (complement), INC (add 1), HLT (stop).
- **Input-output:** INP (input), OUT (output), ION and IOF (interrupts on and off).

In this machine the opcode 111 means "not a memory instruction". Then the bit I decides between register-reference (0) and input-output (1).

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q13; [November 2020](../../previous-papers/sessions/november-2020.md) Q6; [December 2024](../../previous-papers/sessions/december-2024.md) Q84.

## Instruction cycle with timing

The control unit counts T0, T1, T2, … Each step happens at one count.

| Time | Step |
|---|---|
| T0 | AR ← PC |
| T1 | IR ← M[AR], PC ← PC + 1 |
| T2 | Decode; AR ← address part |
| T3 | If indirect, AR ← M[AR] |
| T4 on | Execute |

**Worked example.** ADD: T4: DR ← M[AR]. T5: AC ← AC + DR, and start the next cycle.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q77; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q77; [December 2023](../../previous-papers/sessions/december-2023.md) Q77; [December 2024](../../previous-papers/sessions/december-2024.md) Q38; [June 2025](../../previous-papers/sessions/june-2025.md) Q73.

## Interrupt cycle

At the end of each instruction the CPU checks: is a device calling, and are interrupts allowed? If yes:

1. Save the return address.
2. Turn further interrupts off.
3. Jump to the service program.
4. Do the job, turn interrupts on, and return.

Without interrupts the CPU would ask a slow keyboard "anything yet?" millions of times for each key press.

**Asked in:** [September 2022](../../previous-papers/sessions/september-2022.md) Q60.

## Hardwired and microprogrammed control

| | Hardwired | Microprogrammed |
|---|---|---|
| Made of | Gates, decoders, counters | A control memory |
| Speed | Faster | Slower |
| To change it | Redesign the circuit | Change the stored bits |
| Usual in | RISC | CISC |

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q81.

## Skip instructions, and what happens at an interrupt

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

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q67; [December 2024](../../previous-papers/sessions/december-2024.md) Q60; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q132.

---

[Previous: Register transfer and microoperations](../unit-02/05-register-transfer-and-microoperations.md) · [Next: Assembly and microprogrammed control](../unit-02/07-assembly-and-microprogrammed-control.md)
