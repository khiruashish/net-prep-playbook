# Class questions: digital logic, registers and memory

[All question pages](questions/README.md)

**57 questions**, in the order of the two class PDFs. Each one shows its slide numbers, so you can check that none is missing. A question that comes on several slides is here once.

The words, drawings and solutions are written new for this site. Each one asks the same thing as the slide.

To read the topics first: [Logic gates](paper-2/unit-02/01-logic-gates-and-boolean-algebra.md) · [Combinational circuits](paper-2/unit-02/02-k-maps-and-combinational-circuits.md) · [Registers](paper-2/unit-02/06-basic-computer-organization.md) · [Memory](paper-2/unit-02/11-memory-hierarchy.md)

## Class 1: logic gates

Slides 14 to 47. Look at the circuit first, then choose.

**Q1.** *Class 1, slide 14.* What is another way to write (A·B)′?

- (A) A′·B′
- (B) A′ + B′
- (C) A + B
- (D) (A + B)′

<details><summary>Show answer</summary>

**(B)** A′ + B′

De Morgan: when the bar breaks, the sign changes. AND becomes OR, and each letter is inverted.

</details>

**Q2.** *Class 1, slide 15.* A circuit has 4 inputs. How many rows does its truth table have?

- (A) 4
- (B) 8
- (C) 16
- (D) 32

<details><summary>Show answer</summary>

**(C)** 16

Each input can be 0 or 1, so there are 2⁴ = 16 rows.

</details>

**Q3.** *Class 1, slides 17, 18.* Four outputs are given for the inputs AB = 00, 01, 10, 11, in this order. Which one belongs to a NAND gate?

- (A) 1, 0, 0, 0
- (B) 0, 1, 1, 0
- (C) 0, 0, 0, 1
- (D) 1, 1, 1, 0

<details><summary>Show answer</summary>

**(D)** 1, 1, 1, 0

NAND is 0 only when both inputs are 1. The others are NOR, XOR and AND, in the order given.

</details>

**Q4.** *Class 1, slides 19, 20.* 

![A and B enter an OR gate; its output and C enter an AND gate](assets/diagrams/class-or-and.svg)

Which input makes the output F = 1?

- (A) A = 1, B = 0, C = 0
- (B) A = 1, B = 1, C = 0
- (C) A = 1, B = 0, C = 1
- (D) A = 0, B = 1, C = 0

<details><summary>Show answer</summary>

**(C)** A = 1, B = 0, C = 1

1. F = (A + B)·C.
2. The last gate is AND, so C must be 1. Only this option has C = 1.
3. Check: (1 + 0)·1 = 1.

</details>

**Q5.** *Class 1, slides 21, 22.* 

![Two AND gates, each with one inverted input, joined by an OR gate](assets/diagrams/class-two-and-or.svg)

What is F for A = 0, B = 0, and then for A = 1, B = 1?

- (A) 0 and 1
- (B) 0 and 0
- (C) 1 and 0
- (D) 1 and 1

<details><summary>Show answer</summary>

**(B)** 0 and 0

1. F = AB′ + A′B, which is XOR.
2. XOR gives 1 only when the inputs differ.
3. Here they are equal both times, so F = 0 and 0.

</details>

**Q6.** *Class 1, slides 23, 24, 41, 42.* 

![A and B go inverted into one AND gate and direct into another; an OR gate joins the two](assets/diagrams/class-both-same.svg)

Which expression does this circuit give?

- (A) AB′ + A′B
- (B) (AB)′ + AB
- (C) (AB)′ + A′B′
- (D) A′B′ + AB

<details><summary>Show answer</summary>

**(D)** A′B′ + AB

1. Upper AND gate: A′B′.
2. Lower AND gate: AB.
3. OR gate: A′B′ + AB.

**Trap:** A′B′ is not the same as (AB)′.

</details>

**Q7.** *Class 1, slides 25, 26, 35, 36.* 

![A and B enter an OR gate and an AND gate; both results enter a last AND gate](assets/diagrams/class-or-and-and.svg)

Which single gate does the same work?

- (A) OR
- (B) AND
- (C) NAND
- (D) NOT

