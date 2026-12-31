# Paper 2, Unit 2 questions: Computer System Architecture

[All question pages](README.md)

162 original practice questions, topic by topic in syllabus order. They are not previous-year questions. Then take the [25-question unit test](../paper-2/02-computer-system-architecture.md?id=unit-test).

## 1. Logic gates and Boolean algebra

[Read this topic](../paper-2/unit-02/01-logic-gates-and-boolean-algebra.md) before you try questions 1 to 22.

**Q1.** *Gates.* Match each gate with its rule.

| | List I | | List II |
|---|---|---|---|
| **A** | AND | **I** | 1 if the two inputs differ |
| **B** | OR | **II** | 1 if the two inputs are equal |
| **C** | XOR | **III** | 1 only if all inputs are 1 |
| **D** | XNOR | **IV** | 0 only if all inputs are 0 |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-I, D-II

NAND and NOR are the opposites of AND and OR.

</details>

**Q2.** *De Morgan.* (A + B′)′ is equal to

- (A) A′ + B
- (B) A′B
- (C) A′B′
- (D) AB′

<details><summary>Show answer</summary>

**(B)** A′B

Break the bar, change + into ·, and each letter changes: A′ · B.

</details>

**Q3.** *Simplify.* AB + AB′ + A′B simplifies to

- (A) A
- (B) A′ + B′
- (C) A + B
- (D) AB

<details><summary>Show answer</summary>

**(C)** A + B

AB + AB′ = A. Then A + A′B = A + B.

</details>

**Q4.** *XOR facts.* Which are true?

- **A.** A ⊕ 0 = A
- **B.** A ⊕ A = 0
- **C.** A ⊕ 1 = A′
- **D.** A ⊕ B = A + B

Options:

- (A) B, C and D only
- (B) A, B and D only
- (C) All of them
- (D) A, B and C only

<details><summary>Show answer</summary>

**(D)** A, B and C only

When both are 1, XOR gives 0 and OR gives 1.

</details>

**Q5.** *Pins.* A 16-pin DIP chip is seen from above with the notch at the top. Where is pin 9?

- (A) Top left
- (B) Bottom right
- (C) Top right
- (D) Bottom left

<details><summary>Show answer</summary>

**(B)** Bottom right

Pins 1 to 8 go down the left side. Pin 9 is opposite pin 8 at the bottom, and the count goes up to 16.

</details>

**Q6.** *Microcontroller.* What does a microcontroller have on its chip that a plain microprocessor does not?

- (A) An ALU
- (B) A program counter
- (C) A control unit
- (D) RAM, ROM and I/O ports

<details><summary>Show answer</summary>

**(D)** RAM, ROM and I/O ports

Both have a CPU. The microcontroller adds memory and ports, so it is a small computer.

</details>

**Q7.** *Diode.* Which part lets current pass in one direction only?

- (A) Diode
- (B) Resistor
- (C) Capacitor
- (D) Crystal

<details><summary>Show answer</summary>

**(A)** Diode

That is why diodes change AC to DC.

</details>

**Q8.** *Match.* Which pair is correct?

- (A) Oscillator: makes a weak signal larger
- (B) Amplifier: counts pulses
- (C) Oscillator: makes clock pulses
- (D) Counter: changes analog to digital

<details><summary>Show answer</summary>

**(C)** Oscillator: makes clock pulses

An amplifier makes signals larger, a counter counts, and an ADC changes analog to digital.

</details>

**Q9.** *DRAM.* Why must DRAM be refreshed?

- (A) Its transistors are too slow
- (B) The charge in its capacitors leaks away
- (C) It is made of flip-flops
- (D) It has only 8 pins

<details><summary>Show answer</summary>

**(B)** The charge in its capacitors leaks away

Each bit is a charge on a tiny capacitor. SRAM uses flip-flops and needs no refresh.

</details>

**Q10.** *Making a chip.* Put these in order: fabrication, logic design, specification, packaging and testing.

- (A) Logic design, specification, fabrication, packaging and testing
- (B) Specification, fabrication, logic design, packaging and testing
- (C) Specification, packaging and testing, logic design, fabrication
- (D) Specification, logic design, fabrication, packaging and testing

<details><summary>Show answer</summary>

**(D)** Specification, logic design, fabrication, packaging and testing

First decide what it must do, then design it, make it, and pack and test it.

</details>

**Q11.** *Linear IC.* Which of these is a linear integrated circuit?

- (A) 7400 NAND chip
- (B) RAM chip
- (C) 8085
- (D) 741 op-amp

<details><summary>Show answer</summary>

**(D)** 741 op-amp

Its output is proportional to its input inside its limits. The other three are digital.

</details>

**Q12.** *Op-amp gain.* An inverting amplifier has Rf = 50 kΩ and Rin = 10 kΩ. The input is 0.3 V. What is the output?

- (A) +1.5 V
- (B) −1.5 V
- (C) −6 V
- (D) +1.8 V

<details><summary>Show answer</summary>

**(B)** −1.5 V

Gain = −50 ÷ 10 = −5, and −5 × 0.3 = −1.5 V.

</details>

**Q13.** *Mounting.* Which is an advantage of surface-mount parts over through-hole parts?

- (A) Easier to solder by hand
- (B) Stronger under force
- (C) Smaller, with no drilled holes
- (D) Fit a breadboard directly

<details><summary>Show answer</summary>

**(C)** Smaller, with no drilled holes

The other three are good points of through-hole parts.

</details>

**Q14.** *Noise.* Why do digital chips suffer less from noise than analog chips?

- (A) A small change does not turn a 0 into a 1
- (B) They use no transistors
- (C) They have no power supply
- (D) Their signals can take any value

<details><summary>Show answer</summary>

**(A)** A small change does not turn a 0 into a 1

Only two levels are used, so a small disturbance is ignored.

</details>

**Q15.** *Buffer.* Which statement about a buffer is **wrong**?

- (A) Its output is equal to its input
- (B) It can feed more gate inputs than a normal gate
- (C) Its symbol has a small circle at the output
- (D) Two NOT gates in a row do the same logic

<details><summary>Show answer</summary>

**(C)** Its symbol has a small circle at the output

The circle means NOT. A triangle with a circle is an inverter; a buffer has no circle.

</details>

**Q16.** *Waves.* In five equal steps A = 0 1 0 1 1, B = 0 0 1 1 0 and the output is Y = 1 0 0 1 0. Which gate is it?

- (A) XOR
- (B) XNOR
- (C) NOR
- (D) NAND

<details><summary>Show answer</summary>

**(B)** XNOR

Y is 1 in steps 1 and 4, where A and B are equal. NOR would give 0 in step 4.

</details>

**Q17.** *Circuit.* Inputs A and B go through one NOT gate each, and the two results enter a NAND gate. The output is

- (A) AB
- (B) A + B
- (C) (A + B)′
- (D) A ⊕ B

<details><summary>Show answer</summary>

**(B)** A + B

(A′·B′)′ = A + B by De Morgan.

</details>

**Q18.** *Independent letter.* F = XY + X′Z + XY′ + YZ does not depend on

- (A) X
- (B) Y
- (C) Z
- (D) It depends on all three

<details><summary>Show answer</summary>

**(B)** Y

XY + XY′ = X. X + X′Z = X + Z, and Z swallows YZ. So F = X + Z.

</details>

**Q19.** *Hexadecimal XOR.* 9C3 ⊕ F0A in hexadecimal is

- (A) 6C9
- (B) 18CD
- (C) 9CB
- (D) 6CB

<details><summary>Show answer</summary>

**(A)** 6C9

9 ⊕ F = 6, C ⊕ 0 = C, and 3 ⊕ A = 0011 ⊕ 1010 = 1001 = 9. There is no carry, so 18CD (the ordinary sum) is wrong.

