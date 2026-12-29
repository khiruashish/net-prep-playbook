# Unsolvable problems

[Back to Unit 8 lessons](../unit-08.md) · [Detailed notes for this unit](../../paper-2/08-theory-of-computation-compilers.md)

*Questions no program can always answer: halting problem, decidability, Chomsky hierarchy*

**In this lesson:** the basics; The halting problem as a story; Proving a problem undecidable by reduction; Post correspondence problem, worked; What is decidable? A table; Measuring complexity: tractable and intractable.

**Exam weight:** 12 questions in 7 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

Some questions can never be answered by any program for all inputs. They are **undecidable**.

**Halting problem:** given a program and its input, will it stop or run forever? No program can always tell.

**Worked example.** Why: suppose H always answers correctly. Build D: if H says "D stops", then D runs forever; if H says "D runs forever", then D stops. Whatever H says about D is wrong. So H cannot exist.

**Reduction:** if a solution to B would also solve the halting problem, then B is undecidable too.

**Rice's theorem:** every non-trivial question about the **language** of a Turing machine is undecidable. For example, "does it accept anything at all?".

**What can be decided?**

- **Regular languages:** membership, emptiness, finiteness, equality: all decidable.
- **Context-free:** membership, emptiness, finiteness: decidable. Equality, ambiguity, "does it make every string?": undecidable.
- **Context-sensitive:** membership decidable; emptiness undecidable.
- **RE:** membership, emptiness and equality: all undecidable.

**Post correspondence problem (PCP):** given dominoes with a top and a bottom word, can you line them up so that both rows read the same? Undecidable.

**Chomsky hierarchy:** regular ⊂ context-free ⊂ context-sensitive ⊂ recursively enumerable. Recursive languages sit between the last two.

**Exam tip.** The halting problem is RE but not recursive. Its complement is not even RE.

**Quick check.** Can a program check whether any two DFAs accept the same language?

<details>
<summary>Show the answer</summary>

Yes. That is decidable.

</details>

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q38; [June 2019](../../previous-papers/sessions/june-2019.md) Q79.

## The halting problem as a story

Suppose a perfect checker H tells for any program whether it stops. Write a program D that takes a program P, asks H about P running on itself, and does the **opposite**. Now run D on D. If H says "stops", D runs for ever. If H says "runs for ever", D stops. H is wrong either way. So H cannot exist.

You can still prove for many particular programs that they stop. What is impossible is one method for **all**.

## Proving a problem undecidable by reduction

**Does program P ever print "hello"?** Suppose a checker C could tell. Take any program M with input w. Build P: run M on w silently, then print "hello". P prints it exactly when M stops. So C would solve the halting problem. Impossible, so C does not exist.

**Direction:** halting → new problem.

## Post correspondence problem, worked

| Domino | 1 | 2 | 3 |
|---|---|---|---|
| Top | a | ab | bba |
| Bottom | baa | aa | bb |

Order 3, 2, 3, 1: top = bba ab bba a = bbaabbbaa. Bottom = bb aa bb baa = bbaabbbaa. They match.

One solution is easy to check, but no method can always tell whether a solution exists. With an alphabet of a single letter it is decidable.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q52; [September 2022](../../previous-papers/sessions/september-2022.md) Q65.

## What is decidable? A table

| Question | Regular | CFL | CSL | RE |
|---|---|---|---|---|
| Is w in L? | Yes | Yes | Yes | No |
| Is L empty? | Yes | Yes | No | No |
| Is L finite? | Yes | Yes | No | No |
| Is L everything (Σ\*)? | Yes | No | No | No |
| Are two equal? | Yes | No | No | No |
| Is the grammar ambiguous? | Yes | No | No | No |

"No" means undecidable.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q37; [June 2019](../../previous-papers/sessions/june-2019.md) Q77; [December 2019](../../previous-papers/sessions/december-2019.md) Q51; [November 2020](../../previous-papers/sessions/november-2020.md) Q55, Q87; [September 2022](../../previous-papers/sessions/september-2022.md) Q66; [June 2023](../../previous-papers/sessions/june-2023.md) Q66.

## Measuring complexity: tractable and intractable

**Tractable:** solvable in polynomial time, such as n³. **Intractable:** needs more, such as 2ⁿ.

**Worked example.** With a billion steps a second and n = 60: n³ takes about 0.0002 seconds. 2ⁿ takes about 36 years.

| Class | Means |
|---|---|
| P | Polynomial time |
| NP | Polynomial time with lucky guesses; answers checked quickly |
| PSPACE | Polynomial memory |
| EXPTIME | Exponential time |

P ⊆ NP ⊆ PSPACE ⊆ EXPTIME, and P ≠ EXPTIME is proved. **Savitch:** non-determinism saves little memory, so NPSPACE = PSPACE.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q40: Equality of Turing machines, and halting.

---

[Previous: Turing machines](../unit-08/04-turing-machines.md) · [Next: Lexical and syntax analysis](../unit-08/06-lexical-and-syntax-analysis.md)