<details><summary>Show answer</summary>

**(B)** AND

1. F = (A + B)·(AB)
2. = A·AB + B·AB (distributive)
3. = AB + AB = **AB** (idempotent)

</details>

**Q8.** *Class 1, slide 27.* 

![A NAND gate followed by a NAND gate with joined inputs](assets/diagrams/class-nand-nand.svg)

The second NAND gate gets the same signal on both inputs. What does the circuit do?

- (A) AND
- (B) NAND
- (C) OR
- (D) XOR

<details><summary>Show answer</summary>

**(A)** AND

A NAND gate with joined inputs is a NOT gate. So Y = ((AB)′)′ = AB.

</details>

**Q9.** *Class 1, slide 28.* 

![Waves in six equal steps: A = 1 0 0 1 1 0, B = 1 0 1 0 1 0, Y = 0 1 1 1 0 1](assets/diagrams/class-waves.svg)

A and B are the inputs of one gate and Y is its output. Which gate is it?

- (A) OR
- (B) AND
- (C) NAND
- (D) NOR

<details><summary>Show answer</summary>

**(C)** NAND

1. Find where Y is 0: the first and the fifth step.
2. In both steps A = B = 1. In all other steps Y = 1.
3. 0 only for 1, 1 is **NAND**.

The third step rules out NOR: A = 0, B = 1 gives Y = 1, but NOR would give 0.

</details>

**Q10.** *Class 1, slides 29, 47.* 

![A NOR gate followed by a NOR gate with joined inputs](assets/diagrams/class-nor-nor.svg)

What is Y for AB = 00, 01, 10, 11, in this order?

- (A) 0, 0, 0, 1
- (B) 1, 1, 1, 0
- (C) 1, 0, 0, 1
- (D) 0, 1, 1, 1

<details><summary>Show answer</summary>

**(D)** 0, 1, 1, 1

1. First gate: (A + B)′.
2. Second gate, inputs joined, works as NOT: ((A + B)′)′ = A + B.
3. A + B gives 0, 1, 1, 1.

</details>

**Q11.** *Class 1, slide 30.* 

![Two AND gates, each with one inverted input, joined by an OR gate](assets/diagrams/class-two-and-or.svg)

Which list gives F for AB = 00, 01, 10, 11, in this order?

- (A) 0, 0, 0, 1
- (B) 0, 1, 1, 0
- (C) 1, 0, 0, 1
- (D) None of these

<details><summary>Show answer</summary>

**(B)** 0, 1, 1, 0

F = A′B + AB′ = A ⊕ B. It is 1 when exactly one input is 1.

</details>

**Q12.** *Class 1, slides 31, 32, 37, 38.* 

![A NOR gate followed by a NOR gate with joined inputs](assets/diagrams/class-nor-nor.svg)

Which gate has the same output as this circuit?

- (A) NOR
- (B) OR
- (C) NAND
- (D) AND

<details><summary>Show answer</summary>

**(B)** OR

NOR followed by NOT is OR: ((A + B)′)′ = A + B.

</details>

**Q13.** *Class 1, slides 33, 34, 39, 40.* 

![A NOR gate, then a NAND gate with joined inputs, then a NOT gate](assets/diagrams/class-nor-nand-not.svg)

This circuit is the same as one

- (A) AND gate
- (B) NAND gate
- (C) NOR gate
- (D) OR gate

<details><summary>Show answer</summary>

**(C)** NOR gate

1. NOR gate: P = (A + B)′.
2. NAND with joined inputs: P′ = A + B.
3. NOT gate: (A + B)′, which is **NOR**.

**Quick way:** two inversions after the first gate cancel each other.

</details>

**Q14.** *Class 1, slides 43, 44.* 

![A and B go inverted into one AND gate and direct into another; an OR gate joins the two](assets/diagrams/class-both-same.svg)

What kind of circuit is this?

- (A) XOR
- (B) XNOR
- (C) AND
- (D) XAND

<details><summary>Show answer</summary>

**(B)** XNOR

F = A′B′ + AB is 1 when the two inputs are equal. That is XNOR, the equality gate. "XAND" is not a standard gate name.

