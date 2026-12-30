# K-maps and combinational circuits

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*Simplifying, then building adders, decoders and multiplexers*

**Exam weight:** 16 questions in 10 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

A **Karnaugh map (K-map)** is a truth table folded into a grid, so that neighbouring squares differ in only one letter. It helps you save gates without long algebra.

```mermaid
flowchart TD
  N0["Truth table"] --> N1
  N1["Fill the K-map"] --> N2
  N2["Circle groups of 1, 2, 4, 8"] --> N3
  N3["Drop letters that change"] --> N4
  N4["Write the short answer"]
```

- Circle neighbouring 1s in groups of 1, 2, 4, 8 or 16.
- The letter that changes inside a group drops out.
- The edges wrap around. Bigger groups give shorter answers.
- Columns run 00, 01, 11, 10 (**Gray code**), not 00, 01, 10, 11.
- Every 1 must be in at least one group, and may be used twice.

**Worked example.** F(A, B, C) = Σ(1, 3, 5, 6, 7).

| A \\ BC | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **0** | 0 | 1 | 1 | 0 |
| **1** | 0 | 1 | 1 | 1 |

1. The four 1s in columns 01 and 11 form one group. A changes and B changes, but C stays 1. The group gives **C**.
2. The 1 at A = 1, BC = 10 joins its neighbour at BC = 11. A and B stay 1, and C changes. The group gives **AB**.
3. F = **C + AB**.

