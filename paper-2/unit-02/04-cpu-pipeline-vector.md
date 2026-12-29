# CPU, pipelining and vector processing

[Back to Unit 2](../02-computer-system-architecture.md)

**Syllabus covered:** general register organisation; stack organisation; instruction formats; addressing modes; RISC; CISC; parallel processing; arithmetic and instruction pipelines; vector processing; array processors.

## Register and stack organisation

**General registers.** Two operands are chosen by multiplexers, go through the ALU and return to a chosen register. The *control word* has the fields SEL A, SEL B, SEL D and OPR. With 7 registers and 5 operation bits it is 3 + 3 + 3 + 5 = **14 bits**.

**Stack.** SP points to the top. In a memory stack that grows down: push is SP ← SP − 1, M[SP] ← DR. Pop is DR ← M[SP], SP ← SP + 1.

## Instruction formats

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

## Addressing modes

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

## RISC and CISC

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

## Parallel processing

**Flynn's classes**

| | One data stream | Many data streams |
|---|---|---|
| **One instruction stream** | SISD: classic computer | SIMD: vector and array processors, GPU style |
| **Many instruction streams** | MISD: rare | MIMD: multicore, clusters |

**Amdahl's law:** speedup = 1/((1 − f) + f/s). If 80% of the work is made 4 times faster: 1/(0.2 + 0.2) = **2.5**.

## Pipelining

**Start here.** In a laundry, start the second wash while the first load dries. Each load takes the same time, but loads *finish* more often. Pipelining raises throughput, not the speed of one instruction.

| Clock | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| I1 | IF | ID | EX | MEM | WB | | |
| I2 | | IF | ID | EX | MEM | WB | |
| I3 | | | IF | ID | EX | MEM | WB |

> Time for n tasks in k stages = (k + n − 1) × t, where t = slowest stage + latch delay

The speedup nears **k** for large n if the stages are equal.

**Worked example.** Stages of 60, 50, 90 and 80 ns, latch 10 ns, 1,000 tasks. The clock is 100 ns. Pipelined: 1003 × 100 = 100,300 ns. Not pipelined: 1000 × 280 = 280,000 ns. Speedup = **2.79**.

**Arithmetic pipeline** for floating-point addition: compare exponents → align → add → normalise.

### Hazards

| Hazard | Example | Cure |
|---|---|---|
| Structural | Two stages need memory at once | Separate instruction and data caches |
| Data, RAW | ADD R1…; then SUB uses R1 | Forwarding, stall |
| Data, WAR and WAW | Only when order can change | Register renaming |
| Control | A branch | Prediction, delayed branch |

**Load-use trap.** Even with forwarding, an instruction that uses a value loaded just before it must wait **one** cycle in the 5-stage pipeline.

**CPI with stalls** = 1 + stalls per instruction. With 20% branches, 30% of them wrongly predicted and a penalty of 3: 1 + 0.2 × 0.3 × 3 = **1.18**.

**Expert note.** *Superscalar* issues several instructions in one clock, chosen by hardware. *VLIW* leaves the choice to the compiler. *Superpipelining* uses more and shorter stages.

## Vector and array processors

**Start here.** To add two lists of 100 numbers, a normal CPU fetches and decodes the loop 100 times. A **vector** instruction says it once: C(1:100) = A(1:100) + B(1:100).

- The vector operands stream through a pipeline. **Memory interleaving** supplies one word per clock.
- **Attached array processor:** a helper unit for a host computer.
- **SIMD array processor:** many processing elements do the same step on different data under one control unit. *Masking* switches some of them off.

| | Vector processor | SIMD array |
|---|---|---|
| Parallel in | Time (pipeline) | Space (many units) |

**Speed units:** MIPS (million instructions per second), FLOPS (floating-point operations per second).

## Check yourself

1. A 5-stage pipeline runs 100 instructions with no stalls. How many clocks are needed?
2. PC = 1000 after fetch, and the relative address field is −24. What is the effective address?
3. 60% of a program is made 3 times faster. Find the speedup.
4. Which hazard does register renaming **not** remove?

<details>
<summary>Show answers</summary>

1. **104**.
2. **976**.
3. **1.67**. 1/(0.4 + 0.2).
4. **RAW**, the true dependency.

</details>