</details>

**Q15.** *Class 1, slides 45, 46.* 

![A NOR gate for X and Y feeds two more NOR gates, one with X and one with Y; an OR gate joins them](assets/diagrams/class-three-nor.svg)

Three NOR gates and a last OR gate work on X and Y. Which operation is it?

- (A) XOR
- (B) XNOR
- (C) NAND
- (D) NOR

<details><summary>Show answer</summary>

**(A)** XOR

1. Middle gate: (X + Y)′ = X′Y′.
2. Upper gate: (X + X′Y′)′ = (X + Y′)′ = X′Y.
3. Lower gate: (Y + X′Y′)′ = (Y + X′)′ = XY′.
4. OR gate: X′Y + XY′ = **X ⊕ Y**.

Every law is named in [The same circuit, every law explained](paper-2/unit-02/01-logic-gates-and-boolean-algebra.md?id=the-same-circuit-every-law-explained).

</details>

## Class 1: Boolean algebra

Slides 67 to 77.

**Q16.** *Class 1, slides 67, 68.* The value of AB + AB′ + A′C + AC does not depend on one letter. Which one?

- (A) A
- (B) B
- (C) C
- (D) It depends on all three

<details><summary>Show answer</summary>

**(B)** B

1. AB + AB′ = A(B + B′) = A
2. A′C + AC = C(A′ + A) = C
3. The answer is A + C, and B is gone.

</details>

**Q17.** *Class 1, slides 69, 70.* A **tautology** is an expression that is always 1. Which of these is a tautology?

- (A) x
- (B) (x′ + x′)·y
- (C) x + y′ + x′
- (D) xy + x′

<details><summary>Show answer</summary>

**(C)** x + y′ + x′

x + x′ = 1, and 1 + y′ = 1. The last option fails for x = 1, y = 0: 0 + 0 = 0.

</details>

**Q18.** *Class 1, slide 71.* 

![Five NAND gates; two of them have joined inputs](assets/diagrams/class-five-nand.svg)

What is F?

- (A) A + B
- (B) A′B′ + AB
- (C) A′B + AB′
- (D) A′B + B′

<details><summary>Show answer</summary>

**(C)** A′B + AB′

1. The two gates with joined inputs give A′ and B′.
2. The two middle gates give (A′B)′ and (AB′)′.
3. The last NAND: ((A′B)′·(AB′)′)′ = **A′B + AB′**, by De Morgan.

</details>

**Q19.** *Class 1, slides 72, 73.* Simplify AB + A(B + C) + B(B + C).

- (A) A + BC
- (B) AC
- (C) C + AB
- (D) B + AC

<details><summary>Show answer</summary>

**(D)** B + AC

1. Open the brackets: AB + AB + AC + BB + BC
2. AB + AB = AB and BB = B (idempotent): AB + AC + B + BC
3. B + AB + BC = B (absorption)
4. Answer: **B + AC**

</details>

**Q20.** *Class 1, slides 74, 75.* A function f is 1 only for xyz = 010, 101 and 111. Which expression is it?

- (A) x′yz′ + xy′z + x′y′z′
- (B) x′y′z′ + xy′z + xyz′
- (C) x′yz′ + xy′z + xyz
- (D) None of these

<details><summary>Show answer</summary>

**(C)** x′yz′ + xy′z + xyz

1. Write 0 as an inverted letter and 1 as a plain letter.
2. 010 → x′yz′, 101 → xy′z, 111 → xyz
3. Join them with OR.

It can be shortened further: xy′z + xyz = xz, so f = x′yz′ + xz.

</details>

**Q21.** *Class 1, slides 76, 77.* What is 4AC0 ⊕ B53F in hexadecimal?

- (A) AACB
- (B) 0000
- (C) FFFF
- (D) ABCD

<details><summary>Show answer</summary>

**(C)** FFFF

1. 4AC0 = 0100 1010 1100 0000
2. B53F = 1011 0101 0011 1111
3. Every pair of bits differs, so every result bit is 1: **FFFF**

</details>

## Class 1: circuits and computers