</details>

**Q20.** *Number of functions.* How many different Boolean functions of 2 inputs exist?

- (A) 4
- (B) 8
- (C) 16
- (D) 32

<details><summary>Show answer</summary>

**(C)** 16

2 inputs give 4 rows. Each row can be 0 or 1, so there are 2⁴ = 16.

</details>

**Q21.** *Applications.* A bank locker opens only when the customer’s key **and** the bank’s key are both used, and it stays shut when a holiday lock H is 1. With keys C and B, the rule is

- (A) C + B + H
- (B) C·B·H
- (C) C·B·H′
- (D) (C + B)·H′

<details><summary>Show answer</summary>

**(C)** C·B·H′

Both keys are needed, so C AND B. The holiday lock must be 0, so H goes through a NOT gate.

</details>

**Q22.** *Masking.* A program must flip bits 7 to 4 of an 8-bit word and leave the others unchanged. Which operation does it?

- (A) AND with 1111 0000
- (B) OR with 1111 0000
- (C) XOR with 0000 1111
- (D) XOR with 1111 0000

<details><summary>Show answer</summary>

**(D)** XOR with 1111 0000

XOR with 1 flips a bit and XOR with 0 leaves it. The 1s must stand where bits should flip.

</details>

## 2. K-maps and combinational circuits

[Read this topic](../paper-2/unit-02/02-k-maps-and-combinational-circuits.md) before you try questions 23 to 49.

**Q23.** *Full adder.* In a full adder the inputs are 1, 1 and 1. What are sum and carry?

- (A) 1 and 1
- (B) 0 and 0
- (C) 0 and 1
- (D) 1 and 0

<details><summary>Show answer</summary>

**(A)** 1 and 1

1 + 1 + 1 = 3 = 11 in binary.

</details>

**Q24.** *Circuits.* Match each circuit with its job.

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

**Q25.** *Group size.* In a K-map with 4 variables, a group of 8 ones gives a term with

- (A) 3 letters
- (B) 2 letters
- (C) 1 letter
- (D) 4 letters

<details><summary>Show answer</summary>

**(C)** 1 letter

Each doubling of the group removes one letter: 4 − 3 = 1.

</details>

**Q26.** *Decoder size.* How many 3-to-8 decoders are needed to build a 6-to-64 decoder out of 3-to-8 decoders only?

- (A) 16
- (B) 9
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(B)** 9

8 for the outputs and 1 to choose among them.

</details>

**Q27.** *Definition.* The output of a combinational circuit depends on

- (A) the present inputs and the clock
- (B) the present inputs only
- (C) the present state only
- (D) the past outputs only

<details><summary>Show answer</summary>

**(B)** the present inputs only

No memory means that the past cannot matter.

</details>

**Q28.** *Odd one out.* Which of these is **not** a combinational circuit?

- (A) Full adder
- (B) Priority encoder
- (C) Magnitude comparator
- (D) Ring counter

<details><summary>Show answer</summary>

**(D)** Ring counter

A counter must remember its present number, so it is sequential.

</details>

**Q29.** *Majority.* A circuit has inputs A, B and C. Its output is 1 when at least two inputs are 1. The simplest sum of products is

- (A) AB + BC + CA
- (B) A + B + C
- (C) ABC
- (D) A ⊕ B ⊕ C

<details><summary>Show answer</summary>

**(A)** AB + BC + CA

Each pair of 1s gives one term. The XOR of all three is the sum of a full adder, and this one is its carry.

</details>

**Q30.** *Truth table.* A combinational circuit has 5 inputs and 3 outputs. How many rows does its truth table have?

- (A) 8
- (B) 15
- (C) 32
- (D) 256

<details><summary>Show answer</summary>

**(C)** 32

Rows depend on the inputs only: 2⁵ = 32.

</details>

**Q31.** *Same input.* A circuit gets the input 1 twice. The output is 0 the first time and 1 the second time. No part is faulty and the output is read after it settles. The circuit is

- (A) a decoder
- (B) a sequential circuit
- (C) a multiplexer
- (D) a half adder

<details><summary>Show answer</summary>

**(B)** a sequential circuit

The same input gave two different outputs, so the circuit remembers something.

</details>

**Q32.** *Subtractor.* What is the borrow output of a half subtractor that finds A − B?

- (A) AB
- (B) A′B
- (C) AB′
- (D) A ⊕ B

<details><summary>Show answer</summary>

**(B)** A′B

You borrow only when A = 0 and B = 1.

</details>

**Q33.** *BCD.* In a BCD adder, two digits give the sum 1101. What must the circuit do next?

- (A) Subtract 0110
- (B) Add 1010
- (C) Add 0110
- (D) Nothing

<details><summary>Show answer</summary>

**(C)** Add 0110

1101 is 13, which is more than 9. 1101 + 0110 = 1 0011, read as 13.

</details>

**Q34.** *Multiplexer.* F(A, B, C) = Σ(1, 2, 6, 7) is built with a 4-to-1 multiplexer. A and B are the selection lines. What goes to the input I₁ (A = 0, B = 1)?

- (A) C′
- (B) C
- (C) 0
- (D) 1

<details><summary>Show answer</summary>

**(A)** C′

Rows 2 and 3 have A B = 0 1. F is 1 at row 2 (C = 0) and 0 at row 3, so the input is C′.

</details>

**Q35.** *Selection lines.* How many selection lines does a 32-to-1 multiplexer need?

- (A) 4
- (B) 16
- (C) 5
- (D) 32

<details><summary>Show answer</summary>

**(C)** 5

2⁵ = 32.

</details>

**Q36.** *Reading a multiplexer.* In a 4-to-1 multiplexer I₀ I₁ I₂ I₃ = 0 1 1 0 and S₁ S₀ = 1 0. What is Y?

- (A) 1
- (B) 0
- (C) It keeps the old value
- (D) It depends on the clock

<details><summary>Show answer</summary>

**(A)** 1

10 is 2 in binary, so Y = I₂ = 1. A multiplexer has no memory and no clock.

</details>

**Q37.** *Building.* How many 2-to-1 multiplexers are needed to build a 16-to-1 multiplexer?

- (A) 8
- (B) 14
- (C) 16
- (D) 15

<details><summary>Show answer</summary>

**(D)** 15

8 + 4 + 2 + 1 = 15, which is 2⁴ − 1.

</details>

**Q38.** *MUX as a gate.* In a 2-to-1 multiplexer I₀ = 0, I₁ = B and S = A. What is Y?

- (A) A + B
- (B) A·B
- (C) A′
- (D) A ⊕ B

<details><summary>Show answer</summary>

**(B)** A·B

If A = 0, Y = 0. If A = 1, Y = B. That is AND.

</details>

**Q39.** *Common bus.* A common bus joins 8 registers of 16 bits with multiplexers. What is needed?

- (A) 8 multiplexers of size 16-to-1
- (B) 16 multiplexers of size 16-to-1
- (C) 16 multiplexers of size 8-to-1
- (D) 8 multiplexers of size 8-to-1

<details><summary>Show answer</summary>

**(C)** 16 multiplexers of size 8-to-1

One multiplexer for each bit line (16), and each one chooses among 8 registers.

</details>

**Q40.** *Full subtractor.* In a full subtractor A = 0, B = 0 and the borrow in is 1. What are the difference and the next borrow?

- (A) 0 and 1
- (B) 1 and 0
- (C) 1 and 1
- (D) 0 and 0

<details><summary>Show answer</summary>

**(C)** 1 and 1

0 − 0 − 1 = −1. Borrow 2: the difference is 1, and the next column must pay, so the borrow is 1.

