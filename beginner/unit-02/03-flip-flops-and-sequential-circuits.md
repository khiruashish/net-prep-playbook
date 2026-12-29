# Flip-flops and sequential circuits

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Circuits that remember: registers, shift registers, counters, memory units*

**In this lesson:** the basics; Latch and flip-flop; Excitation tables and conversion; Designing a sequential circuit; Shift registers, worked; Counters, worked; Memory unit: address and data lines; Designing a down counter with JK flip-flops; Set-up time, hold time and clock speed; Joining counters.

**Exam weight:** 11 questions in 7 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Latch and flip-flop

A **latch** listens the whole time its control is on, like an open window. A **flip-flop** listens only at the clock's edge, like a camera shutter. The simplest latch is two NOR gates, each feeding the other.

| S | R | Next Q | Meaning |
|---|---|---|---|
| 0 | 0 | Q | Keep |
| 0 | 1 | 0 | Reset |
| 1 | 0 | 1 | Set |
| 1 | 1 | ? | Not allowed |

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q5.

## Excitation tables and conversion

An ordinary table says "with this input, what happens?". An **excitation table** asks the reverse: "I want this change, so what input do I need?". X means either value.

| Q → next Q | S R | D | J K | T |
|---|---|---|---|---|
| 0 → 0 | 0 X | 0 | 0 X | 0 |
| 0 → 1 | 1 0 | 1 | 1 X | 1 |
| 1 → 0 | 0 1 | 0 | X 1 | 1 |
| 1 → 1 | X 0 | 1 | X 0 | 0 |

**Conversions:** JK becomes T by joining J = K = T. JK becomes D with J = D, K = D′. D becomes T with D = T ⊕ Q.

## Designing a sequential circuit

1. Draw the **state diagram**: circles are states, arrows are changes.
2. Write the **state table** and remove duplicate states.
3. Give each state a binary code. With s states you need ⌈log₂ s⌉ flip-flops.
4. Use the excitation table and K-maps to find the inputs.
5. Draw the circuit.

**Mealy machine:** the output depends on the state and the input. **Moore machine:** the output depends on the state only.

**Asked in:** [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q40.

## Shift registers, worked

A register moves its bits one place per tick.

**Worked example.** A 4-bit register holds 1011. Shift right with 0 coming in: 0101, then 0010, then 0001, then 0000. After 4 ticks all four old bits have left.

| Type | In | Out |
|---|---|---|
| SISO | One by one | One by one |
| SIPO | One by one | All together |
| PISO | All together | One by one |
| PIPO | All together | All together |

SIPO and PISO change serial data to parallel and back, as in USB devices.

## Counters, worked

**Worked example.** A 3-bit counter goes 000, 001, 010, 011, 100, 101, 110, 111 and back to 000.

A **mod-n counter** has n states. Joining counters multiplies: mod-6 then mod-10 gives mod-60, as in a clock.

**Worked example.** Ripple counter with 4 flip-flops of 10 ns each: worst delay 40 ns, so the highest clock rate is 1/40 ns = 25 MHz. A synchronous counter waits for only one flip-flop and some gates.

**Ring counter (4 bits):** 1000, 0100, 0010, 0001. **Johnson counter (4 bits):** 0000, 1000, 1100, 1110, 1111, 0111, 0011, 0001: 8 states.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q7; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q53.

## Memory unit: address and data lines

Memory is a long row of numbered boxes. With k **address lines** you can name 2ᵏ boxes. The number of **data lines** is the bits in each box.

**Worked example.** A 1K × 8 memory: 1K = 2¹⁰, so 10 address lines and 8 data lines. It stores 8192 bits.

**Worked example.** To build 4K × 8 from 1K × 4 chips: (4 ÷ 1) × (8 ÷ 4) = **8 chips**. A 2-to-4 decoder chooses the row of chips.

**RAM** can be read and written. **ROM** is read only. **PROM** is written once, **EPROM** is erased by ultraviolet light, and **EEPROM / flash** is erased electrically (pen drives).

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q19, Q49; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q6.

## Designing a down counter with JK flip-flops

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

## Set-up time, hold time and clock speed

**Set-up time:** the input must be steady before the clock edge. **Hold time:** and a little after it.

Smallest clock period = flip-flop delay + logic delay + set-up time.

**Worked example.** 5 ns + 12 ns + 3 ns = 20 ns, so at most 50 MHz.

**Metastability:** if the input changes too near the edge, the output may hang between 0 and 1 for a while.

## Joining counters

Counters in a row multiply: mod-5 followed by mod-8 has **40** states. The output frequency is the input ÷ 40.

**JK is called the universal flip-flop,** because it can be turned into SR, D and T.

**Combinational:** present input only. **Sequential:** present input and stored state.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q15; [June 2026](../../previous-papers/sessions/june-2026.md) Q72.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q8: JK inputs of a 3-bit down counter.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q92: RS flip-flop: when is the state unchanged?
- Q94: Two JK flip-flops, the first one's output clocking the second.

---

[Previous: K-maps and combinational circuits](../unit-02/02-k-maps-and-combinational-circuits.md) · [Next: Data representation](../unit-02/04-data-representation.md)
