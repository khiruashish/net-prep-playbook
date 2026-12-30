# Central processing unit

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*The part that does the work: registers, stack, instruction formats, addressing modes, RISC and CISC*

**Exam weight:** 10 questions in 7 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

The **central processing unit (CPU)** has three parts: **registers** (hold data), the **ALU** (does arithmetic and logic) and the **control unit** (gives orders).

A **stack** is a pile where the last item in is the first out, like plates. **PUSH** adds to the top and **POP** removes from it.

**Instruction formats** by number of addresses:

- Three: ADD R1, A, B. Two: ADD R1, B. One: ADD B, using the accumulator. Zero: ADD, using the top two items of the stack.

**Addressing modes** say where the data is:

- **Immediate:** the data is inside the instruction. "Take 5."
- **Direct:** the instruction gives the data's address.
- **Indirect:** it gives a place that holds the address.
- **Register** and **register indirect:** the same two ideas using a register.
- **Relative:** address = PC + offset. **Indexed:** address = base address + index register, useful for arrays.

**Worked example.** PC is 201 after fetching, and the offset is 50. The relative address is 251.

**Worked example.** Evaluate the postfix 3 4 × 5 +: push 3, push 4, × gives 12, push 5, + gives 17.

**RISC** has few simple instructions of equal length, many registers, and only load and store touch memory. **CISC** has many complex instructions of different lengths.

**Exam tip.** Immediate mode needs no memory visit for data, direct needs one, and indirect needs two.

**Quick check.** Which mode suits walking through an array?

<details>
<summary>Show the answer</summary>

Indexed. You only change the index.

</details>

### General register organisation

The CPU has several registers joined to the ALU by two input buses and one output bus. A **control word** says which registers feed the ALU, where the answer goes and what to do.

![General register organisation: registers feed two multiplexers, the ALU, and the result goes back through a decoder](../../assets/diagrams/register-organisation.svg)

**Worked example.** With 8 registers and 32 ALU operations, the control word needs 3 + 3 + 3 + 5 = **14 bits**.

### Stack organisation

![Memory stack that grows down: PUSH lowers the stack pointer and writes, POP reads and raises it](../../assets/diagrams/memory-stack.svg)

*After POP, C is still in memory, but the stack no longer counts it.*

A **stack pointer (SP)** shows the top. In a memory stack that grows downwards:

- **PUSH:** SP ← SP − 1, then M[SP] ← data
- **POP:** data ← M[SP], then SP ← SP + 1

Pushing on a full stack is **overflow**. Popping an empty one is **underflow**.

**Worked example.** (3 + 4) × 5 in postfix is 3 4 + 5 ×. Stack: 3; 3 4; 7; 7 5; 35.

### Instruction formats, one sum four ways

X = (A + B) × C

```mermaid
flowchart LR
  R["Instruction formats"] --> N0["Three-address: ADD R1, A, B"]
  R --> N1["Two-address: ADD R1, B"]
  R --> N2["One-address: ADD B, uses AC"]
  R --> N3["Zero-address: ADD, uses the stack"]
```

| Three-address | Two-address | One-address | Zero-address |
|---|---|---|---|
| ADD R1, A, B | MOV R1, A | LOAD A | PUSH A |
| MUL X, R1, C | ADD R1, B | ADD B | PUSH B |
| | MUL R1, C | MUL C | ADD |
| | MOV X, R1 | STORE X | PUSH C |
| | | | MUL |
| | | | POP X |

Fewer addresses make each instruction shorter but the program longer.

**Worked example.** A 32-bit instruction has two 12-bit addresses. 8 bits remain, giving 256 two-address instructions. If only 250 are used, the 6 free codes give 6 × 2¹² = 24,576 one-address instructions. This is **expanding opcode**.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q14; [December 2019](../../previous-papers/2019.md?id=december-2019) Q10.

### All addressing modes, worked

The instruction holds the number 500. PC = 202 after fetching, R1 = 400, index register = 100. Memory: M[500] = 800, M[400] = 700.

