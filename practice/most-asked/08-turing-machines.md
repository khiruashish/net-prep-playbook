# Practice: Turing machines

[All practice sets](../README.md) · [Read the lesson first](../../beginner/unit-08/04-turing-machines.md)

8 original questions, about 10 minutes. They are not previous-year questions.

**Q1.** *Which class.* A Turing machine halts on every input. The language it accepts is

- (A) Always regular
- (B) Recursive (decidable)
- (C) Recursively enumerable but not recursive
- (D) Not computable

<details><summary>Show answer</summary>

**(B)** Recursive (decidable)

Always halting means that it always answers yes or no.

</details>

**Q2.** *Complement.* L and its complement are both recursively enumerable. Then L is

- (A) Regular
- (B) Context-free
- (C) Recursive
- (D) Not recursive

<details><summary>Show answer</summary>

**(C)** Recursive

Run both machines side by side. One of them must say yes, so there is always an answer.

</details>

**Q3.** *Same power.* Which changes give a Turing machine **more** power than the standard one?

- **A.** Several tapes
- **B.** A tape without end on both sides
- **C.** Non-deterministic moves
- **D.** Several heads on one tape

Options:

- (A) None of them
- (B) B and C only
- (C) A only
- (D) C only

<details><summary>Show answer</summary>

**(A)** None of them

None of them. They can make a machine quicker or easier to build, but it accepts the same languages.

</details>

**Q4.** *Closure.* Recursively enumerable languages are closed under

- **A.** Union
- **B.** Intersection
- **C.** Complement
- **D.** Joining (concatenation)

Options:

- (A) A, B and C only
- (B) A, B and D only
- (C) B only
- (D) A and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

If they were closed under complement, the halting problem could be solved.

</details>

**Q5.** *Chomsky's families.* Order from smallest to largest.

- **A.** Regular
- **B.** Context-sensitive
- **C.** Context-free
- **D.** Recursively enumerable

Options:

- (A) A, C, B, D
- (B) D, C, B, A
- (C) A, B, C, D
- (D) C, D, B, A

<details><summary>Show answer</summary>

**(A)** A, C, B, D

Each family contains the one before it. (For context-free inside context-sensitive, the empty word is treated separately.)

</details>

**Q6.** *One move.* Put one step of a Turing machine in order.

- **A.** Move the head and take the new state
- **B.** Write the new symbol
- **C.** Look up the rule for state and symbol
- **D.** Read the symbol under the head

Options:

- (A) D, B, C, A
- (B) A, D, B, C
- (C) D, C, B, A
- (D) C, A, B, D

<details><summary>Show answer</summary>

**(C)** D, C, B, A

The rule δ(q, a) = (p, b, R) holds all of this in one line.

</details>

**Q7.** *Grammar types.* Match each type with the shape of its rules.

| | List I | | List II |
|---|---|---|---|
| **A** | Type 3 | **I** | The right side is never shorter than the left |
| **B** | Type 2 | **II** | No limits, except a variable on the left |
| **C** | Type 1 | **III** | A → aB or A → a |
| **D** | Type 0 | **IV** | One variable on the left, anything on the right |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-II, B-IV, C-I, D-III
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

Every step to a lower number allows more.

</details>

**Q8.** *Linear bounded automaton.* Read the assertion and the reason, then choose.

- **Assertion A:** No linear bounded automaton accepts {aⁿbⁿcⁿ ∣ n ≥ 1}.
- **Reason R:** A linear bounded automaton may use only as much tape as the input needs.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

It can cross off one a, one b and one c in each round on the same cells, so it does accept the language.

</details>

---

[Next set: Data representation](02-data-representation.md)
