# Flip-flops and sequential circuits

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*Circuits that remember: registers, shift registers, counters, memory units*

**Exam weight:** 11 questions in 7 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Sequential circuits** remember the past, like a lift that knows its floor. A **flip-flop** keeps one bit, called Q, until a clock pulse tells it to change. The **clock** is a steady tick that keeps every part in step.

| Type | At the clock tick | Next Q |
|---|---|---|
| SR | S = 1 sets, R = 1 resets; S = R = 1 is not allowed | S + R′Q |
| D | Copies the input D | D |
| JK | Like SR, but J = K = 1 flips Q | JQ′ + K′Q |
| T | T = 1 flips Q, T = 0 holds it | T ⊕ Q |

**Race-around** happens in a level-triggered JK when J = K = 1 and the clock stays high too long, so Q keeps flipping. A **master-slave** or edge-triggered flip-flop fixes it.

- **Register:** flip-flops side by side that store a number.
- **Shift register:** moves its bits one place per tick.
- **Counter:** steps through numbers. n flip-flops give at most 2ⁿ states.
- **Ripple counter:** passes the clock along, so it is slower. In a **synchronous** counter all flip-flops tick together.
- A ring counter has n states and a Johnson counter has 2n.

**Worked example.** A counter from 0 to 9 has 10 states. 2³ = 8 is too few and 2⁴ = 16 is enough, so it needs **4** flip-flops.

**Exam tip.** Learn the next-Q column. Most flip-flop questions need only that.

**Quick check.** A JK flip-flop has J = K = 1 and Q = 0. What is Q after the tick?

<details>
<summary>Show the answer</summary>

1. The JK flips.

</details>

### What is a sequential circuit?

A **sequential circuit** gives an output that depends on the present input **and on the past**. The past is kept as a few stored bits, called the **state**.

Press "5" in a lift. It goes up from floor 2 but down from floor 8. The same input gives a different result, because the lift remembers its floor.

```mermaid
flowchart TD
  I["Input"] --> G["Logic gates"]
  G --> O["Output"]
  G -->|"next state"| M["Memory: flip-flops"]
  M -->|"present state"| G
  C["Clock"] --> M
```

**Function:** to store bits, count, move data and do steps in a fixed order.

The gates in the middle are a [combinational circuit](02-k-maps-and-combinational-circuits.md?id=what-is-a-combinational-circuit). Sequential = combinational + memory + feedback.

- **Moore machine:** the output depends on the state only.
- **Mealy machine:** the output depends on the state and the input, so it can react sooner and often needs fewer states.

### Synchronous and asynchronous sequential circuits

A **synchronous** circuit changes state only at a clock pulse, like a school where every class moves when the bell rings. An **asynchronous** circuit changes as soon as an input changes, like people who each move when they are ready.

| Point | Synchronous | Asynchronous |
|---|---|---|
| State changes | Only at a clock pulse | As soon as an input changes |
| Memory | Clocked flip-flops | Latches or feedback through gates |
| Speed | Set by the slowest path | Can be faster: no wait for a clock |
| Design and testing | Easier | Harder |
| Main problem | Clock skew | Races and hazards |
| Examples | Register, synchronous counter | SR latch, handshake circuit |

- **Clock skew:** the same pulse reaches two flip-flops at slightly different times.
- **Race:** two state bits must change together, and one wins. It is a **critical race** if the final state depends on the winner.
- **Hazard:** a short wrong output, because signals travel paths of different length.

**Exam trap.** A **ripple counter** is called asynchronous because its flip-flops do not share one clock: each one clocks the next.

### Advantages and disadvantages

| Type | Advantages | Disadvantages |
|---|---|---|
| Sequential, in general | Can remember, count and follow steps; can use the same gates again and again | Harder to design; needs flip-flops; timing must be right |
| Synchronous | Predictable; easy to test; ignores short glitches between pulses | Needs a clock; the clock uses power all the time; quick parts wait for slow ones |
| Asynchronous | No clock; quick response; can use less power when idle | Can be unstable; races and hazards; hard to test |

**Worked example.** Add two 8-bit numbers. A **parallel adder** (combinational) uses 8 full adders and gives the answer in one step. A **serial adder** (sequential) uses **1** full adder and one flip-flop for the carry, but needs **8** clock pulses. Sequential saves gates; combinational saves time.

### Where sequential circuits are used

| Circuit | In a computer | In daily life |
|---|---|---|
| Register | Holding numbers inside the CPU | Holding the digits of a phone number as you type |
| Counter | Program counter, timers | Digital clock, counting visitors at a gate |
| Shift register | Serial ports, multiply and divide by 2 | Moving message boards |
| State machine | Control unit | Traffic lights, lift, washing machine, vending machine |
| Clocked memory | SDRAM main memory | Phone memory |
| Latch (asynchronous) | Holding an address on a shared bus | Removing the bounce of a push button |
| Handshake (asynchronous) | Data between devices of different speeds | Printer that says "ready" before each page |

