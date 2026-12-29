# Central processing unit

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*The part that does the work: registers, stack, instruction formats, addressing modes, RISC and CISC*

**In this lesson:** the basics; General register organisation; Stack organisation; Instruction formats, one sum four ways; All addressing modes, worked; Status flags and program control; RISC and CISC; Matching addressing modes to uses; Special registers and RISC, in exam words.

**Exam weight:** 10 questions in 7 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## General register organisation

The CPU has several registers joined to the ALU by two input buses and one output bus. A **control word** says which registers feed the ALU, where the answer goes and what to do.

**Worked example.** With 8 registers and 32 ALU operations, the control word needs 3 + 3 + 3 + 5 = **14 bits**.

## Stack organisation

A **stack pointer (SP)** shows the top. In a memory stack that grows downwards:

- **PUSH:** SP ← SP − 1, then M[SP] ← data
- **POP:** data ← M[SP], then SP ← SP + 1

Pushing on a full stack is **overflow**. Popping an empty one is **underflow**.

**Worked example.** (3 + 4) × 5 in postfix is 3 4 + 5 ×. Stack: 3; 3 4; 7; 7 5; 35.

## Instruction formats, one sum four ways

X = (A + B) × C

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q14; [December 2019](../../previous-papers/sessions/december-2019.md) Q10.

## All addressing modes, worked

The instruction holds the number 500. PC = 202 after fetching, R1 = 400, index register = 100. Memory: M[500] = 800, M[400] = 700.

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q13; [June 2019](../../previous-papers/sessions/june-2019.md) Q11; [December 2019](../../previous-papers/sessions/december-2019.md) Q86.

## Status flags and program control

After each calculation the ALU sets **flags**: **Z** (zero), **S** (negative), **C** (carry), **V** (overflow). A conditional jump looks at them. "Jump if equal" is really "subtract and jump if Z = 1".

**Worked example.** 0111 + 0001 = 1000 in 4 bits. As signed numbers 7 + 1 gives −8, so V = 1. There is no carry out, so C = 0.

**Asked in:** [December 2024](../../previous-papers/sessions/december-2024.md) Q83.

## RISC and CISC

| | RISC | CISC |
|---|---|---|
| Instructions | Few, simple | Many, some complex |
| Length | Fixed | Varies |
| Memory use | Only load and store | Many instructions |
| Registers | Many | Fewer |
| Control | Usually hardwired | Usually microprogrammed |
| Example | ARM, MIPS | Intel x86 |

Some RISC chips use **register windows**: a call uses the next set of registers instead of saving to memory.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q89.

## Matching addressing modes to uses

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

## Special registers and RISC, in exam words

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q68; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q133.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q4: Match addressing modes.

---

[Previous: Assembly and microprogrammed control](../unit-02/07-assembly-and-microprogrammed-control.md) · [Next: Pipelining and vector processing](../unit-02/09-pipelining-and-vector-processing.md)
