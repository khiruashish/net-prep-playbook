# Theory of computation basics

[Unit 8: Theory of Computation and Compilers](../08-theory-of-computation-compilers.md)

*What can a machine compute? Alphabets, strings, languages, countable sets*

**Exam weight:** 0 questions in 0 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Theory of computation** asks: what can a machine solve at all?

```mermaid
flowchart TD
  N0["Alphabet: 0, 1"] --> N1
  N1["String: 0110"] --> N2
  N2["Language: a set of strings"] --> N3
  N3["Machine or grammar that describes it"]
```

- **Alphabet (Σ):** a set of symbols, such as {0, 1}.
- **String:** symbols in a row, such as 0110. Its length is 4. The **empty string** ε has length 0.
- **Language:** a set of strings, such as "all strings ending in 0".
- **Σ\*:** all possible strings, including ε.

**Actions:** **union** (in either), **concatenation** (join one after another), **star** (repeat zero or more times).

An **automaton** is an imaginary simple machine that reads a string and says yes or no, as a gate accepts only a valid ticket.

**Four families (Chomsky hierarchy)**, each inside the next:

- **Type 3, regular:** finite automaton (no extra memory).
- **Type 2, context-free:** pushdown automaton (a stack).
- **Type 1, context-sensitive:** linear bounded automaton.
- **Type 0, recursively enumerable:** Turing machine.

**Countable** means you can list the items as first, second, third. Σ\* is countable. The set of all languages is **not** countable. Programs are countable, so some languages have no program at all.

**Worked example.** Σ = {a, b}. Strings of length 3: 2³ = 8. Strings of length at most 2: 1 + 2 + 4 = 7.

**Worked example.** String "abc": prefixes are ε, a, ab, abc. Substrings: ε, a, b, c, ab, bc, abc, so 7.

**Exam tip.** A string of n different symbols has n(n + 1)/2 + 1 substrings, counting ε.

**Quick check.** Is ε the same as the empty language ∅?

<details>
<summary>Show the answer</summary>

No. ε is a string. ∅ is a language with no strings.

</details>

### Working with strings and languages

Let x = ab and y = ba. xy = abba. x² = abab. The reverse of x is ba. |xy| = 4.

Let L = {a, ab} and M = {b, ε}. LM joins every pair: ab, a, abb, ab. Without the repeat: {a, ab, abb}, 3 strings, not 4.

**L\*:** zero or more strings of L joined. **L⁺:** one or more. ∅\* = {ε}.

### Non-computational problems

Some things can be asked but not computed. There are more questions (languages) than programs. Programs are finite texts, so they can be listed. Languages cannot. So most languages have no program.

```mermaid
flowchart TD
  A["All problems with a yes or no answer"] --> B["Decidable: a program always answers"]
  A --> C["Undecidable: no program can always answer"]
  B --> D["Is n even? Is this list sorted?"]
  C --> E["Halting problem, Post correspondence problem"]
```

Do not confuse **"nobody has found a method"** with **"no method can exist"**. The halting problem is of the second kind.

### The diagonal argument

Cantor showed that some infinities are larger. Suppose someone lists all endless strings of 0 and 1:

| | 1st | 2nd | 3rd | 4th |
|---|---|---|---|---|
| s1 | **0** | 1 | 0 | 1 |
| s2 | 1 | **1** | 0 | 0 |
| s3 | 0 | 0 | **1** | 1 |
| s4 | 1 | 0 | 1 | **0** |

Take the diagonal 0, 1, 1, 0 and flip each: 1, 0, 0, 1, … This string differs from s1 in place 1, from s2 in place 2, and so on. So it is not in the list, and no list can be complete. The halting problem uses the same trick.

**Countable:** whole numbers, fractions, all strings, all programs. **Uncountable:** real numbers, all subsets of whole numbers, all languages.

### Russell's paradox

"The barber shaves everyone who does not shave himself." Who shaves the barber? If he does, he must not. If he does not, he must.

In sets: let R be the set of all sets that do not contain themselves. Is R in R? Either answer contradicts itself. The lesson is that something that talks about itself can break the rules. That is also the heart of the halting proof.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Why this theory?

**Start here.** It asks two questions. What can a computer do *at all*? And how simple a machine is enough for a given job?

- **Alphabet** Σ: a finite set of symbols, as {0, 1}.
- **String:** a finite sequence. ε is the empty string.
- **Σ\*:** all strings, always infinite (for a non-empty Σ) but countable.
- **Language:** any set of strings. ∅ (no string) and {ε} (one string) are different.

**Counting.** A string of length n has n + 1 prefixes, and at most n(n + 1)/2 + 1 substrings, counting ε.

### Some problems have no program

**Diagonal argument.** Programs are strings, so they can be listed: countable. Languages cannot. Suppose there were a list L₁, L₂, …. Build a new language that contains string i exactly when Lᵢ does **not**. It differs from every one on the list.

| | w₁ | w₂ | w₃ |
|---|---|---|---|
| L₁ | **1** | 0 | 1 |
| L₂ | 0 | **0** | 1 |
| L₃ | 1 | 1 | **1** |
| New | **0** | **1** | **0** |

So there are more languages than programs: *some languages have no program*.

**Russell's paradox.** Let R be the set of all sets that are not members of themselves. Is R in R? Either answer contradicts itself. The barber who shaves exactly those who do not shave themselves is the same puzzle. This self-reference is also behind the halting problem.

## Practice

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Words.* How many words of length 3 are there over an alphabet of 4 letters?

- (A) 12
- (B) 81
- (C) 24
- (D) 64

<details><summary>Show answer</summary>

**(D)** 64

4³ = 64.

</details>

**Q2.** *Kleene star.* Which is always in L\*, whatever L is?

- (A) The empty word
- (B) A word of length 1
- (C) Nothing
- (D) Every single letter

<details><summary>Show answer</summary>

**(A)** The empty word

Zero words from L joined together give ε, even if L is empty.

</details>

**Q3.** *Counting.* Read the assertion and the reason, then choose.

- **Assertion A:** There are languages that no program can decide.
- **Reason R:** There are more languages than programs.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Programs can be listed one by one. Languages cannot, as the diagonal argument shows.

</details>

**Q4.** *Operations.* L = {a, ab} and M = {b}. Match each operation with its result.

| | List I | | List II |
|---|---|---|---|
| **A** | L ∪ M | **I** | {ab, abb} |
| **B** | LM | **II** | ∅ |
| **C** | ML | **III** | {a, ab, b} |
| **D** | L ∩ M | **IV** | {ba, bab} |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-IV, D-II

LM and ML differ: the order of joining matters.

</details>

**Q5.** *Diagonal argument.* Cantor's diagonal argument shows that, over the alphabet {0, 1},

- (A) The set of all strings is uncountable
- (B) Every language is recursively enumerable
- (C) The set of all languages is uncountable
- (D) The set of all Turing machines is uncountable

<details><summary>Show answer</summary>

**(C)** Strings and Turing machines can be listed. Languages cannot, so some language has no Turing machine.

</details>

**Q6.** *Russell's paradox.* Russell's paradox arises from

- (A) A machine that halts on every input
- (B) A grammar with two parse trees for one string
- (C) The set of all sets that are not members of themselves
- (D) The set of all finite sets of integers

<details><summary>Show answer</summary>

**(C)** If this set contains itself it must not, and if it does not it must. The same self-reference is used in the halting problem proof.

</details>

## Past papers

No question in the 19 papers was matched to this topic. It is in the syllabus, so it can still be asked.