### Latch and flip-flop

A **latch** listens the whole time its control is on, like an open window. A **flip-flop** listens only at the clock's edge, like a camera shutter. The simplest latch is two NOR gates, each feeding the other.

| S | R | Next Q | Meaning |
|---|---|---|---|
| 0 | 0 | Q | Keep |
| 0 | 1 | 0 | Reset |
| 1 | 0 | 1 | Set |
| 1 | 1 | ? | Not allowed |

**Asked in:** [December 2023](../../previous-papers/2023.md?id=december-2023) Q5.

### Excitation tables and conversion

An ordinary table says "with this input, what happens?". An **excitation table** asks the reverse: "I want this change, so what input do I need?". X means either value.

| Q → next Q | S R | D | J K | T |
|---|---|---|---|---|
| 0 → 0 | 0 X | 0 | 0 X | 0 |
| 0 → 1 | 1 0 | 1 | 1 X | 1 |
| 1 → 0 | 0 1 | 0 | X 1 | 1 |
| 1 → 1 | X 0 | 1 | X 0 | 0 |

**Conversions:** JK becomes T by joining J = K = T. JK becomes D with J = D, K = D′. D becomes T with D = T ⊕ Q.

### Designing a sequential circuit

1. Draw the **state diagram**: circles are states, arrows are changes.
2. Write the **state table** and remove duplicate states.
3. Give each state a binary code. With s states you need ⌈log₂ s⌉ flip-flops.
4. Use the excitation table and K-maps to find the inputs.
5. Draw the circuit.

**Mealy machine:** the output depends on the state and the input. **Moore machine:** the output depends on the state only.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q40.

### Shift registers, worked

A register moves its bits one place per tick.

**Worked example.** A 4-bit register holds 1011. Shift right with 0 coming in: 0101, then 0010, then 0001, then 0000. After 4 ticks all four old bits have left.

| Type | In | Out |
|---|---|---|
| SISO | One by one | One by one |
| SIPO | One by one | All together |
| PISO | All together | One by one |
| PIPO | All together | All together |

SIPO and PISO change serial data to parallel and back, as in USB devices.

### Counters, worked

**Worked example.** A 3-bit counter goes 000, 001, 010, 011, 100, 101, 110, 111 and back to 000.

A **mod-n counter** has n states. Joining counters multiplies: mod-6 then mod-10 gives mod-60, as in a clock.

**Worked example.** Ripple counter with 4 flip-flops of 10 ns each: worst delay 40 ns, so the highest clock rate is 1/40 ns = 25 MHz. A synchronous counter waits for only one flip-flop and some gates.

**Ring counter (4 bits):** 1000, 0100, 0010, 0001. **Johnson counter (4 bits):** 0000, 1000, 1100, 1110, 1111, 0111, 0011, 0001: 8 states.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q7; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q53.

### Memory unit: address and data lines

Memory is a long row of numbered boxes. With k **address lines** you can name 2ᵏ boxes. The number of **data lines** is the bits in each box.

**Worked example.** A 1K × 8 memory: 1K = 2¹⁰, so 10 address lines and 8 data lines. It stores 8192 bits.

**Worked example.** To build 4K × 8 from 1K × 4 chips: (4 ÷ 1) × (8 ÷ 4) = **8 chips**. A 2-to-4 decoder chooses the row of chips.

**RAM** can be read and written. **ROM** is read only. **PROM** is written once, **EPROM** is erased by ultraviolet light, and **EEPROM / flash** is erased electrically (pen drives).

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q19, Q49; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q6.

### Designing a down counter with JK flip-flops

A 3-bit down counter goes 7, 6, 5, …, 0, 7. A bit flips when all lower bits are **0**.

| Flip-flop | J = K = |
|---|---|
| Q0 (lowest) | 1 |
| Q1 | Q0′ |
| Q2 | Q1′·Q0′ |

**Worked example.** From 100 (4): Q0 flips to 1; Q0 was 0, so Q1 flips to 1; both were 0, so Q2 flips to 0. The result is 011 (3). Correct.

For an **up** counter, use Q0 and Q1·Q0 without the bars.

**Two flip-flops where the first clocks the second** make a ripple counter. If both toggle on the falling edge, it counts 00, 01, 10, 11. If the second is clocked from Q′ of the first, it counts down.

**When does an RS flip-flop stay the same?** When S = R = 0.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q8; [July 2018](../../previous-papers/july-2018-paper-2.md) Q92, Q94.

### Set-up time, hold time and clock speed

**Set-up time:** the input must be steady before the clock edge. **Hold time:** and a little after it.

Smallest clock period = flip-flop delay + logic delay + set-up time.

**Worked example.** 5 ns + 12 ns + 3 ns = 20 ns, so at most 50 MHz.

**Metastability:** if the input changes too near the edge, the output may hang between 0 and 1 for a while.

### Joining counters

Counters in a row multiply: mod-5 followed by mod-8 has **40** states. The output frequency is the input ÷ 40.

