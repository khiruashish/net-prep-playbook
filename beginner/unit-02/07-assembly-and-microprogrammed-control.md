# Assembly and microprogrammed control

[Back to Unit 2 lessons](../unit-02.md) · [Detailed notes for this unit](../../paper-2/02-computer-system-architecture.md)

*Short word codes for machine instructions, and control signals stored as small programs*

**In this lesson:** the basics; A complete assembly program with a loop; How a two-pass assembler works; Subroutines; Input-output programming; Control memory and address sequencing; Horizontal and vertical microinstructions, worked.

## The basics

**Machine language** is only 0s and 1s. **Assembly language** replaces those with short words, such as ADD, LDA (load) and STA (store). A program called an **assembler** changes it back to machine code.

**Worked example.** Add two numbers in a simple assembly language: LDA A (load A), ADD B (add B), STA C (store the answer in C), HLT (stop).

- A **label** is a name for a memory place.
- A **pseudo-instruction** (such as ORG or END) guides the assembler and does not become machine code.
- A **two-pass assembler** first notes where each label is, then translates. It needs two passes because a label may be used before it is defined.

**Microprogrammed control.** Every machine instruction needs several tiny control signals. We can store those signals as rows in a **control memory**. One row is a **microinstruction**, and a full list for one instruction is a **microprogram**.

- **Horizontal format:** one bit per signal. Wide, fast, many signals at once.
- **Vertical format:** signals are encoded. Narrow, but needs a decoder and is slower.

**Worked example.** 64 signals of which only one is active at a time: horizontal needs 64 bits, vertical needs 6 bits, because 2⁶ = 64.

**Exam tip.** Control memory is usually ROM. The part that picks the next microinstruction is called the **microprogram sequencer**.

**Quick check.** Which control unit is easier to change later?

<details>
<summary>Show the answer</summary>

Microprogrammed, because you only change what is stored.

</details>

## A complete assembly program with a loop

This adds 10 numbers stored from place A, in the teaching computer's style.

```text
      LDA ADS     / load the address of the first number
      STA PTR     / keep it as a pointer
      LDA NBR     / load -10
      STA CTR     / use it as a counter
      CLA         / total = 0
LOP,  ADD PTR I   / add the number the pointer shows
      ISZ PTR     / move the pointer
      ISZ CTR     / count up; skip the next line at 0
      BUN LOP     / go back
      STA SUM     / store the total
      HLT
```

The counter starts at −10 and goes up, because the machine has "add 1 and skip if zero".

## How a two-pass assembler works

**Pass 1** reads the program and notes the address of each label in a **symbol table**. It counts places with a **location counter**. **Pass 2** reads it again and writes the machine code, using the table.

**Worked example.** A jump to label END on line 2 is unknown at first. After pass 1 the table says END = 105, so pass 2 can fill it in.

## Subroutines

A **subroutine** is a block of code used from many places, such as "print a character". Calling it must save the **return address**. Simple machines store it at the start of the subroutine; modern ones push it on a **stack**, which also allows a subroutine to call itself.

**Passing data (parameters):** in registers (fast), in memory places after the call, or on the stack.

## Input-output programming

A program waits for a **flag** that says "a character is ready".

```text
CIF,  SKI        / skip the next line if input is ready
      BUN CIF    / not ready: check again
      INP        / read the character
      OUT        / show it
      STA CHR    / store it
```

This waiting loop is **programmed I/O**. The better way is an interrupt.

## Control memory and address sequencing

The **control memory** holds microinstructions. The **control address register** holds the address of the next one. That address comes from one of four places:

- The next row (+1)
- A branch, if some condition is true
- **Mapping:** the opcode is changed into the address of its microprogram
- A return from a micro-subroutine

**Worked example.** If the opcode has 4 bits and each microprogram has 4 rows, the mapping 0-opcode-00 gives a 7-bit address. Opcode 1011 starts at 0101100 = 44.

## Horizontal and vertical microinstructions, worked

**Worked example.** A machine has 3 groups of signals with 10, 20 and 30 signals, and at most one from each group is active. **Horizontal:** 60 bits. **Vertical:** each group is encoded with room for "none": 4 + 5 + 5 = 14 bits, because 11 ≤ 16, 21 ≤ 32 and 31 ≤ 32.

Horizontal is wide but quick. Vertical is narrow but needs decoders.

---

[Previous: Basic computer organization](../unit-02/06-basic-computer-organization.md) · [Next: Central processing unit](../unit-02/08-central-processing-unit.md)
