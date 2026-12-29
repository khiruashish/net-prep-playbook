# Register transfer, basic computer and control

[Back to Unit 2](../02-computer-system-architecture.md)

**Syllabus covered:** register transfer language; bus and memory transfers; micro-operations; stored program organisation; registers; instructions; timing and control; instruction cycle; memory-reference instructions; input-output and interrupt; programming the basic computer; microprogrammed control.

This part of the syllabus follows the "basic computer" of Morris Mano's textbook.

## Register transfer language

**Start here.** RTL describes what the hardware does in one clock pulse, in one short line.

| Statement | Meaning |
|---|---|
| R2 ← R1 | Copy R1 into R2; R1 does not change |
| P: R2 ← R1 | Do it only if control signal P = 1 |
| DR ← M[AR] | Read memory at the address in AR |
| M[AR] ← DR | Write memory |
| A ← B, C ← D | Both in the same clock pulse |

**Common bus.** Wires from every register to every other would be too many. One shared bus with multiplexers is enough: for **k registers of n bits, use n multiplexers of size k × 1**. *Example:* 8 registers of 16 bits need 16 multiplexers of 8 × 1, with 3 select lines. Three-state buffers and one decoder are the other way.

## Micro-operations

| Group | Examples |
|---|---|
| Arithmetic | Add, subtract (R1 + R2′ + 1), increment |
| Logic | AND (*mask*, clears bits), OR (*selective set*), XOR (*selective complement*) |
| Shift | Logical (fills 0), circular (wraps), arithmetic (keeps the sign) |

For 10010110: logical right 01001011, circular right 01001011, arithmetic right 11001011. An arithmetic *left* shift overflows if the sign bit changes.

## The basic computer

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

## Instruction cycle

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

## Input-output and interrupt

- **Flags:** FGI = 1 means a character has arrived. FGO = 1 means the output device is free.
- **Polling:** the program keeps testing the flag and wastes time.
- **Interrupt:** the device signals. If IEN = 1, the computer finishes the current instruction, stores PC at address **0**, sets PC to **1**, and clears IEN.

## Programming the basic computer

| Level | Add two numbers |
|---|---|
| Machine | 2004, 1005, 3006 in hex |
| Assembly | LDA A / ADD B / STA C |
| High level | C = A + B |

**Assembler, two passes**

1. **First pass:** give an address to every line and put labels in the symbol table.
2. **Second pass:** translate with the table. Two passes are needed because a label may be used before it is defined.

**Pseudo-instructions** guide the assembler and are not machine instructions: ORG, END, DEC, HEX.

**Loop:** load −n in a counter word; ISZ at the end of the loop leaves it after n rounds.

**Subroutine:** `BSA SUB` stores the return address in the *first word* of SUB. `BUN SUB I` returns through it. **Trap:** a recursive call would overwrite that word, so recursion fails without a stack.

## Control unit

**Start here.** The control unit is the conductor. In each clock step it tells the registers, the ALU and memory what to do.

| | Hardwired | Microprogrammed |
|---|---|---|
| Made of | Gates and counters | A small ROM of *microinstructions* |
| Speed | Faster | Slower |
| Changes | Rewire | Rewrite the ROM |
| Typical of | RISC | CISC |

```mermaid
flowchart LR
  IR[Opcode in IR] --> M[Mapping]
  M --> CAR[Control address register]
  CAR --> CM[(Control memory)]
  CM --> CDR[Control data register]
  CDR -->|control signals| DP[Data path]
  CDR -->|next address| S[Sequencer]
  S --> CAR
```

**Next address** can be: current + 1; a branch (with or without a condition); a mapping from the opcode; or a return from a subroutine. *Mapping example:* opcode 1011 → 0 **1011** 00 gives each routine 4 words.

| | Horizontal | Vertical |
|---|---|---|
| Bits | One for each signal, wide | Encoded fields, narrow |
| Parallel actions | Many | Few |
| Needs decoders | No | Yes |

**Exam example.** 40 signals in groups of 7, 15 and 18 of which at most one per group is active. Horizontal: 40 bits. Vertical: ⌈log₂ 8⌉ + ⌈log₂ 16⌉ + ⌈log₂ 19⌉ = 3 + 4 + 5 = **12 bits** (one code in each group means "none").

**Size of control memory** = number of microinstructions × (control bits + condition bits + address bits). For 1,024 words the address field is 10 bits.

## Check yourself

1. How many memory accesses does STA with indirect addressing need?
2. Why does PC have 12 bits here?
3. A bus joins 16 registers of 32 bits. How many multiplexers, of what size, does it need?
4. Which micro-operation clears the left 4 bits of a byte?

<details>
<summary>Show answers</summary>

1. **3**: fetch, read the address, write the data.
2. Memory has 4096 = 2¹² words.
3. **32 multiplexers of 16 × 1**.
4. **AND with 00001111** (mask).

</details>