```mermaid
flowchart TD
  I["Address field: 500"] --> A["Immediate: 500 is the data"]
  I --> B["Direct: the data is in box 500"]
  I --> C["Indirect: box 500 holds the address"]
  I --> D["Indexed: add the index register, 600"]
  I --> E["Relative: add PC, 702"]
```

| Mode | Effective address | Value used |
|---|---|---|
| Immediate | None | 500 |
| Direct | 500 | 800 |
| Indirect | M[500] = 800 | M[800] |
| Register | None | 400 |
| Register indirect | 400 | 700 |
| Relative | 202 + 500 = 702 | M[702] |
| Indexed | 500 + 100 = 600 | M[600] |
| Auto-increment | 400, then R1 = 401 | 700 |
| Auto-decrement | R1 = 399 first, then 399 | M[399] |

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q13; [June 2019](../../previous-papers/2019.md?id=june-2019) Q11; [December 2019](../../previous-papers/2019.md?id=december-2019) Q86.

### Matching addressing modes to uses

| Mode | Typical use |
|---|---|
| Immediate | Constants |
| Direct | Global variables |
| Indirect | Pointers |
| Register indirect | Walking through memory |
| Indexed | Arrays |
| Base register | Moving programs in memory (relocation) |
| Relative | Short jumps; code that can run anywhere |
| Auto-increment and decrement | Loops, stacks |
| Implied | CMA, PUSH: the operand is understood |

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q4.

### Status flags and program control

After each calculation the ALU sets **flags**: **Z** (zero), **S** (negative), **C** (carry), **V** (overflow). A conditional jump looks at them. "Jump if equal" is really "subtract and jump if Z = 1".

**Worked example.** 0111 + 0001 = 1000 in 4 bits. As signed numbers 7 + 1 gives −8, so V = 1. There is no carry out, so C = 0.

All the flags, with 8-bit examples: [flag register](06-basic-computer-organization.md?id=flag-register-zero-carry-parity-sign-and-overflow).

**Asked in:** [December 2024](../../previous-papers/2024.md?id=december-2024) Q83.

### RISC and CISC

| | RISC | CISC |
|---|---|---|
| Instructions | Few, simple | Many, some complex |
| Length | Fixed | Varies |
| Memory use | Only load and store | Many instructions |
| Registers | Many | Fewer |
| Control | Usually hardwired | Usually microprogrammed |
| Example | ARM, MIPS | Intel x86 |

Some RISC chips use **register windows**: a call uses the next set of registers instead of saving to memory.

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q89.

### Special registers and RISC, in exam words