Slides 91 to 112.

**Q22.** *Class 1, slides 91, 92.* 

![A chip with one data input D, select inputs S0 and S1, an enable input with a small circle, and four outputs with small circles](assets/diagrams/class-device.svg)

What is this chip most likely to be?

- (A) Comparator
- (B) Multiplexer
- (C) Inverter
- (D) Demultiplexer

<details><summary>Show answer</summary>

**(D)** Demultiplexer

One data input goes to one of four outputs, and S₁ S₀ choose which one. A multiplexer would have many data inputs and one output.

</details>

**Q23.** *Class 1, slides 93, 94.* Match each circuit with its lines.

| | List I | | List II |
|---|---|---|---|
| **A** | Decoder | **I** | 1 line to 2ⁿ lines |
| **B** | Multiplexer | **II** | n lines to 2ⁿ lines |
| **C** | Demultiplexer | **III** | 2ⁿ lines to 1 line |
|  |  | **IV** | 2ⁿ lines to 2ⁿ⁻¹ lines |

- (A) A-II, B-I, C-III
- (B) A-II, B-III, C-I
- (C) A-II, B-I, C-IV
- (D) A-IV, B-II, C-I

<details><summary>Show answer</summary>

**(B)** A-II, B-III, C-I

Decoder: n to 2ⁿ. Multiplexer: many to one. Demultiplexer: one to many.

</details>

**Q24.** *Class 1, slides 95, 96.* Match each circuit with its work.

| | List I | | List II |
|---|---|---|---|
| **A** | Controlled inverter | **I** | Adds 3 bits |
| **B** | Full adder | **II** | Adds two binary numbers |
| **C** | Half adder | **III** | Passes a word or its 1’s complement |
| **D** | Binary adder | **IV** | Adds 2 bits |

- (A) A-III, B-II, C-IV, D-I
- (B) A-II, B-IV, C-I, D-III
- (C) A-III, B-IV, C-I, D-II
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-I, C-IV, D-II

A half adder adds 2 bits. A full adder also adds the carry, so 3 bits. A binary adder joins several of them for whole numbers.

</details>

**Q25.** *Class 1, slides 108, 109.* Which computer joins the abilities of an analog and a digital computer?

- (A) Analog computer
- (B) Digital computer
- (C) Hybrid computer
- (D) None of these

<details><summary>Show answer</summary>

**(C)** Hybrid computer

The analog part measures and the digital part calculates. An ICU monitor is an example.

</details>

**Q26.** *Class 1, slide 110.* Which computer is usually used for weather forecasts and large scientific work?

- (A) Mainframe
- (B) Supercomputer
- (C) Personal computer
- (D) Minicomputer

<details><summary>Show answer</summary>

**(B)** Supercomputer

A forecast needs a huge number of calculations in a short time. A mainframe is made for very many transactions instead, as in a bank.

</details>

**Q27.** *Class 1, slides 111, 112.* Which computer was generally used in small businesses and scientific laboratories?

- (A) Mainframe
- (B) Supercomputer
- (C) Personal computer
- (D) Minicomputer

<details><summary>Show answer</summary>

**(D)** Minicomputer

A minicomputer, such as the PDP-11, served a department or a laboratory. Today small servers and PCs do this work, but the expected answer is minicomputer.

</details>

## Class 2: circuits, registers and multiplexers

Slides 1 to 95.

**Q28.** *Class 2, slides 1, 2.* Which expression gives the carry of a half adder?

- (A) A ⊕ B
- (B) A OR B
- (C) (A AND B) ⊕ Cin
- (D) A AND B

<details><summary>Show answer</summary>

**(D)** A AND B

A carry comes only from 1 + 1, so C = AB. The sum is A ⊕ B. A half adder has no Cin.

</details>

**Q29.** *Class 2, slides 3, 4.* How many input lines and output lines does an encoder have, in this order?

- (A) 2ⁿ, n
- (B) n², 2
- (C) n, 2ⁿ
- (D) n, n²

<details><summary>Show answer</summary>

**(A)** 2ⁿ, n

