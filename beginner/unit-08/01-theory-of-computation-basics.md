# Theory of computation basics

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*What can a machine compute? Alphabets, strings, languages, countable sets*

**In this lesson:** the basics; Working with strings and languages; Non-computational problems; The diagonal argument; Russell's paradox.

**Exam weight:** 1 questions in 1 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Theory of computation** asks: what can a machine solve at all?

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

## Working with strings and languages

Let x = ab and y = ba. xy = abba. x² = abab. The reverse of x is ba. |xy| = 4.

Let L = {a, ab} and M = {b, ε}. LM joins every pair: ab, a, abb, ab. Without the repeat: {a, ab, abb}, 3 strings, not 4.

**L\*:** zero or more strings of L joined. **L⁺:** one or more. ∅\* = {ε}.

## Non-computational problems

Some things can be asked but not computed. There are more questions (languages) than programs. Programs are finite texts, so they can be listed. Languages cannot. So most languages have no program.

Do not confuse **"nobody has found a method"** with **"no method can exist"**. The halting problem is of the second kind.

## The diagonal argument

Cantor showed that some infinities are larger. Suppose someone lists all endless strings of 0 and 1:

| | 1st | 2nd | 3rd | 4th |
|---|---|---|---|---|
| s1 | **0** | 1 | 0 | 1 |
| s2 | 1 | **1** | 0 | 0 |
| s3 | 0 | 0 | **1** | 1 |
| s4 | 1 | 0 | 1 | **0** |

Take the diagonal 0, 1, 1, 0 and flip each: 1, 0, 0, 1, … This string differs from s1 in place 1, from s2 in place 2, and so on. So it is not in the list, and no list can be complete. The halting problem uses the same trick.

**Countable:** whole numbers, fractions, all strings, all programs. **Uncountable:** real numbers, all subsets of whole numbers, all languages.

## Russell's paradox

"The barber shaves everyone who does not shave himself." Who shaves the barber? If he does, he must not. If he does not, he must.

In sets: let R be the set of all sets that do not contain themselves. Is R in R? Either answer contradicts itself. The lesson is that something that talks about itself can break the rules. That is also the heart of the halting proof.

---

[Previous: Advanced algorithms](../unit-07/09-advanced-algorithms.md) · [Next: Regular languages](../unit-08/02-regular-languages.md)