| Statement | True? |
|---|---|
| PC holds the address of the next instruction | Yes |
| IR holds the instruction now being done | Yes |
| IR holds an address of the first instruction | No |
| The accumulator holds ALU results | Yes |
| RISC has fixed-length, one-cycle instructions | Yes |
| RISC puts more work on the compiler (software) | Yes |
| RISC has many addressing modes | No |
| In RISC, any instruction may use memory | No, only load and store |

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q68; [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q133.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Register and stack organisation

**General registers.** Two operands are chosen by multiplexers, go through the ALU and return to a chosen register. The *control word* has the fields SEL A, SEL B, SEL D and OPR. With 7 registers and 5 operation bits it is 3 + 3 + 3 + 5 = **14 bits**.

**Stack.** SP points to the top. In a memory stack that grows down: push is SP ← SP − 1, M[SP] ← DR. Pop is DR ← M[SP], SP ← SP + 1.

### Instruction formats

**Start here.** The same sum can be written with 3, 2, 1 or 0 addresses. X = (A + B) × C:

| Three-address | Two-address | One-address | Zero-address |
|---|---|---|---|
| ADD R1, A, B | MOV R1, A | LOAD A | PUSH A |
| MUL X, R1, C | ADD R1, B | ADD B | PUSH B |
| | MUL R1, C | MUL C | ADD |
| | MOV X, R1 | STORE X | PUSH C |
| | | | MUL |
| | | | POP X |

Fewer addresses mean shorter instructions but longer programs.

**Expanding opcodes.** 16-bit instructions, 4-bit addresses. Two-address instructions use 8 opcode bits. If 250 are used, 6 patterns are left, and each gives 2⁴ = 16 one-address instructions: **96**.

### Addressing modes

**Start here.** A mode says how to find the operand. "Here is ₹10" is immediate. "It is in drawer 5" is direct. "Drawer 5 has a note that names the place" is indirect.

**Worked example.** The address field is 500, PC (after fetch) = 202, R1 = 400, index XR = 100. Memory: M[400] = 700, M[500] = 800, M[600] = 900, M[702] = 325, M[800] = 300.

| Mode | Effective address | Operand | Good for |
|---|---|---|---|
| Immediate | – | 500 | Constants |
| Direct | 500 | 800 | Global variables |
| Indirect | M[500] = 800 | 300 | Pointers |
| Relative | 202 + 500 = 702 | 325 | Jumps, movable code |
| Indexed | 100 + 500 = 600 | 900 | Arrays |
| Register | – | 400 | Fast locals |
| Register indirect | 400 | 700 | Pointers |
| Auto-increment | 400, then R1 = 401 | 700 | Walking an array |
| Auto-decrement | R1 = 399, then 399 | M[399] | Stacks |

**Indexed and base register** look the same, but the roles differ. In indexed mode the instruction holds the array start and the register changes. In base mode the register holds the program start and the instruction holds the offset.

### RISC and CISC

| | RISC | CISC |
|---|---|---|
| Instructions | Few, simple, equal length | Many, different lengths |
| Memory access | Only load and store | Many instructions |
| Registers | Many | Few |
| Control | Hardwired | Often microprogrammed |
| Code size | Larger | Smaller |
| Examples | ARM, MIPS, RISC-V | x86 |

> CPU time = instructions × CPI × clock period

CISC lowers the first factor. RISC lowers the other two.

**Register windows:** neighbouring calls share registers, so parameters need no copying. Window size = L + 2C + G. Total = (L + C)W + G. For L = 10, C = 6, G = 10, W = 8: **138** registers.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. PC = 1000 after fetch, and the relative address field is −24. What is the effective address?

<details>
<summary>Show answers</summary>

1. **976**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Stack machine.* How does a zero-address machine work out (A + B) × C?

- (A) PUSH A, PUSH B, ADD, PUSH C, MUL
- (B) PUSH A, PUSH B, PUSH C, ADD, MUL
- (C) PUSH A, ADD, PUSH B, MUL, PUSH C
- (D) ADD A, B, MUL C

<details><summary>Show answer</summary>

**(A)** PUSH A, PUSH B, ADD, PUSH C, MUL

It is the postfix form A B + C ×.

</details>

**Q2.** *Effective address.* The program counter (already moved on) is 804 and the relative address is −12. Which address is used?

- (A) 816
- (B) 804
- (C) 780
- (D) 792

<details><summary>Show answer</summary>

**(D)** 792

804 − 12 = 792.

</details>

**Q3.** *RISC.* Which fit a RISC processor?

- **A.** Only load and store use the memory
- **B.** Many registers
- **C.** Instructions of many different lengths
- **D.** Easy to use with a pipeline

Options:

- (A) A only
- (B) B and D only
- (C) A, B and D only
- (D) D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Different lengths and many addressing modes are typical of CISC.

</details>

**Q4.** *Flags.* Match each status flag with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Z | **I** | The result does not fit in two's complement |
| **B** | S | **II** | The result is negative |
| **C** | C | **III** | A carry left the highest bit |
| **D** | V | **IV** | The result is 0 |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-IV, B-II, C-III, D-I
- (C) A-IV, B-I, C-II, D-III
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

Conditional jumps test these flags.

</details>

## Past papers

9 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 133 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 83 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 89 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 10, 68, 86 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 11 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 13, 14 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q4: Match addressing modes.
