# Digital logic circuits and components

[Back to Unit 2](../02-computer-system-architecture.md)

**Syllabus covered:** digital computers; logic gates; Boolean algebra; map simplification; combinational circuits; flip-flops; sequential circuits; integrated circuits; decoders; multiplexers; registers and counters; memory unit.

Boolean algebra and maps are explained in [Boolean algebra](../unit-01/06-boolean-algebra.md). For the seven gates with symbols, truth tables and a circuit diagram, see [logic gates from zero](../../beginner/unit-02/01-logic-gates-and-boolean-algebra.md).

## From switch to computer

**Start here.** A computer is built in layers. Each layer hides the one below.

```mermaid
flowchart LR
  T[Transistor] --> G[Gate] --> B["Block: adder, register"] --> P["Processor"] --> S[Software]
```

**Integrated circuits** put many gates on one chip.

| Scale | Gates (rough) | Example |
|---|---|---|
| SSI | Under 10 | A few NAND gates |
| MSI | 10 to 200 | Decoder, counter |
| LSI | 200 to a few thousand | Small memory |
| VLSI | Many thousands and more | Processor |

Families: **TTL** (standard), **ECL** (fastest, uses most power), **MOS** (dense), **CMOS** (lowest static power, used today).

## Two kinds of circuit

| | Combinational | Sequential |
|---|---|---|
| Output depends on | Present input only | Present input **and** stored state |
| Memory | No | Yes |
| Example | Adder, multiplexer | Counter, register |

## Combinational blocks

### Adders

A **half adder** adds two bits: S = A ⊕ B, C = AB. A **full adder** also takes the carry from the right: S = A ⊕ B ⊕ Cᵢₙ, Cₒᵤₜ = AB + Cᵢₙ(A ⊕ B).

```mermaid
flowchart LR
  A0["A₀ B₀"] --> F0[FA] -->|C₁| F1[FA] -->|C₂| F2[FA] -->|C₃| F3[FA] --> C4[C₄]
  A1["A₁ B₁"] --> F1
  A2["A₂ B₂"] --> F2
  A3["A₃ B₃"] --> F3
```

In this **ripple-carry** adder the last stage waits for all the others: delay O(n). **Carry look-ahead** computes all carries together from *generate* Gᵢ = AᵢBᵢ and *propagate* Pᵢ = Aᵢ ⊕ Bᵢ:

> C₁ = G₀ + P₀C₀ and C₂ = G₁ + P₁G₀ + P₁P₀C₀

**Subtract with an adder:** A − B = A + B′ + 1. An XOR gate on each B bit, controlled by M, gives both: M = 0 adds and M = 1 subtracts.

### Decoder, encoder, multiplexer

| Block | Lines | Think of |
|---|---|---|
| Decoder | n → 2ⁿ | A room number lights one lamp |
| Encoder | 2ⁿ → n | Which button was pressed? |
| Multiplexer (MUX) | 2ⁿ data + n select → 1 | A railway switch |
| Demultiplexer | 1 + n select → 2ⁿ | The switch in reverse |

- Each decoder output is a **minterm**. So a decoder and OR gates give any function.
- A 2ⁿ⁻¹-to-1 MUX with one inverter gives any function of **n** variables.
- A 4 × 16 decoder from 2 × 4 decoders needs **5**: 4 outputs + 1 to choose.
- A 16-to-1 MUX from 4-to-1 needs **5**: 4 + 1.

**Worked example.** F(A, B, C) = Σ(1, 2, 6, 7) with a 4-to-1 MUX, A and B as select lines:

| AB | Minterms | Value for C = 0, 1 | Input |
|---|---|---|---|
| 00 | 0, 1 | 0, 1 | C |
| 01 | 2, 3 | 1, 0 | C′ |
| 10 | 4, 5 | 0, 0 | 0 |
| 11 | 6, 7 | 1, 1 | 1 |

## Flip-flops

**Start here.** A flip-flop remembers one bit. It changes only at a clock edge, as a camera records only at the click.

| Type | Next state Q⁺ | Behaviour |
|---|---|---|
| SR | S + R′Q, with SR = 0 | Set, reset; S = R = 1 forbidden |
| D | D | Copies the input |
| JK | JQ′ + K′Q | As SR, but J = K = 1 toggles |
| T | T ⊕ Q | Toggles if T = 1 |

**Excitation table** (which input gives this change?). X means don't care:

| Q → Q⁺ | S R | D | J K | T |
|---|---|---|---|---|
| 0 → 0 | 0 X | 0 | 0 X | 0 |
| 0 → 1 | 1 0 | 1 | 1 X | 1 |
| 1 → 0 | 0 1 | 0 | X 1 | 1 |
| 1 → 1 | X 0 | 1 | X 0 | 0 |

- **Latch:** reacts for the whole time the clock is high. **Flip-flop:** reacts at an edge.
- **Race-around:** a level-triggered JK with J = K = 1 toggles again and again in one pulse. Edge triggering or master-slave cures it.
- **Convert:** JK to D by J = D, K = D′. JK to T by J = K = T.

## Sequential design

**Mealy** output depends on state and input. **Moore** output depends on state only, and may need more states.

Steps: state diagram → state table → reduce states → assign bits → excitation table → maps → circuit.

```mermaid
stateDiagram-v2
  [*] --> S0
  S0 --> S1: 1 / 0
  S0 --> S0: 0 / 0
  S1 --> S1: 1 / 0
  S1 --> S2: 0 / 0
  S2 --> S1: 1 / 1
  S2 --> S0: 0 / 0
```

This Mealy machine finds **101** with overlap. On 10101 it gives 0, 0, 1, 0, 1.

## Registers and counters

- **Register:** n flip-flops hold n bits. **Shift register** types: SISO, SIPO, PISO, PIPO.
- **Counter:** a register that steps through states.

| Counter | States with n flip-flops |
|---|---|
| Binary | 2ⁿ |
| Ring | n |
| Johnson (twisted ring) | 2n |

- **Ripple counter:** each stage clocks the next. It is simple but slow: the delay is n × t. **Synchronous:** one clock for all.
- A mod-10 counter needs ⌈log₂ 10⌉ = **4** flip-flops. A mod-6 followed by a mod-10 divides the clock by **60**.

**Exam example.** A 4-bit ripple counter with 20 ns per flip-flop settles in 80 ns, so the top clock rate is 1/80 ns = **12.5 MHz**.

## Memory unit

A memory of 2ᵏ words of n bits has k address lines and n data lines. **4K × 8** has 12 address lines and 8 data lines.

**Chips needed** = (words wanted ÷ words per chip) × (bits wanted ÷ bits per chip). For 64K × 16 from 16K × 8: 4 × 2 = **8** chips, with a 2 × 4 decoder.

| | SRAM | DRAM |
|---|---|---|
| Cell | About 6 transistors | 1 transistor + 1 capacitor |
| Refresh | No | Yes |
| Speed and cost | Fast, dear | Slower, cheap |
| Used for | Cache | Main memory |

## Check yourself

1. How many flip-flops does a mod-12 Johnson counter need?
2. How many 1K × 4 chips build an 8K × 8 memory?
3. Which J and K move Q from 1 to 0?
4. How many full adders and half adders are needed at least to add two 4-bit numbers with no carry-in?

<details>
<summary>Show answers</summary>

1. **6**. 2n = 12.
2. **16**. 8 × 2.
3. **K = 1**, J does not matter.
4. **3 full adders and 1 half adder**.

</details>
