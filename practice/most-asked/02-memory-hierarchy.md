# Practice: Memory hierarchy

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-02/11-memory-hierarchy.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Average time.* A cache answers in 4 ns with a hit rate of 95%. A miss costs 60 ns more. What is the average time?

- (A) 7 ns
- (B) 6.8 ns
- (C) 64 ns
- (D) 5 ns

<details><summary>Show answer</summary>

**(A)** 7 ns

4 + 0.05 × 60 = 7 ns.

</details>

**Q2.** *Address bits.* How many address and data lines has a 64K × 8 memory?

- (A) 16 and 8
- (B) 16 and 3
- (C) 6 and 8
- (D) 64 and 8

<details><summary>Show answer</summary>

**(A)** 16 and 8

64K = 2¹⁶ places, each with 8 bits.

</details>

**Q3.** *Chips.* How many 4K × 4 chips make a 32K × 8 memory?

- (A) 4
- (B) 32
- (C) 8
- (D) 16

<details><summary>Show answer</summary>

**(D)** 16

8 times as many words and 2 times as wide: 8 × 2 = 16.

</details>

**Q4.** *Set-associative.* A 4-way cache has 256 blocks of 16 bytes. Addresses have 24 bits. How many tag bits are there?

- (A) 16
- (B) 14
- (C) 12
- (D) 10

<details><summary>Show answer</summary>

**(B)** 14

256/4 = 64 sets: 6 bits. Offset: 4 bits. 24 − 6 − 4 = 14.

</details>

**Q5.** *Mapping.* Match each way of placing blocks with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Direct | **I** | Any line, needs many comparators |
| **B** | Fully associative | **II** | Exactly one possible line |
| **C** | Set-associative | **III** | Memory is updated when the line leaves |
| **D** | Write-back | **IV** | Any line inside one set |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-I, C-IV, D-III
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

The last one is a way of writing, not of placing.

</details>

**Q6.** *Speed.* Order these from quickest to slowest.

- **A.** Main memory
- **B.** Magnetic disk
- **C.** L1 cache
- **D.** Register

Options:

- (A) D, B, A, C
- (B) D, C, B, A
- (C) A, C, B, D
- (D) D, C, A, B

<details><summary>Show answer</summary>

**(D)** D, C, A, B

The quicker a memory is, the smaller and dearer it is.

</details>

**Q7.** *RAM and ROM.* Which statements are true?

- **A.** DRAM must be refreshed
- **B.** SRAM is quicker than DRAM
- **C.** DRAM needs more transistors for each bit than SRAM
- **D.** EEPROM keeps its data without power

Options:

- (A) B only
- (B) D only
- (C) A, B and D only
- (D) A and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

A DRAM bit needs one transistor and a capacitor. An SRAM bit needs about six transistors.

</details>

**Q8.** *Locality.* Read the assertion and the reason, then choose.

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

---

[Next set: Problem solving and search](10-problem-solving-and-search.md)