An encoder writes the number of the active input in n bits. A decoder is the opposite: n in, 2ⁿ out.

</details>

**Q30.** *Class 2, slides 65, 66.* Read these statements about how a processor carries out an instruction.

- **P.** The program counter keeps the address of the next instruction
- **Q.** The instruction register keeps the instruction that is to be carried out
- **R.** The memory address register translates addresses
- **S.** The data register does operations on the data
- **T.** The clock produces the control signals that are needed

Which are true?

- (A) P and Q only
- (B) R and S only
- (C) P, Q and T only
- (D) Q, R and S only

<details><summary>Show answer</summary>

**(C)** P, Q and T only

MAR only holds an address; the MMU translates. DR only holds data; the ALU works on it.

**Be careful with T.** The answer marked in the class accepts it. More exactly, the **control unit** makes the control signals, and the clock gives their timing.

</details>

**Q31.** *Class 2, slides 67, 68.* R1 = 1010 and R2 = 1100. What do they hold after R1 ← R1 ⊕ R2?

- (A) R1 = 1010, R2 = 1100
- (B) R1 = 0110, R2 = 1100
- (C) R1 = 0110, R2 = 0110
- (D) R1 = 1010, R2 = 0110

<details><summary>Show answer</summary>

**(B)** R1 = 0110, R2 = 1100

1. 1010 ⊕ 1100 = 0110, and it goes to R1.
2. R2 is only read, so it stays 1100.

This is called **selective complement**: bits of R1 flip where R2 has 1.

</details>

**Q32.** *Class 2, slide 69.* What does R3 ← R1 + R2′ + 1 mean?

- (A) R1 plus the 2’s complement of R2 goes to R3
- (B) R1 plus R2, increased by 1, goes to R3
- (C) R1 plus the 1’s complement of R2 goes to R3
- (D) R1 plus R2 goes to R3

<details><summary>Show answer</summary>

**(A)** R1 plus the 2’s complement of R2 goes to R3

R2′ is the 1’s complement, and R2′ + 1 is the 2’s complement. So this is the subtraction **R1 − R2**.

</details>

**Q33.** *Class 2, slides 87, 88.* A 2-to-1 multiplexer has A = 0 on input 0 and B = 1 on input 1. The select line is S = 1. What is the output?

- (A) 0
- (B) 1
- (C) It depends on the enable line
- (D) It cannot be found

<details><summary>Show answer</summary>

**(B)** 1

S = 1 sends input 1 to the output, and that is B = 1.

</details>

**Q34.** *Class 2, slides 89, 90.* Where is a multiplexer used?

- (A) Control of a data bus
- (B) Memory addressing
- (C) Parallel to serial conversion
- (D) All of these

<details><summary>Show answer</summary>

**(D)** All of these

It chooses the register for the bus, sends row and column addresses over the same DRAM pins, and sends bits one after another.

</details>

**Q35.** *Class 2, slide 91.* Which logic family uses the least power?

- (A) ECL
- (B) MOS
- (C) TTL
- (D) CMOS

<details><summary>Show answer</summary>

**(D)** CMOS

In CMOS almost no current flows while nothing changes. ECL is the fastest of the four in most textbooks, but it uses the most power.

</details>

**Q36.** *Class 2, slide 92.* 

![A 64 by 1 multiplexer with inputs I0 to I63 and selection lines S5 to S0](assets/diagrams/class-mux-64.svg)

Which selection lines S₅ … S₀ send I₁₄ to the output?

- (A) 001111
- (B) 110000
- (C) 111100
- (D) 001110

<details><summary>Show answer</summary>

**(D)** 001110

64 = 2⁶, so write 14 in 6 bits: 8 + 4 + 2 = 001110.

</details>

**Q37.** *Class 2, slide 93.* Put these in order from the smallest to the largest capacity: **P** L3 cache, **Q** L1 cache, **R** CPU registers, **S** L2 cache.

- (A) R, S, Q, P
- (B) R, P, Q, S
- (C) R, Q, S, P
- (D) P, R, S, Q

<details><summary>Show answer</summary>

**(C)** R, Q, S, P

Registers, then L1, L2, L3. Size grows as we move away from the CPU.