</details>

**Q41.** *Controlled inverter.* The word 1100 and the control line C = 1 enter a controlled inverter. The output is

- (A) 1100
- (B) 0011
- (C) 0100
- (D) 1101

<details><summary>Show answer</summary>

**(B)** 0011

Each bit is XORed with 1, so each bit flips. This is the 1’s complement. 0100 is the 2’s complement.

</details>

**Q42.** *Comparator.* Two 3-bit numbers A and B are compared. In how many of the input pairs is A > B?

- (A) 8
- (B) 28
- (C) 32
- (D) 36

<details><summary>Show answer</summary>

**(B)** 28

There are 2⁶ = 64 pairs. In 8 of them A = B. Half of the other 56 have A > B: 28.

</details>

**Q43.** *Encoder.* A simple 4-to-2 encoder has Y₁ = D₂ + D₃ and Y₀ = D₁ + D₃. By mistake D₁ and D₂ are both 1. The output is

- (A) 00
- (B) 01
- (C) 10
- (D) 11

<details><summary>Show answer</summary>

**(D)** 11

Y₁ = 1 because of D₂, and Y₀ = 1 because of D₁. It looks like line 3. A priority encoder avoids this.

</details>

**Q44.** *Name the device.* A chip has one data pin D, select pins S₁ and S₀, an enable pin and four outputs. It is a

- (A) 4-to-1 multiplexer
- (B) 1-to-4 demultiplexer
- (C) 4-to-2 encoder
- (D) 2-bit comparator

<details><summary>Show answer</summary>

**(B)** 1-to-4 demultiplexer

One data input is sent to one of four outputs. The select pins choose which one.

</details>

**Q45.** *Large multiplexer.* A 16-to-1 multiplexer is made from two 8-to-1 multiplexers and one 2-to-1 multiplexer. S₃ drives the 2-to-1. For S₃ S₂ S₁ S₀ = 1 0 1 1, which input goes to Y?

- (A) I₃
- (B) I₁₁
- (C) I₁₃
- (D) I₁₄

<details><summary>Show answer</summary>

**(B)** I₁₁

1011 is 11. The second 8-to-1 is used, and 011 picks its pin 3, which is I₈₊₃.

</details>

**Q46.** *Making a wave.* A 2-bit counter drives the selection lines of a 4-to-1 multiplexer and changes every 1 ms. The inputs I₀ to I₃ are 0, 1, 1, 0. After how long does the output wave repeat?

- (A) 1 ms
- (B) 2 ms
- (C) 4 ms
- (D) 8 ms

<details><summary>Show answer</summary>

**(C)** 4 ms

The counter needs 4 steps to come back to 0: 4 × 1 ms.

</details>

**Q47.** *Seven segments.* The segments are named a (top), b (upper right), c (lower right), d (bottom), e, f and g. In the usual shape, which segments light up for the digit 1?

- (A) a and b
- (B) b and c
- (C) e and f
- (D) a, b and c

<details><summary>Show answer</summary>

**(B)** b and c

The digit 1 is the two parts on the right side. Adding a gives 7.

</details>

**Q48.** *Choosing a chip.* A 32 KB memory is made from 8 chips of 4 KB. Which decoder picks the chip?

- (A) 2-to-4
- (B) 3-to-8
- (C) 4-to-16
- (D) 8-to-3

<details><summary>Show answer</summary>

**(B)** 3-to-8

8 = 2³ chips need 3 address bits and 8 output lines.

</details>

**Q49.** *Application.* A bus must take data from one of several registers at a time. Which circuit makes this choice?

- (A) Half adder
- (B) Comparator
- (C) Multiplexer
- (D) Parity generator

<details><summary>Show answer</summary>

**(C)** Multiplexer

A multiplexer connects one chosen input to its single output.

</details>

## 3. Flip-flops and sequential circuits

[Read this topic](../paper-2/unit-02/03-flip-flops-and-sequential-circuits.md) before you try questions 50 to 69.

**Q50.** *Latch and flip-flop.* Which are true?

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

**Q51.** *Ripple counter.* A ripple counter has 5 flip-flops, each with a delay of 12 ns. What is the longest delay until the count is right?

- (A) 60 ns
- (B) 24 ns
- (C) 32 ns
- (D) 12 ns

<details><summary>Show answer</summary>

**(A)** 60 ns

The change passes through all five, one after another: 5 × 12.

</details>

**Q52.** *Ring and Johnson.* With 6 flip-flops, a ring counter and a Johnson counter have how many states?

- (A) 6 and 64
- (B) 6 and 12
- (C) 64 and 12
- (D) 12 and 6

<details><summary>Show answer</summary>

**(B)** 6 and 12

Ring: n. Johnson (twisted ring): 2n.

</details>

**Q53.** *Excitation.* A JK flip-flop shall go from 0 to 1. What must J and K be? (X = any value)

- (A) J = 0, K = X
- (B) J = X, K = 0
- (C) J = 1, K = X
- (D) J = X, K = 1

<details><summary>Show answer</summary>

**(C)** J = 1, K = X

From 0, setting (1, 0) and toggling (1, 1) both give 1.

</details>

**Q54.** *Parts.* Which is the best description of a sequential circuit?

- (A) Logic gates with no feedback
- (B) Memory with no gates or inputs
- (C) A decoder followed by OR gates
- (D) Combinational logic with memory and feedback

<details><summary>Show answer</summary>

**(D)** Combinational logic with memory and feedback

The stored state goes back to the gates as an input. A decoder with OR gates is a ROM.

</details>

**Q55.** *Clock.* In a synchronous sequential circuit the state changes

- (A) only at a clock pulse
- (B) whenever an input changes
- (C) only when the power is turned on
- (D) whenever an output is read

<details><summary>Show answer</summary>

**(A)** only at a clock pulse

A shared clock decides the moment of change.

</details>

**Q56.** *Ripple.* Why is a ripple counter called asynchronous?

- (A) It has no flip-flops
- (B) It has no fixed counting order
- (C) Its flip-flops do not share one clock
- (D) It can count only up

<details><summary>Show answer</summary>

**(C)** Its flip-flops do not share one clock

The output of each flip-flop is the clock of the next one.

</details>

**Q57.** *Serial adder.* A serial adder adds two 16-bit numbers with one full adder and a carry flip-flop. How many clock pulses does it need for the 16 bits?

- (A) 1
- (B) 16
- (C) 17
- (D) 32

<details><summary>Show answer</summary>

**(B)** 16

It adds one pair of bits at each pulse. The last carry stays in the flip-flop.

</details>

**Q58.** *Mealy and Moore.* Which statement is correct?

- (A) In a Moore machine the output depends on the input only
- (B) A Mealy machine has no states
- (C) In a Mealy machine the output depends on the state only
- (D) In a Moore machine the output depends on the state only

<details><summary>Show answer</summary>

**(D)** In a Moore machine the output depends on the state only

In a Mealy machine the output depends on the state and the input.

</details>

**Q59.** *Timer.* A 10-bit timer counts a clock of 1 kHz from 0. After how long does it overflow?

- (A) 0.1 s
- (B) 1.024 s
- (C) 10 s
- (D) 10.24 s

<details><summary>Show answer</summary>

**(B)** 1.024 s

It needs 2¹⁰ = 1,024 ticks of 1 ms each.

</details>

**Q60.** *State reduction.* Reduction brings a machine from 9 states to 8. How many flip-flops are saved, with the fewest flip-flops used each time?

- (A) 0
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(D)** 1

9 states need 4 flip-flops and 8 states need 3.

</details>

**Q61.** *Lock-out.* A counter reaches an unused state and never returns to its normal count. This is called