**JK is called the universal flip-flop,** because it can be turned into SR, D and T.

**Combinational:** present input only. **Sequential:** present input and stored state.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q15; [June 2026](../../previous-papers/2026.md?id=june-2026) Q72.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Flip-flops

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

### Sequential design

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

### Registers and counters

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

### Memory unit

A memory of 2ᵏ words of n bits has k address lines and n data lines. **4K × 8** has 12 address lines and 8 data lines.

**Chips needed** = (words wanted ÷ words per chip) × (bits wanted ÷ bits per chip). For 64K × 16 from 16K × 8: 4 × 2 = **8** chips, with a 2 × 4 decoder.

| | SRAM | DRAM |
|---|---|---|
| Cell | About 6 transistors | 1 transistor + 1 capacitor |
| Refresh | No | Yes |
| Speed and cost | Fast, dear | Slower, cheap |
| Used for | Cache | Main memory |

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many flip-flops does a mod-12 Johnson counter need?
2. How many 1K × 4 chips build an 8K × 8 memory?
3. Which J and K move Q from 1 to 0?

<details>
<summary>Show answers</summary>

1. **6**. 2n = 12.
2. **16**. 8 × 2.
3. **K = 1**, J does not matter.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Latch and flip-flop.* Which are true?

- **A.** A latch follows its input while it is enabled
- **B.** An edge-triggered flip-flop changes only at the clock edge
- **C.** In an SR flip-flop, S = R = 1 is a normal way to toggle
- **D.** One flip-flop stores one bit

Options:

- (A) A, B and D only
- (B) B, C and D only
- (C) D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

S = R = 1 is forbidden in an SR flip-flop. JK turns this case into toggling.

</details>

**Q2.** *Ripple counter.* A ripple counter has 5 flip-flops, each with a delay of 12 ns. What is the longest delay until the count is right?

- (A) 60 ns
- (B) 24 ns
- (C) 32 ns
- (D) 12 ns

<details><summary>Show answer</summary>

**(A)** 60 ns

The change passes through all five, one after another: 5 × 12.

</details>

**Q3.** *Ring and Johnson.* With 6 flip-flops, a ring counter and a Johnson counter have how many states?

- (A) 6 and 64
- (B) 6 and 12
- (C) 64 and 12
- (D) 12 and 6

<details><summary>Show answer</summary>

**(B)** 6 and 12

Ring: n. Johnson (twisted ring): 2n.

</details>

**Q4.** *Excitation.* A JK flip-flop shall go from 0 to 1. What must J and K be? (X = any value)

- (A) J = 0, K = X
- (B) J = X, K = 0
- (C) J = 1, K = X
- (D) J = X, K = 1

<details><summary>Show answer</summary>

**(C)** J = 1, K = X

From 0, setting (1, 0) and toggling (1, 1) both give 1.

</details>

**Q5.** *Parts.* Which is the best description of a sequential circuit?

- (A) Logic gates with no feedback
- (B) Memory with no gates or inputs
- (C) A decoder followed by OR gates
- (D) Combinational logic with memory and feedback

<details><summary>Show answer</summary>

**(D)** Combinational logic with memory and feedback

The stored state goes back to the gates as an input. A decoder with OR gates is a ROM.

</details>

**Q6.** *Clock.* In a synchronous sequential circuit the state changes

- (A) only at a clock pulse
- (B) whenever an input changes
- (C) only when the power is turned on
- (D) whenever an output is read

<details><summary>Show answer</summary>

**(A)** only at a clock pulse

A shared clock decides the moment of change.

</details>

**Q7.** *Ripple.* Why is a ripple counter called asynchronous?

- (A) It has no flip-flops
- (B) It has no fixed counting order
- (C) Its flip-flops do not share one clock
- (D) It can count only up

<details><summary>Show answer</summary>

**(C)** Its flip-flops do not share one clock

The output of each flip-flop is the clock of the next one.

</details>

**Q8.** *Serial adder.* A serial adder adds two 16-bit numbers with one full adder and a carry flip-flop. How many clock pulses does it need for the 16 bits?

- (A) 1
- (B) 16
- (C) 17
- (D) 32

<details><summary>Show answer</summary>

**(B)** 16

It adds one pair of bits at each pulse. The last carry stays in the flip-flop.

</details>

**Q9.** *Mealy and Moore.* Which statement is correct?

- (A) In a Moore machine the output depends on the input only
- (B) A Mealy machine has no states
- (C) In a Mealy machine the output depends on the state only
- (D) In a Moore machine the output depends on the state only

<details><summary>Show answer</summary>

**(D)** In a Moore machine the output depends on the state only

In a Mealy machine the output depends on the state and the input.

</details>

## Past papers

8 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 40, 53 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 5 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 6 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 7 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 15, 19, 49 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q8: JK inputs of a 3-bit down counter.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q92: RS flip-flop: when is the state unchanged?
- Q94: Two JK flip-flops, the first one's output clocking the second.
