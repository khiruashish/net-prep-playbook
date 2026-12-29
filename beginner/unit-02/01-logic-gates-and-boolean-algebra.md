# Logic gates and Boolean algebra

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*AND, OR, NOT, NAND, NOR, XOR, XNOR and their laws*

**In this lesson:** the basics; Gates with more than two inputs; Building other gates from NAND; Integrated circuits and logic families.

## The basics

A computer is made of millions of tiny switches. Each switch is off or on. We write off as **0** and on as **1**. One 0 or 1 is a **bit**. Numbers, letters, photos and songs are all stored as long rows of bits.

**Counting with 0 and 1.** In 235 the places are worth 100, 10 and 1. In binary the places are worth 8, 4, 2 and 1. So 1011 means 8 + 0 + 2 + 1 = 11.

You can press the switches yourself in the [logic lab](logic-lab.html ':ignore').

### The seven logic gates

A **logic gate** takes one or two bits in and gives one bit out. A **truth table** lists every possible input with its output. With n inputs it has 2ⁿ rows.

#### AND: A·B

![AND gate symbol](../../assets/diagrams/gate-and.svg)

1 only when both inputs are 1. **Example:** A bank locker that needs your key and the bank’s key.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **1** |

#### OR: A + B

![OR gate symbol](../../assets/diagrams/gate-or.svg)

1 when at least one input is 1. **Example:** A doorbell with a front button and a back button.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **1** |

#### NOT: A′

![NOT gate symbol](../../assets/diagrams/gate-not.svg)

The opposite of its one input. **Example:** A fridge light: door closed, light off.

| A | Y |
|---|---|
| 0 | **1** |
| 1 | **0** |

#### NAND: (A·B)′

![NAND gate symbol](../../assets/diagrams/gate-nand.svg)

AND, then flipped. 0 only when both inputs are 1. **Example:** An alarm that is quiet only when both doors are shut.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **0** |

#### NOR: (A + B)′

![NOR gate symbol](../../assets/diagrams/gate-nor.svg)

OR, then flipped. 1 only when both inputs are 0. **Example:** A “room free” sign, lit when neither person is inside.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **0** |

#### XOR: A ⊕ B

![XOR gate symbol](../../assets/diagrams/gate-xor.svg)

1 when the inputs are different. **Example:** A staircase light with a switch upstairs and one downstairs.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **0** |

#### XNOR: A ⊙ B

![XNOR gate symbol](../../assets/diagrams/gate-xnor.svg)

1 when the inputs are the same. **Example:** Checking whether two answers match.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **1** |

**Universal gates.** NAND and NOR are universal: every other gate can be built from only NANDs, or only NORs. NOT from NAND: join both inputs, so (A·A)′ = A′. A NAND followed by that NOT gives AND.

### Boolean algebra

Three signs are enough. **A·B** (or AB) means A AND B. **A + B** means A OR B. **A′** means NOT A. The plus sign is not addition: 1 + 1 = 1, because "yes or yes" is still "yes". Work out brackets first, then NOT, then AND, then OR. The full table of laws is in [Boolean algebra](../../paper-2/unit-01/06-boolean-algebra.md).

**Worked example.** Make A·B + A·B′ smaller.

1. Both parts contain A. Take it out: A·(B + B′).
2. B or not-B is always true, so B + B′ = 1.
3. A·1 = **A**.

We began with two ANDs, an OR and a NOT, and finished with one wire. Fewer gates means a cheaper, faster circuit that uses less power.

**Worked example.** Make A + A′·B smaller.

1. Distribute OR over AND: (A + A′)·(A + B).
2. A + A′ = 1.
3. 1·(A + B) = **A + B**.

**De Morgan's theorem in plain words.** "Not (tea and coffee)" means "no tea, or no coffee", so (A·B)′ = A′ + B′. "Not (tea or coffee)" means "no tea and no coffee", so (A + B)′ = A′·B′. Break the bar and change the sign.

### How to draw a circuit diagram

Take **Y = A·B + C′**. Work from the inside out and draw from left to right.

1. Write the inputs A, B and C on the left.
2. C has a bar, so C goes through a NOT gate.
3. A and B are multiplied, so they enter an AND gate.
4. The plus sign joins the two results in an OR gate.
5. The wire leaving the OR gate is Y.

![Circuit: A and B enter an AND gate, C enters a NOT gate, and both results enter an OR gate that gives Y](../../assets/diagrams/circuit-ab-or-not-c.svg)

**The other way round.** Start at the inputs, write the result on the wire leaving each gate, and carry it to the next gate. The label on the last wire is the expression.

**Exam tip.** De Morgan changes both the letters and the sign. Changing only one of them is the usual wrong option.

**Quick check.** Which gate gives 1 only when its inputs are different?

<details>
<summary>Show the answer</summary>

XOR.

</details>

## Gates with more than two inputs

AND, OR, NAND and NOR extend easily: a 3-input AND gives 1 only when all three are 1. A 3-input **XOR** gives 1 when the number of 1s is **odd**. This is why XOR is used for parity checks.

**Worked example.** A = 1, B = 1, C = 1. XOR: there are three 1s, an odd number, so the output is 1.

## Building other gates from NAND

| Gate | NAND gates needed |
|---|---|
| NOT | 1 |
| AND | 2 |
| OR | 3 |
| XOR | 4 |
| NOR | 4 |
| XNOR | 5 |

With NOR gates, swap the pairs: OR needs 2, AND needs 3, NAND needs 4, XNOR needs 4 and XOR needs 5.

**Worked example.** OR from NAND: A + B = (A′·B′)′. Two NANDs make A′ and B′, and a third joins them.

## Integrated circuits and logic families

An **integrated circuit (IC)** is a small chip holding many gates. Chips are grouped by size: SSI (under about 10 gates), MSI, LSI and VLSI (many thousands or more).

- **TTL:** older standard. **ECL:** very fast, uses much power. **CMOS:** uses very little power when idle, so it is used in phones and computers.
- **Fan-out:** how many gate inputs one output can drive.
- **Propagation delay:** the time a gate takes to react.
- **Noise margin:** how much disturbance is allowed before 0 and 1 are confused.

**Positive logic** treats the high voltage as 1. **Negative logic** treats the low voltage as 1. A positive AND gate is a negative OR gate.

---

[Previous: Optimization](../unit-01/08-optimization.md) · [Next: K-maps and combinational circuits](../unit-02/02-k-maps-and-combinational-circuits.md)