- (A) lock-out
- (B) race-around
- (C) clock skew
- (D) fan-out

<details><summary>Show answer</summary>

**(A)** lock-out

A self-starting counter avoids it: every unused state leads back to the count.

</details>

**Q62.** *Triggering.* A flip-flop box has a small triangle and a small circle at its clock input. When can its output change?

- (A) While the clock is 1
- (B) While the clock is 0
- (C) When the clock goes from 0 to 1
- (D) When the clock goes from 1 to 0

<details><summary>Show answer</summary>

**(D)** When the clock goes from 1 to 0

The triangle means edge. The circle means negative, so it is the falling edge.

</details>

**Q63.** *Clock.* What is the period of a 25 MHz clock?

- (A) 4 ns
- (B) 25 ns
- (C) 40 ns
- (D) 400 ns

<details><summary>Show answer</summary>

**(C)** 40 ns

T = 1 ÷ (25 × 10⁶) second = 40 ns.

</details>

**Q64.** *Level and edge.* D changes three times while the clock stays at 1. How many of these changes can pass to the output of a positive-edge D flip-flop?

- (A) 0
- (B) 1
- (C) 2
- (D) 3

<details><summary>Show answer</summary>

**(A)** 0

The edge is already over. A positive-level latch would pass all three.

</details>

**Q65.** *C-element.* The output of a Muller C-element is 1. Now A = 0 and B = 1. What is the output?

- (A) 0
- (B) 1
- (C) It keeps changing
- (D) It is not allowed

<details><summary>Show answer</summary>

**(B)** 1

The inputs do not agree, so it keeps its old value: 0·1 + 1·(0 + 1) = 1.

</details>

**Q66.** *Handshake.* What is the right order in a four-phase handshake?

- (A) Request rises, Request falls, Acknowledge rises, Acknowledge falls
- (B) Acknowledge rises, Request rises, Request falls, Acknowledge falls
- (C) Request rises, Acknowledge rises, Request falls, Acknowledge falls
- (D) Request rises, Acknowledge rises, Acknowledge falls, Request falls

<details><summary>Show answer</summary>

**(C)** Request rises, Acknowledge rises, Request falls, Acknowledge falls

Request falls only after the receiver has said that it took the data. Then Acknowledge falls.

</details>

**Q67.** *Frequency divider.* A 1.024 MHz clock goes through 10 T flip-flops in a chain, all with T = 1. What frequency comes out?

- (A) 102.4 kHz
- (B) 1 kHz
- (C) 10.24 kHz
- (D) 512 kHz

<details><summary>Show answer</summary>

**(B)** 1 kHz

Ten flip-flops divide by 2¹⁰ = 1024. 1,024,000 ÷ 1024 = 1000 Hz.

</details>

**Q68.** *Application.* Which part of a CPU is a sequential circuit?

- (A) The adder in the ALU
- (B) The opcode decoder
- (C) The multiplexer at the ALU input
- (D) The program counter

<details><summary>Show answer</summary>

**(D)** The program counter

The program counter remembers an address. The other three give an output from their present inputs only.

</details>

**Q69.** *Shift register.* An 8-bit shift register sends one byte over one wire with a 2 MHz clock and no extra bits. How long does it take?

- (A) 4 µs
- (B) 8 µs
- (C) 16 µs
- (D) 0.5 µs

<details><summary>Show answer</summary>

**(A)** 4 µs

One tick is 0.5 µs, and 8 ticks are needed.

</details>

## 4. Data representation

[Read this topic](../paper-2/unit-02/04-data-representation.md) before you try questions 70 to 80.

**Q70.** *Base change.* The number (3F)₁₆ in octal is

- (A) 63
- (B) 37
- (C) 76
- (D) 77

<details><summary>Show answer</summary>

**(D)** 77

3F = 0011 1111 = 111 111 in groups of three = 77. In decimal it is 63.

</details>

**Q71.** *Two's complement.* What is −45 in 8-bit two's complement?

- (A) 11010011
- (B) 10101101
- (C) 11010010
- (D) 00101101

<details><summary>Show answer</summary>

**(A)** 11010011

45 = 00101101. Turn the bits: 11010010. Add 1: 11010011.

</details>

**Q72.** *Range.* Which numbers fit into 10-bit two's complement?

- (A) −511 to 511
- (B) 0 to 1023
- (C) −512 to 512
- (D) −512 to 511

<details><summary>Show answer</summary>

**(D)** −512 to 511

−2⁹ to 2⁹ − 1. There is one more negative number than positive ones.

</details>

**Q73.** *Overflow.* Which 4-bit two's complement sum overflows?

- (A) 0101 + 1100
- (B) 0101 + 0100
- (C) 1111 + 1110
- (D) 0011 + 0010

<details><summary>Show answer</summary>

**(B)** 0101 + 0100

5 + 4 = 9 is larger than 7. The others are 5 − 4 = 1, −1 − 2 = −3 and 3 + 2 = 5.

</details>

**Q74.** *Unknown base.* (34) in base b equals (22) in base 10. What is b?

- (A) 5
- (B) 7
- (C) 6
- (D) 8

<details><summary>Show answer</summary>

**(C)** 6

3b + 4 = 22, so b = 6.

</details>

**Q75.** *Gray code.* What is the Gray code of binary 1101?

- (A) 0100
- (B) 1011
- (C) 1001
- (D) 1110

<details><summary>Show answer</summary>

**(B)** 1011

Keep the first bit, then XOR neighbours: 1, 1⊕1 = 0, 1⊕0 = 1, 0⊕1 = 1.

</details>

**Q76.** *IEEE 754.* What does the 32-bit pattern with sign 1, exponent 10000001 and fraction 0100… mean?

- (A) 5.0
- (B) −2.5
- (C) −5.0
- (D) −1.25

<details><summary>Show answer</summary>

**(C)** −5.0

The exponent is 129 − 127 = 2 and the number 1.01₂ = 1.25. So −1.25 × 4 = −5.

</details>

**Q77.** *Codes.* Match each code for the digit 7.

| | List I | | List II |
|---|---|---|---|
| **A** | 8421 BCD | **I** | 0100 |
| **B** | Excess-3 | **II** | 0111 |
| **C** | 2421 | **III** | 1101 |
| **D** | 7 in Gray code | **IV** | 1010 |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-II, C-III, D-I
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-III, D-I

Excess-3 is 7 + 3 = 10. In 2421, 2 + 4 + 1 = 7.

</details>

**Q78.** *Booth's algorithm.* In Booth's multiplication, the current multiplier bit is 1 and the bit to its right is 0. The action before the shift is

- (A) Complement the multiplier
- (B) Add the multiplicand
- (C) Subtract the multiplicand
- (D) No addition or subtraction

<details><summary>Show answer</summary>

**(C)** The pair 10 marks the start of a run of 1s, where the multiplicand is subtracted. The pair 01 marks the end, where it is added.

</details>

**Q79.** *Booth's algorithm.* How many additions and subtractions together does Booth's algorithm need for the 8-bit multiplier 01111100?

- (A) 8
- (B) 6
- (C) 5
- (D) 2

<details><summary>Show answer</summary>

**(D)** There is one run of 1s: one subtraction at its start and one addition at its end. Simple shift-and-add would need 5 additions.

</details>

**Q80.** *Division algorithm.* In non-restoring division, when the partial remainder becomes negative, the next step

- (A) Shifts and subtracts the divisor
- (B) Adds the divisor back, then shifts and subtracts
- (C) Shifts and adds the divisor
- (D) Stops with an overflow

<details><summary>Show answer</summary>

**(C)** Restoring and then shifting and subtracting gives 2(R + D) − D = 2R + D. So a shift followed by one addition has the same effect.

