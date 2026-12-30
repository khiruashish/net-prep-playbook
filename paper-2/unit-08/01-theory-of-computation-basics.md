# Theory of computation basics

[Unit 8: Theory of Computation and Compilers](../08-theory-of-computation-compilers.md)

*What can a machine compute? Alphabets, strings, languages, countable sets*

**Exam weight:** 0 questions in 0 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

A game has pieces and rules for which arrangements are allowed. A formal language is such a game with letters. We ask: which machine can check the rules?

### Words you need first

| Word | Meaning |
|---|---|
| **Alphabet** | a set of symbols |
| **String** | symbols in a row |
| **Language** | a set of strings |
| **ε** | the empty string |
| **Countable** | can be put in a list |
| **Decidable** | a machine always answers yes or no |

### The whole picture

```mermaid
flowchart LR
N0["Regular"]
N1["Context-free"]
N2["Context-sensitive"]
N3["Recursively enumerable"]
N4["Everything else"]
N0 --> N1
N1 --> N2
N2 --> N3
N3 --> N4
```

### Formal language

Any set of strings over an alphabet.

**Example:** Alphabet {0, 1}; the strings with an even length: ε, 00, 01, 10, 11, 0000, ...

**Advantages**

- Exact, without double meanings

**Where it is used**

- Programming languages, patterns, protocols

### Non-computational problems: the basics

Some questions cannot be answered by any program, now or ever.

**Example:** "Will this program ever stop?" for every program.

**Where it is used**

- Saves you from trying to write an impossible program

> **Common mistake:** Not "too slow", but impossible.

### Diagonal argument

Cantor's trick: suppose you have a complete list. Build something that differs from item 1 in place 1, from item 2 in place 2, and so on. It is not in the list.

**Where it is used**

- Shows that there are more languages than programs

### Russell's paradox: the basics

The set of all sets that do not contain themselves: does it contain itself? Both answers lead to a contradiction.

**Picture it:** A barber shaves exactly those who do not shave themselves. Who shaves the barber?

**Where it is used**

- Led to careful rules for sets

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

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Strings and languages

ε is the empty string. Its length is 0.

**1.** How many strings of length at most 3 are there over 2 letters? Count the empty string too.

<details><summary>Show the working</summary>

- 1 + 2 + 4 + 8
- **15**

</details>

**2.** How many strings of length at most 5 are there over 2 letters? Count the empty string too.

<details><summary>Show the working</summary>

- 1 + 2 + 4 + 8 + 16 + 32
- **63**

</details>

**3.** L₁ = {aa, b} and L₂ = {b, ba}. Find L₁L₂.

<details><summary>Show the working</summary>

- Join each string of L₁ to each string of L₂. ε adds nothing.
- **{bb, aab, bba, aaba}**, 4 strings

</details>

**4.** How many strings of length 3 are there over an alphabet of 3 letters?

<details><summary>Show the working</summary>

- Each place has 3 choices.
- 3³ = **27**

</details>

**5.** List all prefixes of abca, and say how many are proper.

<details><summary>Show the working</summary>

- ε, a, ab, abc, abca
- **5 prefixes**. All except abca itself are proper: **4**

</details>

**6.** How many strings of length at most 6 are there over 2 letters? Count the empty string too.

<details><summary>Show the working</summary>

- 1 + 2 + 4 + 8 + 16 + 32 + 64
- **127**

</details>

**7.** How many strings of length at most 3 are there over 3 letters? Count the empty string too.

<details><summary>Show the working</summary>

- 1 + 3 + 9 + 27
- **40**

</details>

**8.** How many strings of length 6 are there over an alphabet of 2 letters?

<details><summary>Show the working</summary>

- Each place has 2 choices.
- 2⁶ = **64**

</details>

**9.** L₁ = {ab, b} and L₂ = {b, ba}. Find L₁L₂.

<details><summary>Show the working</summary>

- Join each string of L₁ to each string of L₂. ε adds nothing.
- **{bb, abb, bba, abba}**, 4 strings

</details>

**10.** How many different non-empty substrings does abca have?

<details><summary>Show the working</summary>

- With all letters different there would be n(n + 1)/2 = 10.
- They are: a, b, c, ab, bc, ca, abc, bca, abca
- **9**

</details>

**11.** L₁ = {b, a} and L₂ = {b, ε}. Find L₁L₂.

<details><summary>Show the working</summary>

- Join each string of L₁ to each string of L₂. ε adds nothing.
- **{a, b, ab, bb}**, 4 strings

</details>

**12.** L₁ = {a, b} and L₂ = {ba, a}. Find L₁L₂.

<details><summary>Show the working</summary>

- Join each string of L₁ to each string of L₂. ε adds nothing.
- **{aa, ba, aba, bba}**, 4 strings

</details>

**13.** List all prefixes of abc, and say how many are proper.

<details><summary>Show the working</summary>

- ε, a, ab, abc
- **4 prefixes**. All except abc itself are proper: **3**

</details>

**14.** List all prefixes of abcd, and say how many are proper.

<details><summary>Show the working</summary>

- ε, a, ab, abc, abcd
- **5 prefixes**. All except abcd itself are proper: **4**

</details>

**15.** L₁ = {a, b} and L₂ = {ab, aa}. Find L₁L₂.

<details><summary>Show the working</summary>

- Join each string of L₁ to each string of L₂. ε adds nothing.
- **{aaa, aab, baa, bab}**, 4 strings

</details>

**16.** List all prefixes of aabb, and say how many are proper.

<details><summary>Show the working</summary>

- ε, a, aa, aab, aabb
- **5 prefixes**. All except aabb itself are proper: **4**

</details>

**17.** How many different non-empty substrings does abab have?

<details><summary>Show the working</summary>

- With all letters different there would be n(n + 1)/2 = 10.
- They are: a, b, ab, ba, aba, bab, abab
- **7**

</details>

**18.** How many different non-empty substrings does aabb have?

<details><summary>Show the working</summary>

- With all letters different there would be n(n + 1)/2 = 10.
- They are: a, b, aa, ab, bb, aab, abb, aabb
- **8**

</details>

**19.** L₁ = {b, aa} and L₂ = {ab, a}. Find L₁L₂.

<details><summary>Show the working</summary>

- Join each string of L₁ to each string of L₂. ε adds nothing.
- **{ba, aaa, bab, aaab}**, 4 strings

</details>

**20.** How many different non-empty substrings does aab have?

<details><summary>Show the working</summary>

- With all letters different there would be n(n + 1)/2 = 6.
- They are: a, b, aa, ab, aab
- **5**

</details>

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