</details>

**Q38.** *Class 2, slide 94.* 

![An 8 by 1 multiplexer with inputs I0 to I7 and selection lines S2, S1 and S0](assets/diagrams/class-mux-8.svg)

Which selection lines S₂ S₁ S₀ send I₆ to the output?

- (A) 001
- (B) 100
- (C) 110
- (D) 111

<details><summary>Show answer</summary>

**(C)** 110

6 = 4 + 2, which is 110 in 3 bits.

</details>

**Q39.** *Class 2, slide 95.* What does this program print?

```c
#include <stdio.h>
int main() {
    int i;
    for (i = 0; i++ < 10; )
        printf("%d", i++);
    return 0;
}
```

- (A) 0123456789
- (B) 12345678
- (C) 13579
- (D) 2468

<details><summary>Show answer</summary>

**(C)** 13579

1. Test 0 < 10, then i becomes 1. It prints 1, then i becomes 2.
2. Test 2 < 10, then i becomes 3. It prints 3, then i becomes 4.
3. In the same way it prints 5, 7 and 9.
4. Then i is 10, and 10 < 10 is false. The loop ends.

The value i goes up twice in each round.

</details>

## Class 2: memory and units

Slides 124 to 163.

**Q40.** *Class 2, slides 124, 125.* Read these statements.

- **P.** DRAM must be refreshed because it keeps bits in capacitors
- **Q.** SRAM needs no refresh because it uses flip-flops, not capacitors
- **R.** DRAM is faster than SRAM because it is used less often
- **S.** DRAM suits main memory better because more bits fit on a chip

Which answer is right?

- (A) All four are true
- (B) P, Q and S are true; R is false
- (C) Only P and Q are true
- (D) P and S are true; Q and R are false

<details><summary>Show answer</summary>

**(B)** P, Q and S are true; R is false

R is false: SRAM is faster. DRAM wins on size and price, so it is used for main memory.

</details>

**Q41.** *Class 2, slides 126, 127.* Which is the basic unit for the CPU, the cache and the main memory, in this order?

- (A) Block, word, page
- (B) Word, block, page
- (C) Page, word, block
- (D) Block, page, word

<details><summary>Show answer</summary>

**(B)** Word, block, page

The CPU works on a word, the cache is filled block by block, and main memory is managed in pages.

</details>

**Q42.** *Class 2, slides 128, 129.* A computer has a 16-bit address and data bus. Its RAM chips are 4K × 8 bits. How many chips give 64 KB?

- (A) 32
- (B) 16
- (C) 64
- (D) 8

<details><summary>Show answer</summary>

**(B)** 16

1. One chip holds 4K × 1 byte = 4 KB.
2. 64 ÷ 4 = **16 chips**.

**Trap:** the 16-bit data bus does not change the number. It only makes two chips work side by side.

</details>

**Q43.** *Class 2, slides 130, 131.* Virtual addresses have 32 bits and a page is 4 KB. The TLB has 128 entries and is 4-way set associative. What is the smallest size of its tag?

- (A) 13 bits
- (B) 20 bits
- (C) 11 bits
- (D) 15 bits

<details><summary>Show answer</summary>

**(D)** 15 bits

1. Page offset: 4 KB = 2¹², so 12 bits.
2. Page number: 32 − 12 = 20 bits.
3. Sets: 128 ÷ 4 = 32 = 2⁵, so 5 bits.
4. Tag: 20 − 5 = **15 bits**.

</details>

**Q44.** *Class 2, slides 132, 133, 157, 158.* How many 32K × 1 RAM chips are needed for 256 KB?

- (A) 8
- (B) 128
- (C) 64
- (D) 32

<details><summary>Show answer</summary>

**(C)** 64

(256K × 8 bits) ÷ (32K × 1 bit) = 8 × 8 = **64**. The first 8 is for the size, and the second 8 is for the bits in a byte.

</details>

**Q45.** *Class 2, slides 134, 135.* The last address of a memory that starts at 0000 is FFFF. How many boxes does it have?

- (A) 32K
- (B) 16K
- (C) 64K
- (D) 1K

