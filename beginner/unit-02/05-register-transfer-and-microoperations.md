# Register transfer and microoperations

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Tiny steps that move and change data inside the processor: bus transfers, arithmetic, logic and shift steps*

**In this lesson:** the basics; Register transfer language; Common bus with multiplexers and three-state buffers; Arithmetic micro-operations; Logic micro-operations and their uses; Shift micro-operations, worked.

**Exam weight:** 2 questions in 2 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

A **register** is a tiny, very fast box inside the processor that holds one number. A **microoperation** is one small step done on registers in one clock tick.

We write R2 ← R1, which means "copy R1 into R2". R1 keeps its value. A condition is written before a colon: P: R2 ← R1 means "do this only when P is 1".

- **Bus:** a shared set of wires, like a common road. Only one register may send at a time. A bus can be built from multiplexers or from **three-state buffers**.
- **Memory read:** DR ← M[AR]. AR holds the address (which box) and DR receives the data (what is inside).
- **Memory write:** M[AR] ← R1.
- **Arithmetic steps:** add, subtract (R1 + R2′ + 1), increment, decrement.
- **Logic steps:** work bit by bit. AND with 0 clears a bit (mask), OR with 1 sets it, XOR with 1 flips it.
- **Shift steps:** a **logical shift** fills with 0. A **circular shift** brings the lost bit back to the other end. An **arithmetic shift** keeps the sign.

**Worked example.** Shift 0110 (6) left by one: 1100 = 12. A left shift doubles. Shift 0110 right by one: 0011 = 3. A right shift halves.

**Worked example.** Bus for 8 registers of 16 bits each: you need 16 multiplexers (one per bit), each 8-to-1 (one input per register).

**Exam tip.** An arithmetic left shift overflows if the sign bit changes.

**Quick check.** R1 = 1010. What is R1 after XOR with 1111?

<details>
<summary>Show the answer</summary>

0101. Every bit flips.

</details>

## Register transfer language

This is a short way to write what the hardware does in one clock tick.

| Written | Means |
|---|---|
| R2 ← R1 | Copy R1 into R2 |
| P: R2 ← R1 | Copy only if P = 1 |
| R1 ← R2, R3 ← R4 | Both in the same tick |
| DR ← M[AR] | Read memory at the address in AR |
| R1(0-7) | The lower 8 bits of R1 |

**Worked example.** Swap R1 and R2: write R1 ← R2, R2 ← R1 in one tick. Both read the old values at the start of the tick, so no third register is needed.

## Common bus with multiplexers and three-state buffers

If each of 8 registers had wires to every other, there would be far too many. A **common bus** shares one set.

- **With multiplexers:** for k registers of n bits, use n multiplexers of size k-to-1.
- **With three-state buffers:** an output can be 0, 1 or **high impedance**, which means "disconnected". A decoder allows only one register to speak.

**Worked example.** 16 registers of 32 bits: 32 multiplexers, each 16-to-1, with 4 select lines.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q83.

## Arithmetic micro-operations

One **adder-subtractor** circuit does several jobs, depending on what is sent to its second input.

| Second input | Carry in | Result |
|---|---|---|
| B | 0 | A + B |
| B′ | 1 | A − B |
| 0 | 1 | A + 1 (increment) |
| all 1s | 0 | A − 1 (decrement) |
| 0 | 0 | A (copy) |

## Logic micro-operations and their uses

With two bits there are 16 possible logic operations. The useful ones, with A = 1010:

| Use | Operation | B | Result |
|---|---|---|---|
| Set some bits | A ∨ B | 1100 | 1110 |
| Flip some bits | A ⊕ B | 1100 | 0110 |
| Clear where B is 1 | A ∧ B′ | 1100 | 0010 |
| Mask: keep where B is 1 | A ∧ B | 1100 | 1000 |
| Clear all | A ⊕ A | | 0000 |

## Shift micro-operations, worked

Take R = 1001 0110.

| Shift | Result | What comes in |
|---|---|---|
| Logical left | 0010 1100 | 0 |
| Logical right | 0100 1011 | 0 |
| Circular left | 0010 1101 | The bit that fell off |
| Arithmetic right | 1100 1011 | A copy of the sign bit |

An arithmetic right shift divides by 2 and keeps the sign.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q7.

---

[Previous: Data representation](../unit-02/04-data-representation.md) · [Next: Basic computer organization](../unit-02/06-basic-computer-organization.md)