</details>

## 5. Register transfer and microoperations

[Read this topic](../paper-2/unit-02/05-register-transfer-and-microoperations.md) before you try questions 81 to 85.

**Q81.** *Micro-operations.* Match each kind with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Register transfer | **I** | R1 ← R1 ∧ R2 |
| **B** | Arithmetic | **II** | R2 ← R1 |
| **C** | Logic | **III** | R3 ← R1 + R2 |
| **D** | Shift | **IV** | R1 ← shl R1 |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-I, B-II, C-III, D-IV
- (C) A-II, B-III, C-IV, D-I
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-I, D-IV

One such step is done in one clock pulse.

</details>

**Q82.** *Arithmetic shift.* The 8-bit register holds 11010100 in two's complement. What does it hold after an arithmetic shift right?

- (A) 10101000
- (B) 11101010
- (C) 11101011
- (D) 01101010

<details><summary>Show answer</summary>

**(B)** 11101010

The sign bit stays and is copied: −44 becomes −22.

</details>

**Q83.** *Common bus.* 16 registers of 32 bits share a bus made of multiplexers. How many multiplexers are needed and of which size?

- (A) 32 of size 32 × 1
- (B) 16 of size 32 × 1
- (C) 32 of size 16 × 1
- (D) 16 of size 16 × 1

<details><summary>Show answer</summary>

**(C)** 32 of size 16 × 1

One for each bit, with one input for each register.

</details>

**Q84.** *Selective clear.* A = 1011 and B = 0110. Which bits stay in A if the 1s of B clear them (A ∧ B′)?

- (A) 0010
- (B) 1101
- (C) 1111
- (D) 1001

<details><summary>Show answer</summary>

**(D)** 1001

B′ = 1001 and 1011 ∧ 1001 = 1001.

</details>

**Q85.** *Logic micro-operation.* Register A holds 1010 and B holds 1100. After the selective-complement operation on A with B, A holds

- (A) 0110
- (B) 1000
- (C) 1110
- (D) 0010

<details><summary>Show answer</summary>

**(A)** Selective complement inverts the bits of A where B has 1. That is A XOR B = 0110. OR (selective set) would give 1110.

</details>

## 6. Basic computer organization

[Read this topic](../paper-2/unit-02/06-basic-computer-organization.md) before you try questions 86 to 102.

**Q86.** *Registers.* Match each register with its content.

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

**Q87.** *Fetch and execute.* Put the steps in order.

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

**Q88.** *Stored program.* Read the assertion and the reason, then choose.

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

**Q89.** *Control unit.* Compared with a hardwired control unit, a microprogrammed one is

- (A) easier to change but slower
- (B) faster but harder to change
- (C) slower and harder to change
- (D) faster and easier to change

<details><summary>Show answer</summary>

**(A)** easier to change but slower

Its control signals are read from a control memory, and this costs time.

</details>

**Q90.** *Which register.* Which register holds the address of the instruction that will be fetched next?

- (A) IR
- (B) AC
- (C) PC
- (D) MDR

<details><summary>Show answer</summary>

**(C)** PC

IR holds the present instruction, and PC points to the next one.

</details>

**Q91.** *Names.* Which pair is two names for the same register?

- (A) PC and SP
- (B) MDR and MBR
- (C) IR and PC
- (D) AC and AR

<details><summary>Show answer</summary>

**(B)** MDR and MBR

Memory data register and memory buffer register are the same.

</details>

**Q92.** *Trace.* PC = 300. Box 300 holds LDA 600 (load AC from 600) and box 600 holds 25. Each instruction takes one box. What are PC and AC after this instruction?

- (A) PC = 301, AC = 25
- (B) PC = 300, AC = 600
- (C) PC = 601, AC = 25
- (D) PC = 301, AC = 600

<details><summary>Show answer</summary>

**(A)** PC = 301, AC = 25

The fetch adds 1 to PC. The execute step puts the contents of box 600 in AC.

</details>

**Q93.** *Decode.* What happens in the decode step?

- (A) The result is written to memory
- (B) The next instruction is copied to IR
- (C) The ALU adds two numbers
- (D) The control unit works out which operation the opcode asks for

<details><summary>Show answer</summary>

**(D)** The control unit works out which operation the opcode asks for

Copying to IR is the fetch. The ALU works in the execute step.

</details>

**Q94.** *Flags.* An 8-bit ALU adds 127 and 1. Which flags are set?

- (A) Carry and zero
- (B) Zero and overflow
- (C) Carry only
- (D) Sign and overflow

<details><summary>Show answer</summary>

**(D)** Sign and overflow

The result is 1000 0000. The top bit is 1, and 128 does not fit in signed 8 bits. No carry leaves the top bit.

</details>

**Q95.** *Carry or overflow.* An 8-bit ALU adds 200 and 100 as unsigned numbers. Which flag shows that the answer did not fit?

- (A) Overflow
- (B) Carry
- (C) Sign
- (D) Parity

<details><summary>Show answer</summary>

**(B)** Carry

300 is more than 255. Carry is for unsigned numbers and overflow is for signed ones.

</details>

**Q96.** *Comparing.* To find out if two registers hold equal numbers, the CPU subtracts them and tests the

- (A) zero flag
- (B) parity flag
- (C) auxiliary carry flag
- (D) overflow flag

<details><summary>Show answer</summary>

**(A)** zero flag

Equal numbers give the result 0, so Z = 1.

</details>

**Q97.** *Size.* MAR has 16 bits and MDR has 8 bits. How large is the memory that the CPU can address?

- (A) 8 KB
- (B) 16 KB
- (C) 64 KB
- (D) 128 KB

<details><summary>Show answer</summary>

**(C)** 64 KB

2¹⁶ = 65,536 boxes of 1 byte each.

</details>

**Q98.** *Special registers.* Which register does **not** have one fixed job?

- (A) Program counter
- (B) Instruction register
- (C) Stack pointer
- (D) R1

<details><summary>Show answer</summary>

**(D)** R1

R1 is a general-purpose register: the program chooses what to keep in it.

</details>

**Q99.** *Why registers.* What is the main reason for having registers in a CPU?

- (A) They keep data when the power is off
- (B) They hold more data than main memory
- (C) They keep the data in use next to the ALU, so it is quick to reach
- (D) They cost less for each bit than main memory

<details><summary>Show answer</summary>

**(C)** They keep the data in use next to the ALU, so it is quick to reach

Registers are small, costly and volatile, but they are the fastest memory.

</details>

**Q100.** *Base and index.* A loop reads a[0], a[1], a[2], … with the same instruction. Which register changes at each step?

- (A) Index register
- (B) Instruction register
- (C) Base register
- (D) Output register

<details><summary>Show answer</summary>

**(A)** Index register

The start of the array stays the same. The index grows by 1 each time.

</details>

**Q101.** *Buses.* Which statement is correct?

- (A) MAR is joined to the data bus
- (B) MDR is joined to the data bus
- (C) IR is joined to the address bus of memory
- (D) The flag register carries addresses

<details><summary>Show answer</summary>

**(B)** MDR is joined to the data bus

MAR sends the address on the address bus. MDR carries the word on the data bus.

</details>

**Q102.** *Sizes.* How many bytes does each of the registers ESP and SI hold?

- (A) 4 and 2
- (B) 2 and 4
- (C) 4 and 4
- (D) 8 and 2

<details><summary>Show answer</summary>

**(A)** 4 and 2

The E marks the 32-bit form, so ESP has 4 bytes. SI has 16 bits, which is 2 bytes.

</details>

## 7. Assembly and microprogrammed control

[Read this topic](../paper-2/unit-02/07-assembly-and-microprogrammed-control.md) before you try questions 103 to 107.