<details><summary>Show answer</summary>

**(C)** 64K

FFFF is 65,535. Counting starts at 0, so there are 65,536 = 2¹⁶ = 64K boxes.

</details>

**Q46.** *Class 2, slides 136, 137.* In powers of 2, how many gigabytes are in 1 terabyte and in 1 exabyte?

- (A) 2¹⁰ and 2¹⁶
- (B) 2¹⁰ and 2²⁰
- (C) 2¹⁰ and 2²⁴
- (D) 2¹⁰ and 2³⁰

<details><summary>Show answer</summary>

**(D)** 2¹⁰ and 2³⁰

GB → TB → PB → EB. TB is one step (2¹⁰) and EB is three steps (2³⁰).

</details>

**Q47.** *Class 2, slides 138, 139.* Put these in order from the fastest to the slowest: **P** hard disk, **Q** main memory, **R** CD-ROM, **S** CPU registers, **T** cache.

- (A) S, T, P, Q, R
- (B) P, R, Q, S, T
- (C) T, S, Q, P, R
- (D) S, T, Q, P, R

<details><summary>Show answer</summary>

**(D)** S, T, Q, P, R

Registers, cache, RAM, hard disk, CD-ROM.

</details>

**Q48.** *Class 2, slides 140, 141, 142.* In SI units, one exabyte is

- (A) 10¹⁸ bytes
- (B) 1 zettabyte ÷ 1000
- (C) 1 petabyte × 1000
- (D) All of these

<details><summary>Show answer</summary>

**(D)** All of these

PB = 10¹⁵, EB = 10¹⁸ and ZB = 10²¹ bytes. Each step is 1000.

</details>

**Q49.** *Class 2, slides 143, 144.* Put these in order of growing access time: **P** SSD, **Q** optical disc, **R** DRAM, **S** SRAM, **T** registers.

- (A) S, R, P, Q, T
- (B) Q, S, R, P, T
- (C) P, T, Q, S, R
- (D) T, S, R, P, Q

<details><summary>Show answer</summary>

**(D)** T, S, R, P, Q

Growing access time means from the fastest to the slowest: registers, SRAM, DRAM, SSD, optical disc.

</details>

**Q50.** *Class 2, slides 145, 146.* A page is found in main memory 40% of the time, and this takes 15 ns. Otherwise it is read from secondary memory in 120 ns. What is the average access time?

- (A) 105 ns
- (B) 68 ns
- (C) 75 ns
- (D) 78 ns

<details><summary>Show answer</summary>

**(D)** 78 ns

0.4 × 15 + 0.6 × 120 = 6 + 72 = **78 ns**.

Here 120 ns is taken as the whole time of a miss. The number is only for practice: a real disk is far slower.

</details>

**Q51.** *Class 2, slides 147, 148.* How many address lines does an 8 KB memory chip need?

- (A) 8
- (B) 13
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(B)** 13

8 KB = 2³ × 2¹⁰ = 2¹³ boxes of one byte, so 13 address lines. It also has 8 data lines.

</details>

**Q52.** *Class 2, slides 149, 150.* Each memory word has 4 bytes, and an address of a word has 16 bits. How large is the memory in bytes?

- (A) 2¹⁵
- (B) 2¹⁸
- (C) 2⁸
- (D) None of these

<details><summary>Show answer</summary>

**(B)** 2¹⁸

2¹⁶ words × 2² bytes = 2¹⁸ bytes, which is 256 KB.

</details>

**Q53.** *Class 2, slides 151, 152.* Main memory takes 250 ns. A cache with a 90% hit ratio brings the average down to 34 ns. How fast is the cache?

- (A) 10 ns
- (B) 12 ns
- (C) 15 ns
- (D) 20 ns

<details><summary>Show answer</summary>

**(A)** 10 ns

1. 34 = 0.9 × c + 0.1 × 250
2. 34 − 25 = 9 = 0.9 × c
3. c = **10 ns**

Here a miss is taken to cost 250 ns in total.

</details>

**Q54.** *Class 2, slides 153, 154.* How many 128 × 8 RAM chips give 2048 bytes?