Written out in full, F needs 9 gates (3 NOT, 5 AND, 1 OR). Now it needs 2. Try your own map in the [logic lab](https://khiruashish.github.io/net-prep-playbook/assets/logic-lab.html).

A **don't care (X)** is an input that never happens; treat it as 1 only when that makes a group bigger. A **prime implicant** is a group that cannot grow. It is **essential** if it covers a 1 that no other group covers.

**Combinational circuits** depend only on the inputs right now, like a calculator key.

| Circuit | What it does | Remember |
|---|---|---|
| Half adder | Adds 2 bits: S = A ⊕ B, C = A·B | 1 XOR and 1 AND |
| Full adder | Adds 3 bits, with a carry coming in | 2 half adders and 1 OR |
| Multiplexer (MUX) | Picks one of many inputs, like a TV channel selector | 2ⁿ inputs need n select lines |
| Demultiplexer | Sends one input to one of many outputs | The reverse of a MUX |
| Decoder | Turns a code into one active line | n inputs, up to 2ⁿ outputs |
| Encoder | Turns one active line into a code | 2ⁿ inputs, n outputs |
| Comparator | Says whether A is greater, equal or smaller | Equality uses XNOR |

**Exam tip.** On an n-variable map, a group of 2ᵏ ones gives a term with n − k letters.

**Quick check.** How many select lines does an 8-to-1 multiplexer need?

<details>
<summary>Show the answer</summary>

3, because 2³ = 8.

</details>

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q87; [December 2024](../../previous-papers/2024.md?id=december-2024) Q20.

### What is a combinational circuit?

A **combinational circuit** is a circuit of logic gates whose output depends **only on the inputs right now**. It has no memory, no clock and no path from the output back to the input.

![Majority circuit: three AND gates for AB, BC and CA joined by one OR gate](../../assets/diagrams/majority-circuit.svg)

*The three-judges circuit worked out below: AB + BC + CA.*

A calculator key is a good picture. Press 7 and it shows 7. It does not matter what you pressed yesterday.

```mermaid
flowchart TD
  I["n inputs"] --> G["Logic gates only"] --> O["m outputs"]
```

With n inputs there are 2ⁿ input rows, and each row always gives the same output. So one **truth table** describes the circuit fully.

**How to design one**

1. Count the inputs and the outputs.
2. Write the truth table.
3. Simplify each output with a K-map or algebra.
4. Draw the gates.

**Worked example.** Three judges vote. The lamp must light when at least two say yes. The rows with output 1 are 011, 101, 110 and 111. The K-map gives **AB + BC + CA**: three AND gates and one OR gate. This is the **majority circuit**, and it is also the carry of a full adder.

**Good points:** fast, simple to design and test, and no clock is needed.

**Weak points:** it cannot remember, count or do steps in order. Paths of different length can also give a short wrong output, called a **glitch** or **hazard**.

### Combinational and sequential circuits: the difference

| Point | Combinational | Sequential |
|---|---|---|
| Output depends on | Present input only | Present input and stored state |
| Memory | No | Yes: latches or flip-flops |
| Feedback | No | Yes |
| Clock | Not needed | Needed if synchronous |
| Described by | Truth table, Boolean expression | State table, state diagram |
| Same input again | Always the same output | The output can be different |
| Design | Easier | Harder, because of state and timing |
| Speed | Only gate delay | Gate delay and flip-flop delay, or the clock |
| Building blocks | Logic gates | Logic gates and flip-flops |
| Examples | Adder, decoder, multiplexer | Register, counter, shift register |
| Everyday picture | A door bell | A lift that knows its floor |

**One question to decide:** can the same input give two different outputs at two different times? If yes, the circuit is sequential.

Most real machines use both. In a CPU, registers (sequential) hold the numbers, the ALU (combinational) adds them, and another register stores the answer. Read about the other kind in [Flip-flops and sequential circuits](03-flip-flops-and-sequential-circuits.md?id=what-is-a-sequential-circuit).

### Where combinational circuits are used

| Circuit | In a computer | In daily life |
|---|---|---|
| Adder, subtractor | ALU, address calculation | Calculator |
| Comparator | Testing A = B or A > B for a branch | Checking a typed code against a set code |
| Decoder | Choosing one memory chip, reading the opcode | Lighting the right parts of a 7-segment digit |
| Encoder | Turning a key or an interrupt line into a number | Keypad |
| Multiplexer | Choosing which register goes to the ALU or bus | Choosing one of many cameras or sensors |
| Demultiplexer | Sending data to one of many places | Sending one signal to a chosen speaker |
| Parity generator | Finding a single-bit error in data | Checking data on a serial line |
| XOR gate | Adding bits, comparing bits | A stair light with two switches |

**Exam trap.** A **ROM** is built as a decoder followed by OR gates, so digital logic books treat it as a combinational circuit: the same address always gives the same word. A **RAM** cell stores a changing bit, so RAM is sequential.

### A four-variable map, worked

F(A, B, C, D) = Σ(0, 2, 5, 7, 8, 10, 13, 15).

![K-map with two groups: the middle four ones give BD, and the four corners give B′D′](../../assets/diagrams/k-map-groups.svg)

*The corners are one group, because the edges wrap around.*

| AB \\ CD | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| **00** | 1 | 0 | 0 | 1 |
| **01** | 0 | 1 | 1 | 0 |
| **11** | 0 | 1 | 1 | 0 |
| **10** | 1 | 0 | 0 | 1 |

The middle four 1s share B = 1 and D = 1: the term **BD**. The four corners are neighbours too, because the edges wrap. They share B = 0 and D = 0: the term **B′D′**. So F = BD + B′D′, which is B XNOR D.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q42; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q6; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q7; [June 2026](../../previous-papers/2026.md?id=june-2026) Q55.

### Don't-care conditions

A digit 0 to 9 needs 4 bits, but 4 bits can also make 10 to 15. Those six never happen, so mark them X.

**Worked example.** F is 1 for digits 8 and 9, with don't cares 10 to 15. Without them F = AB′C′. Using the X squares we get a group of 8 and F = **A**. One wire is enough.

### Reading a map with don't cares, worked

**Worked example.** F(A, B, C, D) = Σ(0, 1, 4, 5, 10, 11) with don't cares (14, 15).

1. 0, 1, 4, 5 have A = 0 and C = 0: the term **A′C′**.
2. 10, 11 with the X squares 14, 15 have A = 1 and C = 1: the term **AC**.
3. F = A′C′ + AC = A XNOR C.

Without the don't cares the second term would be AB′C, which needs one more letter.

**Circuit from a formula:** three OR gates feeding one AND gate is a **product of sums**, (A + B)(C + D)(E + F). Three ANDs feeding an OR is a sum of products.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q6, Q10; [July 2018](../../previous-papers/july-2018-paper-2.md) Q99.

### Product of sums from a map

Group the **0s** instead of the 1s. A letter that is 0 across the group is written plain, and a letter that is 1 is written with a bar. In the four-variable map, F = Σ(0, 2, 5, 7, 8, 10, 13, 15), the zeros form two groups of four. Where B = 0 and D = 1 we get (B + D′). Where B = 1 and D = 0 we get (B′ + D). So F = (B + D′)(B′ + D).

### Quine-McCluskey method

Maps are hard beyond 5 letters. This **tabular method** does the same with lists and suits a computer.

```mermaid
flowchart TD
  N0["List minterms by number of 1s"] --> N1
  N1["Join pairs that differ in one bit"] --> N2
  N2["Repeat until no pair joins"] --> N3
  N3["Prime implicants"] --> N4
  N4["Choose the essential ones"]
```

1. Write the minterms in binary and group them by their number of 1s.
2. Join pairs that differ in one place, and write a dash there: 0101 and 0111 give 01-1.
3. Repeat until nothing joins. What remains are the **prime implicants**.
4. Choose the fewest that cover every minterm.

### Half adder and full adder

![Half adder: an XOR gate gives the sum, an AND gate gives the carry](../../assets/diagrams/half-adder.svg)

*Half adder.*

![Full adder built from two XOR gates, two AND gates and one OR gate](../../assets/diagrams/full-adder.svg)

*Full adder: two half adders and an OR gate.*

| A | B | Sum | Carry |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

The last row is 1 + 1 = 10 in binary: write 0, carry 1. Sum is XOR and Carry is AND. A **full adder** adds the incoming carry too: S = A ⊕ B ⊕ C, carry out = AB + C(A ⊕ B).

Join 4 full adders in a row to add 4-bit numbers. This **ripple-carry adder** is slow because each stage waits for the one before. A **carry look-ahead adder** works out the carries together.

A **subtractor** uses the same adder: A − B = A + B′ + 1.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q38.

### Half subtractor and full subtractor

A **half subtractor** finds A − B for two bits. It gives a difference D and a **borrow**.

![Half subtractor: an XOR gate gives D, a NOT and an AND gate give the borrow](../../assets/diagrams/half-subtractor.svg)

*Half subtractor: the half adder with one extra NOT gate.*

![4-bit adder-subtractor: four full adders, with an XOR gate on each B input and a control line M](../../assets/diagrams/adder-subtractor.svg)

*M = 0 adds and M = 1 subtracts. FA is a full adder.*

| A | B | D | Borrow |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

- D = A ⊕ B, the same as the sum of a half adder.
- Borrow = A′B. A half adder has AB here, so the only extra part is a NOT gate.

A **full subtractor** also takes the borrow from the column before, called Z:

- D = A ⊕ B ⊕ Z
- Next borrow = A′B + A′Z + BZ

**One circuit for both jobs.** Computers rarely build a separate subtractor. They pass each bit of B through an XOR gate with a control line M, and also send M into the first carry. M = 0 gives A + B. M = 1 gives A + B′ + 1, which is A − B in 2's complement.

### BCD adder

In **BCD**, each decimal digit has its own 4 bits, so only 0000 to 1001 are allowed. A normal 4-bit adder can give 1010 or more, which is not a BCD digit. The cure is to **add 6 (0110)** when the sum is more than 9.

![BCD adder: a 4-bit adder, a check for more than 9, and a second 4-bit adder that adds 6](../../assets/diagrams/bcd-adder.svg)

**Worked example.** 7 + 5: 0111 + 0101 = 1100, which is 12 and too big. Add 0110: 1100 + 0110 = 1 0010. Read it as 1 and 2, so the answer is **12**.

The test for "more than 9" is C = K + Z₈Z₄ + Z₈Z₂, where K is the carry and Z₈, Z₄, Z₂ are sum bits. One BCD digit needs two 4-bit adders and a few gates.

### Decoder and multiplexer, worked

A **2-to-4 decoder** has 2 inputs and 4 outputs. For input 10 only output number 2 lights. Each output is one minterm, so a decoder with an OR gate can build any function.

![2-to-4 decoder: two NOT gates and four AND gates, one for each input pair](../../assets/diagrams/decoder-2-to-4.svg)

*Exactly one output is 1 for each input pair.*

**Worked example.** Build F(A, B) = Σ(1, 2) with a 2-to-4 decoder: OR outputs 1 and 2. This is XOR.

**Worked example.** An 8-to-1 multiplexer from 2-to-1 ones needs 4 + 2 + 1 = **7**.

**Other blocks:** a **priority encoder** reports the most important active input. A **code converter** changes binary to Gray or BCD to seven-segment (the digits on a calculator). A **parity generator** uses XOR gates.

### Multiplexer: what it is and how it works

A **multiplexer (MUX)** has many data inputs and **one** output. The **selection lines** decide which input goes to the output. Another name is **data selector**.

A TV remote is a good picture: many channels come in, you press a number, and one channel is on the screen.

![A 4-to-1 multiplexer as a switch: with S1 S0 = 10 the switch joins input I2 to the output Y](../../assets/diagrams/mux-as-switch.svg)

**Three kinds of lines**

| Line | How many | Job |
|---|---|---|
| Data inputs I₀, I₁, … | 2ⁿ | The signals to choose from |
| Selection lines S₀, S₁, … | n | The number of the chosen input, in binary |
| Output Y | 1 | A copy of the chosen input |

Many chips also have an **enable** (strobe) input. If it is off, the output does not follow any input.

**Rule:** a MUX with 2ⁿ inputs needs **n** selection lines. So 16 inputs need 4 lines, because 2⁴ = 16.

### Multiplexer sizes: inputs, selection lines and output

| MUX | Data inputs | Selection lines | Example chip |
|---|---|---|---|
| 2‑to‑1 | 2 | 1 | 74157 |
| 4‑to‑1 | 4 | 2 | 74153 |
| 8‑to‑1 | 8 | 3 | 74151 |
| 16‑to‑1 | 16 | 4 | 74150 |
| 32‑to‑1 | 32 | 5 | Built from smaller ones |

Every size has **one** output. Inside, there is one AND gate for each data input, and one OR gate. The 74157 holds four multiplexers in one chip, and the 74153 holds two.

**2-to-1 multiplexer.** Y = S′·I₀ + S·I₁

![2-to-1 multiplexer: a NOT gate, two AND gates and an OR gate, giving Y = S′I0 + S I1](../../assets/diagrams/mux-2-to-1.svg)

| S | Y |
|---|---|
| 0 | I₀ |
| 1 | I₁ |

**4-to-1 multiplexer.** Y = S₁′S₀′·I₀ + S₁′S₀·I₁ + S₁S₀′·I₂ + S₁S₀·I₃

| S₁ | S₀ | Y |
|---|---|---|
| 0 | 0 | I₀ |
| 0 | 1 | I₁ |
| 1 | 0 | I₂ |
| 1 | 1 | I₃ |

Its gates are drawn in [the comparison below](02-k-maps-and-combinational-circuits.md?id=demultiplexer-decoder-and-multiplexer-in-one-line-each). Each AND gate is opened by one pattern of the selection lines, and the OR gate joins them.

**Worked example.** I₀ I₁ I₂ I₃ = 1 0 0 1 and S₁ S₀ = 1 1. The number is 3, so Y = I₃ = **1**. With S₁ S₀ = 0 1, Y = I₁ = **0**.

### Building a large multiplexer from small ones

Small ones choose first, and another one chooses among the winners, like a knockout tournament.

![8-to-1 multiplexer built from two 4-to-1 multiplexers and one 2-to-1 multiplexer](../../assets/diagrams/mux-8-from-4.svg)

**Worked example.** I₆ is wanted. 6 = 110, so S₂ = 1 picks the lower half, and S₁ S₀ = 10 picks its third input, which is I₆.

| Build | From | How many |
|---|---|---|
| 4-to-1 | 2-to-1 | 2 + 1 = 3 |
| 8-to-1 | 2-to-1 | 4 + 2 + 1 = 7 |
| 16-to-1 | 2-to-1 | 8 + 4 + 2 + 1 = 15 |
| 16-to-1 | 4-to-1 | 4 + 1 = 5 |
| 64-to-1 | 8-to-1 | 8 + 1 = 9 |

**Rule.** A 2ⁿ-to-1 MUX needs **2ⁿ − 1** of the 2-to-1 size.

**A 2-to-1 MUX is universal,** if 0 and 1 are also available:

- NOT: I₀ = 1, I₁ = 0, S = A
- AND: I₀ = 0, I₁ = B, S = A
- OR: I₀ = B, I₁ = 1, S = A

### Multiplexer: advantages, disadvantages and uses

| Advantages | Disadvantages |
|---|---|
| Many signals share one line, so there are fewer wires | Only one input can pass at a time |
| Lower cost and less space | Adds a small delay |
| Can make any logic function, so fewer kinds of chips are needed | Needs extra selection lines and control |
| Easy to join into larger ones | If it fails, all its signals are lost |

**Uses in a computer**

- **Common bus:** chooses which register sends its data. For k registers of n bits you need **n** multiplexers of size k-to-1.
- **ALU input:** chooses between a register and a number in the instruction.
- **DRAM address pins:** row and column addresses use the same pins in turn.
- **Parallel to serial:** a counter on the selection lines sends I₀, I₁, I₂, … one after another.

**Uses in daily life:** security cameras on one screen, telephone lines, and sensors that share one ADC.

**With a demultiplexer** at the other end, one line can carry many signals in turn. This is **time-division multiplexing**.

![A multiplexer sends four signals in turn over one line, and a demultiplexer separates them again](../../assets/diagrams/mux-demux-link.svg)

| Point | Multiplexer | Demultiplexer |
|---|---|---|
| Direction | Many to one | One to many |
| Also called | Data selector | Data distributor |
| Data inputs | 2ⁿ | 1 |
| Outputs | 1 | 2ⁿ |
| Selection lines | n | n |
| Place | At the sender | At the receiver |

**Exam trap.** An **encoder** also has 2ⁿ inputs, but it has n outputs and no selection lines. It gives the **number** of the active input. A multiplexer gives the **data** on the chosen input.

### Selection lines from a number

To send input number k of a multiplexer to the output, write k in binary on the select lines, highest bit first.

**Worked example.** A 32-to-1 MUX has 5 lines. For input 19: 10011.

**Steps of a K-map:** draw the map → fill in the truth table → circle the largest groups → write the expression.

**Two variables** give 4 minterms; n variables give 2ⁿ.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q46; [June 2026](../../previous-papers/2026.md?id=june-2026) Q68, Q69, Q72.

### Making any function with a multiplexer

A multiplexer can replace a whole group of gates. For 3 letters, use a **4-to-1** multiplexer: put A and B on the selection lines, and give each data input 0, 1, C or C′.

![F = Σ(1, 2, 6, 7) made with a 4-to-1 multiplexer: inputs C, C′, 0 and 1, selection lines A and B](../../assets/diagrams/mux-function.svg)

**Worked example.** F(A, B, C) = Σ(1, 2, 6, 7)

| A B | Rows | F when C = 0, 1 | Data input |
|---|---|---|---|
| 0 0 | 0, 1 | 0, 1 | I₀ = C |
| 0 1 | 2, 3 | 1, 0 | I₁ = C′ |
| 1 0 | 4, 5 | 0, 0 | I₂ = 0 |
| 1 1 | 6, 7 | 1, 1 | I₃ = 1 |

**Rule.** A function of n letters needs a multiplexer with n − 1 selection lines, plus perhaps one NOT gate.

### Demultiplexer, decoder and multiplexer in one line each

![4-to-1 multiplexer: four 3-input AND gates, two NOT gates and one OR gate](../../assets/diagrams/mux-4-to-1.svg)

*S1 and S0 open one AND gate, so only one input reaches Y.*

| Circuit | Inputs | Outputs |
|---|---|---|
| Decoder | n | 2ⁿ |
| Encoder | 2ⁿ | n |
| Multiplexer | 2ⁿ data and n select | 1 |
| Demultiplexer | 1 data and n select | 2ⁿ |

A decoder with an **enable** input works as a demultiplexer: send the data to the enable.

**ROM as logic:** a ROM with n address lines and m outputs can store any m functions of n inputs. **PLA:** AND and OR parts both programmable. **PAL:** only the AND part.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q93; [September 2022](../../previous-papers/2022.md?id=september-2022) Q7.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Two kinds of circuit

| | Combinational | Sequential |
|---|---|---|
| Output depends on | Present input only | Present input **and** stored state |
| Memory | No | Yes |
| Example | Adder, multiplexer | Counter, register |

### Combinational blocks

#### Adders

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

#### Decoder, encoder, multiplexer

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

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many full adders and half adders are needed at least to add two 4-bit numbers with no carry-in?

<details>
<summary>Show answers</summary>

1. **3 full adders and 1 half adder**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Full adder.* In a full adder the inputs are 1, 1 and 1. What are sum and carry?

- (A) 1 and 1
- (B) 0 and 0
- (C) 0 and 1
- (D) 1 and 0

<details><summary>Show answer</summary>

**(A)** 1 and 1

1 + 1 + 1 = 3 = 11 in binary.

</details>

**Q2.** *Circuits.* Match each circuit with its job.

| | List I | | List II |
|---|---|---|---|
| **A** | Multiplexer | **I** | n inputs switch on one of 2ⁿ outputs |
| **B** | Demultiplexer | **II** | Gives the number of the active input |
| **C** | Decoder | **III** | One of many inputs goes to one output |
| **D** | Encoder | **IV** | One input goes to one of many outputs |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-II, B-IV, C-I, D-III
- (C) A-II, B-IV, C-III, D-I
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

A priority encoder decides when several inputs are active.

</details>

**Q3.** *Group size.* In a K-map with 4 variables, a group of 8 ones gives a term with

- (A) 3 letters
- (B) 2 letters
- (C) 1 letter
- (D) 4 letters

<details><summary>Show answer</summary>

**(C)** 1 letter

Each doubling of the group removes one letter: 4 − 3 = 1.

</details>

**Q4.** *Decoder size.* How many 3-to-8 decoders are needed to build a 6-to-64 decoder out of 3-to-8 decoders only?

- (A) 16
- (B) 9
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(B)** 9

8 for the outputs and 1 to choose among them.

</details>

**Q5.** *Definition.* The output of a combinational circuit depends on

- (A) the present inputs and the clock
- (B) the present inputs only
- (C) the present state only
- (D) the past outputs only

<details><summary>Show answer</summary>

**(B)** the present inputs only

No memory means that the past cannot matter.

</details>

**Q6.** *Odd one out.* Which of these is **not** a combinational circuit?

- (A) Full adder
- (B) Priority encoder
- (C) Magnitude comparator
- (D) Ring counter

<details><summary>Show answer</summary>

**(D)** Ring counter

A counter must remember its present number, so it is sequential.

</details>

**Q7.** *Majority.* A circuit has inputs A, B and C. Its output is 1 when at least two inputs are 1. The simplest sum of products is

- (A) AB + BC + CA
- (B) A + B + C
- (C) ABC
- (D) A ⊕ B ⊕ C

<details><summary>Show answer</summary>

**(A)** AB + BC + CA

Each pair of 1s gives one term. The XOR of all three is the sum of a full adder, and this one is its carry.

</details>

**Q8.** *Truth table.* A combinational circuit has 5 inputs and 3 outputs. How many rows does its truth table have?

- (A) 8
- (B) 15
- (C) 32
- (D) 256

<details><summary>Show answer</summary>

**(C)** 32

Rows depend on the inputs only: 2⁵ = 32.

</details>

**Q9.** *Same input.* A circuit gets the input 1 twice. The output is 0 the first time and 1 the second time. No part is faulty and the output is read after it settles. The circuit is

- (A) a decoder
- (B) a sequential circuit
- (C) a multiplexer
- (D) a half adder

<details><summary>Show answer</summary>

**(B)** a sequential circuit

The same input gave two different outputs, so the circuit remembers something.

</details>

**Q10.** *Subtractor.* What is the borrow output of a half subtractor that finds A − B?

- (A) AB
- (B) A′B
- (C) AB′
- (D) A ⊕ B

<details><summary>Show answer</summary>

**(B)** A′B

You borrow only when A = 0 and B = 1.

</details>

**Q11.** *BCD.* In a BCD adder, two digits give the sum 1101. What must the circuit do next?

- (A) Subtract 0110
- (B) Add 1010
- (C) Add 0110
- (D) Nothing

<details><summary>Show answer</summary>

**(C)** Add 0110

1101 is 13, which is more than 9. 1101 + 0110 = 1 0011, read as 13.

</details>

**Q12.** *Multiplexer.* F(A, B, C) = Σ(1, 2, 6, 7) is built with a 4-to-1 multiplexer. A and B are the selection lines. What goes to the input I₁ (A = 0, B = 1)?

- (A) C′
- (B) C
- (C) 0
- (D) 1

<details><summary>Show answer</summary>

**(A)** C′

Rows 2 and 3 have A B = 0 1. F is 1 at row 2 (C = 0) and 0 at row 3, so the input is C′.

</details>

**Q13.** *Selection lines.* How many selection lines does a 32-to-1 multiplexer need?

- (A) 4
- (B) 16
- (C) 5
- (D) 32

<details><summary>Show answer</summary>

**(C)** 5

2⁵ = 32.

</details>

**Q14.** *Reading a multiplexer.* In a 4-to-1 multiplexer I₀ I₁ I₂ I₃ = 0 1 1 0 and S₁ S₀ = 1 0. What is Y?

- (A) 1
- (B) 0
- (C) It keeps the old value
- (D) It depends on the clock

<details><summary>Show answer</summary>

**(A)** 1

10 is 2 in binary, so Y = I₂ = 1. A multiplexer has no memory and no clock.

</details>

**Q15.** *Building.* How many 2-to-1 multiplexers are needed to build a 16-to-1 multiplexer?

- (A) 8
- (B) 14
- (C) 16
- (D) 15

<details><summary>Show answer</summary>

**(D)** 15

8 + 4 + 2 + 1 = 15, which is 2⁴ − 1.

</details>

**Q16.** *MUX as a gate.* In a 2-to-1 multiplexer I₀ = 0, I₁ = B and S = A. What is Y?

- (A) A + B
- (B) A·B
- (C) A′
- (D) A ⊕ B

<details><summary>Show answer</summary>

**(B)** A·B

If A = 0, Y = 0. If A = 1, Y = B. That is AND.

</details>

**Q17.** *Common bus.* A common bus joins 8 registers of 16 bits with multiplexers. What is needed?

- (A) 8 multiplexers of size 16-to-1
- (B) 16 multiplexers of size 16-to-1
- (C) 16 multiplexers of size 8-to-1
- (D) 8 multiplexers of size 8-to-1

<details><summary>Show answer</summary>

**(C)** 16 multiplexers of size 8-to-1

One multiplexer for each bit line (16), and each one chooses among 8 registers.

</details>

## Past papers

12 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 55, 68, 69, 72 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 20 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 38, 46 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 7 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 6 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 7 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 87 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 42 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q6: Simplify a four-variable K-map.
- Q10: Three OR gates feeding an AND gate.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q93: Match decoder, multiplexer and demultiplexer.
- Q99: K-map: Σ(0, 1, 2, 8, 9, 12, 13), d(10, 11, 14, 15).