**Q103.** *Assembler directives.* Which one is a pseudo-instruction, which gives no machine code?

- (A) HLT
- (B) END
- (C) ADD
- (D) LDA

<details><summary>Show answer</summary>

**(B)** END

END and ORG only tell the assembler something.

</details>

**Q104.** *Subroutines.* Which are true?

- **A.** The return address must be saved at the call
- **B.** A stack allows a subroutine to call itself
- **C.** Each call copies the subroutine into the main program
- **D.** Parameters can be passed in registers

Options:

- (A) B, C and D only
- (B) A, B and C only
- (C) A, B and D only
- (D) B only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Copying the text at each use is what a **macro** does.

</details>

**Q105.** *Microinstruction.* A control memory has 512 words. How many bits has the address of the next microinstruction?

- (A) 10
- (B) 8
- (C) 9
- (D) 512

<details><summary>Show answer</summary>

**(C)** 9

2⁹ = 512.

</details>

**Q106.** *Two kinds of microcode.* Match each with its property.

| | List I | | List II |
|---|---|---|---|
| **A** | Horizontal | **I** | Chooses the next address |
| **B** | Vertical | **II** | Short words, needs decoders |
| **C** | Control memory | **III** | Holds the microprogram |
| **D** | Sequencer | **IV** | Long words, many signals at once |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-IV, B-II, C-III, D-I
- (C) A-I, B-II, C-IV, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

Horizontal microcode is quicker, vertical microcode saves memory.

</details>

**Q107.** *Programming the basic computer.* In Mano's basic computer, a loop that runs a fixed number of times usually stores a negative count and tests it with

- (A) BSA
- (B) CLA
- (C) STA
- (D) ISZ

<details><summary>Show answer</summary>

**(D)** ISZ (increment and skip if zero) adds 1 to the count and skips the branch back when it reaches 0. BSA calls a subroutine.

</details>

## 8. Central processing unit

[Read this topic](../paper-2/unit-02/08-central-processing-unit.md) before you try questions 108 to 111.

**Q108.** *Stack machine.* How does a zero-address machine work out (A + B) × C?

- (A) PUSH A, PUSH B, ADD, PUSH C, MUL
- (B) PUSH A, PUSH B, PUSH C, ADD, MUL
- (C) PUSH A, ADD, PUSH B, MUL, PUSH C
- (D) ADD A, B, MUL C

<details><summary>Show answer</summary>

**(A)** PUSH A, PUSH B, ADD, PUSH C, MUL

It is the postfix form A B + C ×.

</details>

**Q109.** *Effective address.* The program counter (already moved on) is 804 and the relative address is −12. Which address is used?

- (A) 816
- (B) 804
- (C) 780
- (D) 792

<details><summary>Show answer</summary>

**(D)** 792

804 − 12 = 792.

</details>

**Q110.** *RISC.* Which fit a RISC processor?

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

**Q111.** *Flags.* Match each status flag with its meaning.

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

## 9. Pipelining and vector processing

[Read this topic](../paper-2/unit-02/09-pipelining-and-vector-processing.md) before you try questions 112 to 117.

**Q112.** *Pipeline time.* A pipeline has 6 stages of 5 ns each. How long do 95 instructions take without stalls?

- (A) 500 ns
- (B) 505 ns
- (C) 475 ns
- (D) 2850 ns

<details><summary>Show answer</summary>

**(A)** 500 ns

(6 + 95 − 1) × 5 = 500.

</details>

**Q113.** *Hazards.* Match each hazard with its cause.

| | List I | | List II |
|---|---|---|---|
| **A** | Structural | **I** | A result is needed before it is ready |
| **B** | Data | **II** | The target of a jump is not known yet |
| **C** | Control | **III** | Two instructions need the same unit |
| **D** | Forwarding | **IV** | Passes a result on early: a cure |

Options:

- (A) A-IV, B-III, C-II, D-I
- (B) A-III, B-II, C-IV, D-I
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-III, B-I, C-II, D-IV

Branch prediction helps against control hazards.

</details>

**Q114.** *Stalls.* The ideal CPI is 1. 25% of the instructions are loads, and 40% of the loads cause 1 stall. What is the real CPI?

- (A) 1.65
- (B) 1.10
- (C) 1.40
- (D) 1.25

<details><summary>Show answer</summary>

**(B)** 1.10

0.25 × 0.4 × 1 = 0.1 extra.

</details>

**Q115.** *Flynn's classes.* Match each class with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | SISD | **I** | Vector or array processor |
| **B** | SIMD | **II** | Classic one-processor computer |
| **C** | MISD | **III** | Multicore computer |
| **D** | MIMD | **IV** | Hardly ever built |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-IV, D-III

S is single and M is multiple; I is instruction and D is data.

</details>

**Q116.** *Array processor.* An SIMD array processor has

- (A) Many control units and one processing element
- (B) One control unit and many processing elements
- (C) One control unit and one processing element with a pipeline only
- (D) Many independent processors that run different programs

<details><summary>Show answer</summary>

**(B)** A single instruction is broadcast to all processing elements, and each works on its own data.

</details>

**Q117.** *Arithmetic pipeline.* What is the correct order of stages in a floating-point addition pipeline?

- (A) Normalise, add mantissas, align mantissas, compare exponents
- (B) Add mantissas, compare exponents, align mantissas, normalise
- (C) Align mantissas, normalise, compare exponents, add mantissas
- (D) Compare exponents, align mantissas, add mantissas, normalise

<details><summary>Show answer</summary>

**(D)** Mantissas can be added only after the exponents are made equal. The result may then need normalising.

</details>

## 10. Input-output organization

[Read this topic](../paper-2/unit-02/10-input-output-organization.md) before you try questions 118 to 123.

**Q118.** *Modes of transfer.* Match each mode with its behaviour.

| | List I | | List II |
|---|---|---|---|
| **A** | Programmed I/O | **I** | Devices use memory addresses |
| **B** | Interrupt-driven | **II** | The CPU keeps asking the device |
| **C** | DMA | **III** | Blocks move without the CPU |
| **D** | Memory-mapped I/O | **IV** | The device calls when it is ready |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-II, B-III, C-IV, D-I
- (C) A-II, B-IV, C-I, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-IV, C-III, D-I

The last one is a way of addressing, not of moving data.

</details>

**Q119.** *Cycle stealing.* In cycle stealing the DMA controller

- (A) reads the registers of the CPU
- (B) changes the clock speed
- (C) takes the bus for one memory cycle at a time
- (D) stops the CPU for the whole transfer

<details><summary>Show answer</summary>

**(C)** takes the bus for one memory cycle at a time

Taking the bus for a whole block is called **burst mode**.

</details>

**Q120.** *Serial line.* A line runs at 9600 baud. Each character uses 1 start bit, 8 data bits and 1 stop bit. How many characters pass in a second?

- (A) 1200
- (B) 1066
- (C) 9600
- (D) 960

<details><summary>Show answer</summary>

**(D)** 960

9600/10 = 960.

</details>

**Q121.** *Interrupts.* Which are true?

- **A.** In daisy chaining the device nearest to the CPU has the highest priority
- **B.** A non-maskable interrupt cannot be switched off
- **C.** In polling, special hardware finds the device
- **D.** A vectored interrupt brings the address of its routine

Options:

- (A) A, B and D only
- (B) A and B only
- (C) A, C and D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

In **polling**, software asks the devices one after another.

</details>

**Q122.** *Serial communication.* An asynchronous line runs at 19,200 baud with 1 start bit, 7 data bits, 1 parity bit and 1 stop bit. The maximum rate in characters per second is

- (A) 19200
- (B) 2400
- (C) 2743
- (D) 1920