- (A) 2
- (B) 8
- (C) 4
- (D) 16

<details><summary>Show answer</summary>

**(D)** 16

One chip holds 128 bytes, and 2048 ÷ 128 = 16.

</details>

**Q55.** *Class 2, slides 155, 156.* How many 1024 × 1 RAM chips give 16 KB?

- (A) 8
- (B) 16
- (C) 1024
- (D) 128

<details><summary>Show answer</summary>

**(D)** 128

16 chips for the size and 8 for the bits in a byte: 16 × 8 = 128.

</details>

**Q56.** *Class 2, slides 159, 160, 161.* Match each memory with its description.

| | List I | | List II |
|---|---|---|---|
| **A** | Dynamic RAM | **I** | Non-volatile, and the user can program it |
| **B** | PROM | **II** | Non-volatile store for digital data, with random access |
| **C** | Hard disk | **III** | Each cell has one capacitor and one transistor |
| **D** | Static RAM | **IV** | Keeps its data as long as it has power |

- (A) A-III, B-I, C-IV, D-II
- (B) A-III, B-II, C-I, D-IV
- (C) A-III, B-IV, C-I, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-III, B-I, C-II, D-IV

Start with the sure ones: DRAM is the capacitor cell and static RAM keeps its data while powered. PROM is the one that can be programmed.

Most books call a hard disk **direct access**, not fully random, but this is the best match here.

</details>

**Q57.** *Class 2, slides 162, 163.* **Statement I.** A buffer is not a part of RAM or of the disk that holds input and output on its way.

**Statement II.** Putting items in a buffer, so that the right device can take them when needed, is called spooling.

- (A) Both are true, and II explains I
- (B) Both are true, but II does not explain I
- (C) I is true and II is false
- (D) I is false and II is true

<details><summary>Show answer</summary>

**(D)** I is false and II is true

A buffer **is** such an area, so I is false. II is accepted as the meaning of spooling. See [the difference](paper-2/unit-05/08-storage-and-files.md?id=buffer-and-spooling-the-difference).

</details>

## Slide list

Find a question by its slide number. Slides that are not here have notes and no question.

### Class 1

| Slides | Question |
|---|---|
| 14 | 1 |
| 15 | 2 |
| 17, 18 | 3 |
| 19, 20 | 4 |
| 21, 22 | 5 |
| 23, 24, 41, 42 | 6 |
| 25, 26, 35, 36 | 7 |
| 27 | 8 |
| 28 | 9 |
| 29, 47 | 10 |
| 30 | 11 |
| 31, 32, 37, 38 | 12 |
| 33, 34, 39, 40 | 13 |
| 43, 44 | 14 |
| 45, 46 | 15 |
| 67, 68 | 16 |
| 69, 70 | 17 |
| 71 | 18 |
| 72, 73 | 19 |
| 74, 75 | 20 |
| 76, 77 | 21 |
| 91, 92 | 22 |
| 93, 94 | 23 |
| 95, 96 | 24 |
| 108, 109 | 25 |
| 110 | 26 |
| 111, 112 | 27 |

### Class 2

| Slides | Question |
|---|---|
| 1, 2 | 28 |
| 3, 4 | 29 |
| 65, 66 | 30 |
| 67, 68 | 31 |
| 69 | 32 |
| 87, 88 | 33 |
| 89, 90 | 34 |
| 91 | 35 |
| 92 | 36 |
| 93 | 37 |
| 94 | 38 |
| 95 | 39 |
| 124, 125 | 40 |
| 126, 127 | 41 |
| 128, 129 | 42 |
| 130, 131 | 43 |
| 132, 133, 157, 158 | 44 |
| 134, 135 | 45 |
| 136, 137 | 46 |
| 138, 139 | 47 |
| 140, 141, 142 | 48 |
| 143, 144 | 49 |
| 145, 146 | 50 |
| 147, 148 | 51 |
| 149, 150 | 52 |
| 151, 152 | 53 |
| 153, 154 | 54 |
| 155, 156 | 55 |
| 159, 160, 161 | 56 |
| 162, 163 | 57 |