<details><summary>Show answer</summary>

**(D)** Each character needs 1 + 7 + 1 + 1 = 10 bits, and 19,200/10 = 1920.

</details>

**Q123.** *Priority interrupt.* In a daisy-chain priority interrupt, the highest priority belongs to the device

- (A) Nearest to the CPU on the acknowledge line
- (B) That asked for service first
- (C) With the fastest data rate
- (D) Farthest from the CPU on the acknowledge line

<details><summary>Show answer</summary>

**(A)** The acknowledge signal passes from device to device. The first one with a pending request stops it.

</details>

## 11. Memory hierarchy

[Read this topic](../paper-2/unit-02/11-memory-hierarchy.md) before you try questions 124 to 146.

**Q124.** *Average time.* A cache answers in 4 ns with a hit rate of 95%. A miss costs 60 ns more. What is the average time?

- (A) 5 ns
- (B) 7 ns
- (C) 6.8 ns
- (D) 64 ns

<details><summary>Show answer</summary>

**(B)** 7 ns

4 + 0.05 × 60 = 7 ns.

</details>

**Q125.** *Address bits.* How many address and data lines has a 64K × 8 memory?

- (A) 6 and 8
- (B) 16 and 3
- (C) 16 and 8
- (D) 64 and 8

<details><summary>Show answer</summary>

**(C)** 16 and 8

64K = 2¹⁶ places, each with 8 bits.

</details>

**Q126.** *Chips.* How many 4K × 4 chips make a 32K × 8 memory?

- (A) 8
- (B) 4
- (C) 32
- (D) 16

<details><summary>Show answer</summary>

**(D)** 16

8 times as many words and 2 times as wide: 8 × 2 = 16.

</details>

**Q127.** *Set-associative.* A 4-way cache has 256 blocks of 16 bytes. Addresses have 24 bits. How many tag bits are there?

- (A) 16
- (B) 14
- (C) 12
- (D) 10

<details><summary>Show answer</summary>

**(B)** 14

256/4 = 64 sets: 6 bits. Offset: 4 bits. 24 − 6 − 4 = 14.

</details>

**Q128.** *Mapping.* Match each way of placing blocks with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Direct | **I** | Any line inside one set |
| **B** | Fully associative | **II** | Memory is updated when the line leaves |
| **C** | Set-associative | **III** | Any line, needs many comparators |
| **D** | Write-back | **IV** | Exactly one possible line |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-IV, B-II, C-I, D-III
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-IV, B-III, C-I, D-II

The last one is a way of writing, not of placing.

</details>

**Q129.** *Speed.* Order these from quickest to slowest.

- **A.** Magnetic disk
- **B.** L1 cache
- **C.** Main memory
- **D.** Register

Options:

- (A) D, B, C, A
- (B) C, D, B, A
- (C) A, B, C, D
- (D) C, B, D, A

<details><summary>Show answer</summary>

**(A)** D, B, C, A

The quicker a memory is, the smaller and dearer it is.

</details>

**Q130.** *RAM and ROM.* Which statements are true?

- **A.** DRAM must be refreshed
- **B.** SRAM is quicker than DRAM
- **C.** DRAM needs more transistors for each bit than SRAM
- **D.** EEPROM keeps its data without power

Options:

- (A) A only
- (B) All of them
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

A DRAM bit needs one transistor and a capacitor. An SRAM bit needs about six transistors.

</details>

**Q131.** *Locality.* Read the assertion and the reason, then choose.

- **Assertion A:** A small cache can answer most memory requests.
- **Reason R:** Cache memory is usually built from SRAM.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is locality: programs use the same and neighbouring addresses again soon.

</details>

**Q132.** *Memory interleaving.* A memory has 8 modules with low-order interleaving. Address 45 (decimal) lies in module

- (A) 6
- (B) 5
- (C) 0
- (D) 4

<details><summary>Show answer</summary>

**(B)** Low-order interleaving uses address mod 8, and 45 mod 8 = 5. Neighbouring addresses go to different modules, which suits vector processing.

</details>

**Q133.** *Volatile.* Which memory is primary **and** non-volatile?

- (A) DRAM
- (B) Cache
- (C) Hard disk
- (D) ROM

<details><summary>Show answer</summary>

**(D)** ROM

The CPU reaches ROM directly, and it keeps its data without power. A hard disk is secondary.

</details>

**Q134.** *Erasing.* Which chip is erased with ultraviolet light?

- (A) PROM
- (B) EPROM
- (C) EEPROM
- (D) Flash

<details><summary>Show answer</summary>

**(B)** EPROM

PROM cannot be erased. EEPROM and flash are erased with electricity.

</details>

**Q135.** *Cache levels.* In a usual multicore processor, which cache is shared by all the cores?

- (A) L1 I
- (B) L1 D
- (C) L3
- (D) None of them

<details><summary>Show answer</summary>

**(C)** L3

Each core has its own L1, and usually its own L2.

</details>

**Q136.** *Capacity.* A hard disk has 2 platters with both sides used, 500 tracks on each surface, 100 sectors in a track and 512 bytes in a sector. What is its capacity?

- (A) 102,400,000 bytes
- (B) 51,200,000 bytes
- (C) 25,600,000 bytes
- (D) 204,800,000 bytes

<details><summary>Show answer</summary>

**(A)** 102,400,000 bytes

4 surfaces × 500 × 100 × 512 = 102,400,000. Using 2 instead of 4 gives the common wrong answer.

</details>

**Q137.** *Cylinder.* What is a cylinder in a hard disk?

- (A) One ring on one surface
- (B) The same track on all surfaces
- (C) A group of sectors in one track
- (D) The motor that turns the platters

<details><summary>Show answer</summary>

**(B)** The same track on all surfaces

All its tracks can be read without moving the arm.

</details>

**Q138.** *Optical.* Which disc can be written only once by the user?

- (A) CD-ROM
- (B) CD-RW
- (C) DVD-RW
- (D) CD-R

<details><summary>Show answer</summary>

**(D)** CD-R

R means recordable once, RW means rewritable, and ROM is written in the factory.

</details>

**Q139.** *Blu-ray.* Why does a Blu-ray disc hold more than a DVD of the same size?

- (A) Its laser has a shorter wavelength
- (B) It spins without a motor
- (C) It uses magnets
- (D) It has no pits

<details><summary>Show answer</summary>

**(A)** Its laser has a shorter wavelength

405 nm against 650 nm: smaller pits, closer together.

</details>

**Q140.** *Access.* Which storage has sequential access?

- (A) Hard disk
- (B) RAM
- (C) Magnetic tape
- (D) ROM

<details><summary>Show answer</summary>

**(C)** Magnetic tape

To reach an item, the tape must pass all the items before it.

</details>

**Q141.** *Last address.* A memory has 48K boxes, and the first address is 0000. What is the last address in hexadecimal?

- (A) BFFF
- (B) C000
- (C) 4800
- (D) FFFF

<details><summary>Show answer</summary>

**(A)** BFFF

48K = 3 × 16K = 3 × 4000 = C000 in hexadecimal. The last address is one less: BFFF.

</details>

**Q142.** *Chips.* How many 64K × 1 chips are needed for 512 KB?

- (A) 8
- (B) 16
- (C) 64
- (D) 128

<details><summary>Show answer</summary>

**(C)** 64

512K × 8 bits ÷ 64K bits = 8 × 8 = 64. The answer 8 forgets that a byte has 8 bits.

</details>

**Q143.** *TLB tag.* Virtual addresses have 36 bits, a page is 4 KB, and the TLB has 128 entries and is 2-way set associative. How many tag bits are there?

- (A) 24
- (B) 18
- (C) 17
- (D) 12

<details><summary>Show answer</summary>

**(B)** 18

Offset 12, so the page number has 24 bits. Sets: 128 ÷ 2 = 64 = 2⁶. Tag = 24 − 6 = 18.

</details>

**Q144.** *Units.* Using powers of 2, one exabyte is how many terabytes?

- (A) 2¹⁰
- (B) 2²⁰
- (C) 2³⁰
- (D) 2⁴⁰

<details><summary>Show answer</summary>

**(B)** 2²⁰

TB to PB to EB is 2 steps of 2¹⁰ each, so 2²⁰.

</details>

**Q145.** *What moves.* Which match is right for register–cache, cache–main memory and main memory–disk?

- (A) Page, block, word
- (B) Block, word, page
- (C) Word, page, block
- (D) Word, block, page

<details><summary>Show answer</summary>

**(D)** Word, block, page

The unit grows as you go down: word, then block, then page.

</details>

**Q146.** *Order of size.* Which order goes from the smallest to the largest usual capacity?

- (A) CD, 3.5-inch floppy, DVD, Blu-ray
- (B) 3.5-inch floppy, CD, DVD, Blu-ray
- (C) 3.5-inch floppy, DVD, CD, Blu-ray
- (D) CD, DVD, Blu-ray, 3.5-inch floppy

<details><summary>Show answer</summary>

**(B)** 3.5-inch floppy, CD, DVD, Blu-ray

1.44 MB, 700 MB, 4.7 GB and 25 GB.

</details>

## 12. Multiprocessors

[Read this topic](../paper-2/unit-02/12-multiprocessors.md) before you try questions 147 to 150.

**Q147.** *Connections.* Match each network with its property.

| | List I | | List II |
|---|---|---|---|
| **A** | Shared bus | **I** | Small switches in several steps |
| **B** | Crossbar | **II** | Any free pair can talk, but it is costly |
| **C** | Hypercube | **III** | 2ⁿ nodes with n neighbours each |
| **D** | Multistage network | **IV** | Cheap, but only one transfer at a time |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-IV, B-II, C-III, D-I
- (C) A-IV, B-II, C-I, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

The Omega network is a multistage network.

</details>

**Q148.** *Amdahl.* 90% of a program can run in parallel. What is the speed-up with 9 processors?

- (A) 10
- (B) 8.1
- (C) 5
- (D) 9

<details><summary>Show answer</summary>

**(C)** 5

1/(0.1 + 0.9/9) = 1/0.2 = 5.

</details>

**Q149.** *Memory of multiprocessors.* Which are true?

- **A.** In UMA, all memory is equally far from every processor
- **B.** In NUMA, the own memory is quicker
- **C.** In a loosely coupled system all processors share one memory
- **D.** Private caches can cause coherence problems

Options:

- (A) A, B and D only
- (B) A only
- (C) D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Loosely coupled processors have their own memory and send messages.

</details>

**Q150.** *Test and set.* Why must "test and set" be one step that cannot be divided?

- (A) So that the clock can be slower
- (B) So that the program becomes shorter
- (C) So that two processors cannot both see the lock free
- (D) So that the cache is emptied

<details><summary>Show answer</summary>

**(C)** So that two processors cannot both see the lock free

Between a separate test and a separate set, another processor could slip in.

</details>

## 13. Number system conversions and exam shortcuts

[Read this topic](../paper-2/unit-02/13-number-system-conversions.md) before you try questions 151 to 162.

**Q151.** *Binary to octal.* The binary number 11010110 in octal is

- (A) 326
- (B) 653
- (C) D6
- (D) 316

<details><summary>Show answer</summary>

**(A)** 326

Group in 3s from the right: 011 010 110 = 3 2 6. D6 is the hexadecimal form.

</details>

**Q152.** *Decimal to hexadecimal.* The decimal number 1000 in hexadecimal is

- (A) 3E0
- (B) 3D8
- (C) 3E8
- (D) 4E8

<details><summary>Show answer</summary>

**(C)** 3E8

1000 ÷ 16 = 62, remainder 8. So it ends in 8. 62 ÷ 16 = 3, remainder 14 = E. The answer is 3E8.

</details>

**Q153.** *Hexadecimal to octal.* The hexadecimal number 2BC in octal is

- (A) 1274
- (B) 700
- (C) 1264
- (D) 2574

<details><summary>Show answer</summary>

**(A)** 1274

0010 1011 1100 = 001 010 111 100 = 1 2 7 4. 700 is the decimal value.

</details>

**Q154.** *Last digit.* The octal form of the decimal number 98,765 ends in

- (A) 7
- (B) 5
- (C) 3
- (D) 1

<details><summary>Show answer</summary>

**(B)** 5

Only the last three digits matter: 765 ÷ 8 = 95, remainder 5.

</details>

**Q155.** *Fraction.* The decimal number 0.40625 in binary is

- (A) 0.01011
- (B) 0.01101
- (C) 0.10110
- (D) 0.01001

<details><summary>Show answer</summary>

**(B)** 0.01101

0.40625 = 13/32 = 8/32 + 4/32 + 1/32 = 1/4 + 1/8 + 1/32. So the 2nd, 3rd and 5th places are 1.

</details>

**Q156.** *Grouping after the point.* The binary number 0.11 in hexadecimal is

- (A) 0.3
- (B) 0.6
- (C) 0.C
- (D) 0.B

<details><summary>Show answer</summary>

**(C)** 0.C

After the point add zeros on the right: 0.1100 = 0.C. In decimal it is 0.75 = 12/16.

</details>

**Q157.** *Unknown base.* (123) in base b equals 38 in decimal. What is b?

- (A) 4
- (B) 6
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

b² + 2b + 3 = 38, so b² + 2b = 35 and b = 5. All the digits are below 5.

</details>

**Q158.** *Largest number.* Which number is the largest?

- (A) 1011010 in base 2
- (B) 133 in base 8
- (C) 5C in base 16
- (D) 90 in base 10

<details><summary>Show answer</summary>

**(C)** 5C in base 16

In decimal they are 90, 91, 92 and 90.

</details>

**Q159.** *Endless fraction.* Which decimal fraction has an endless binary form?

- (A) 0.625
- (B) 0.2
- (C) 0.75
- (D) 0.03125

<details><summary>Show answer</summary>

**(B)** 0.2

0.2 = 1/5, and 5 is not a power of 2. The others are 5/8, 3/4 and 1/32.

</details>

**Q160.** *Hexadecimal addition.* In hexadecimal, 7B + 4E is

- (A) C9
- (B) BA
- (C) B9
- (D) CA

<details><summary>Show answer</summary>

**(A)** C9

B + E = 11 + 14 = 25 = 16 + 9: write 9, carry 1. 7 + 4 + 1 = 12 = C. Check: 123 + 78 = 201.

</details>

**Q161.** *Zeros at the end.* A binary number ends in exactly four zeros. Which statement is always true?

- (A) Its last octal digit is 4
- (B) It divides by 32
- (C) Its last hexadecimal digit is 8
- (D) It divides by 16 but not by 32

<details><summary>Show answer</summary>

**(D)** It divides by 16 but not by 32

The last four bits are 0, so it divides by 2⁴. The fifth bit from the right is 1, so it does not divide by 2⁵. Its last octal and hexadecimal digits are both 0.

</details>

**Q162.** *Statements.* Statement I: Every octal digit can be written in three bits. Statement II: To change octal to hexadecimal, two bits can be grouped at a time.

- (A) Both are true
- (B) I is true, II is false
- (C) I is false, II is true
- (D) Both are false

<details><summary>Show answer</summary>

**(B)** I is true, II is false

One hexadecimal digit needs four bits, so the bits must be grouped in fours.

</details>
