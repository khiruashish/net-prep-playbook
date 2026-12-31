# Unsolvable problems

[Unit 8: Theory of Computation and Compilers](../08-theory-of-computation-compilers.md)

*Questions no program can always answer: halting problem, decidability, Chomsky hierarchy*

**Exam weight:** 12 questions in 7 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Basics

Start here if the topic is new to you. Every subtopic is explained from zero. Then go on to **Learn** for the full lesson.

### The idea in one minute

A friend claims to own a program that tells of any program whether it will stop. Feed it a program that does the opposite of its prediction. The claim falls apart. Some problems have no solution.

### Words you need first

| Word | Meaning |
|---|---|
| **Unsolvable (undecidable)** | no program can always answer |
| **Reduction** | using one problem to solve another |
| **Instance** | one case of a problem |
| **Intractable** | solvable but far too slow |

### The whole picture

```mermaid
flowchart TD
R["All problems"]
R --> A0["Easy - P"]
R --> A1["Slow - intractable"]
R --> A2["Impossible - undecidable"]
```

### Unsolvable problems: the basics

No algorithm gives the right yes or no for every input. For single inputs we may still know the answer.

**Where it is used**

- **Tools give partial answers:** "yes", "no" or "do not know"

### Halting problem

"Does program P stop with input x?" Turing proved in 1936 that no general method exists.

**Where it is used**

- So no tool can find every endless loop

### Post correspondence problem: the basics

Dominoes with a top and a bottom text. Can you put some in a row so that both texts are equal?

**Example:** (a, ab) and (ba, a): together aba over aba.

**Where it is used**

- Used to prove that other problems are unsolvable

### Unsolvable problems for context-free languages

Is a grammar ambiguous? Do two grammars make the same language? Do they share a string? Does one make every string? None can be decided.

**Advantages**

- **Decidable:** is the language empty, is it finite, is this string in it?

### Measuring and classifying complexity

Count steps or cells: P, NP, PSPACE, EXPTIME.

**Where it is used**

- Comparing problems, not programs

### Tractable and intractable problems

Tractable: polynomial time. Intractable: solvable, but the time explodes.

**Example:** 2ⁿ steps with n = 100 would outlast the age of the universe.

**Disadvantages and limits**

- A polynomial such as n¹⁰⁰ is tractable by definition but useless in practice

> **Common mistake:** Intractable is not undecidable.

## Learn

### The basics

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

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q38; [June 2019](../../previous-papers/2019.md?id=june-2019) Q79.

### The halting problem as a story

Suppose a perfect checker H tells for any program whether it stops. Write a program D that takes a program P, asks H about P running on itself, and does the **opposite**. Now run D on D. If H says "stops", D runs for ever. If H says "runs for ever", D stops. H is wrong either way. So H cannot exist.

```mermaid
flowchart TD
  D["Run D on itself"] --> H{"Checker H: does D stop?"}
  H -->|"says: stops"| L["D loops: H is wrong"]
  H -->|"says: loops"| S["D stops: H is wrong"]
```

You can still prove for many particular programs that they stop. What is impossible is one method for **all**.

### Proving a problem undecidable by reduction

**Does program P ever print "hello"?** Suppose a checker C could tell. Take any program M with input w. Build P: run M on w silently, then print "hello". P prints it exactly when M stops. So C would solve the halting problem. Impossible, so C does not exist.

```mermaid
flowchart TD
  M["Any program M and input w"] --> P["Build P: run M on w, then print hello"]
  P --> C["Checker C: does P print hello?"]
  C -->|Yes| Y["M stops on w"]
  C -->|No| N["M runs for ever"]
```

*If C existed, this chart would solve the halting problem.*

**Direction:** halting → new problem.

### Post correspondence problem, worked

| Domino | 1 | 2 | 3 |
|---|---|---|---|
| Top | a | ab | bba |
| Bottom | baa | aa | bb |

Order 3, 2, 3, 1: top = bba ab bba a = bbaabbbaa. Bottom = bb aa bb baa = bbaabbbaa. They match.

One solution is easy to check, but no method can always tell whether a solution exists. With an alphabet of a single letter it is decidable.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q52; [September 2022](../../previous-papers/2022.md?id=september-2022) Q65.

### What is decidable? A table

![Language classes inside each other: regular, context-free, context-sensitive, recursive, recursively enumerable](../../assets/diagrams/language-classes.svg)

| Question | Regular | CFL | CSL | RE |
|---|---|---|---|---|
| Is w in L? | Yes | Yes | Yes | No |
| Is L empty? | Yes | Yes | No | No |
| Is L finite? | Yes | Yes | No | No |
| Is L everything (Σ\*)? | Yes | No | No | No |
| Are two equal? | Yes | No | No | No |
| Is the grammar ambiguous? | Yes | No | No | No |

"No" means undecidable.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q37; [June 2019](../../previous-papers/2019.md?id=june-2019) Q77; [December 2019](../../previous-papers/2019.md?id=december-2019) Q51; [November 2020](../../previous-papers/2020.md?id=november-2020) Q55, Q87; [September 2022](../../previous-papers/2022.md?id=september-2022) Q66; [June 2023](../../previous-papers/2023.md?id=june-2023) Q66.

### Measuring complexity: tractable and intractable

**Tractable:** solvable in polynomial time, such as n³. **Intractable:** needs more, such as 2ⁿ.

**Worked example.** With a billion steps a second and n = 60: n³ takes about 0.0002 seconds. 2ⁿ takes about 36 years.

| Class | Means |
|---|---|
| P | Polynomial time |
| NP | Polynomial time with lucky guesses; answers checked quickly |
| PSPACE | Polynomial memory |
| EXPTIME | Exponential time |

P ⊆ NP ⊆ PSPACE ⊆ EXPTIME, and P ≠ EXPTIME is proved. **Savitch:** non-determinism saves little memory, so NPSPACE = PSPACE.

## Examples

Try each one on paper first, then tap **Show the working**. 20 examples in 1 set. They are original, not from past papers.

### 20 examples: Decidable or not?

For machines with less power, more questions can be decided.

**1.** Does a given DFA accept a given string?

<details><summary>Show the working</summary>

- Run it. It stops after the last letter.
- **Decidable**

</details>

**2.** Is the language of a given DFA empty?

<details><summary>Show the working</summary>

- See if a final state can be reached.
- **Decidable**

</details>

**3.** Do two given DFAs accept the same language?

<details><summary>Show the working</summary>

- Make both smallest and compare them.
- **Decidable**

</details>

**4.** Does a given context-free grammar make a given string?

<details><summary>Show the working</summary>

- The CYK method answers it.
- **Decidable**

</details>

**5.** Is the language of a given context-free grammar empty?

<details><summary>Show the working</summary>

- Mark the symbols that can give a string of terminals.
- **Decidable**

</details>

**6.** Is the language of a given context-free grammar finite?

<details><summary>Show the working</summary>

- Look for a loop among useful symbols.
- **Decidable**

</details>

**7.** Is a given context-free grammar ambiguous?

<details><summary>Show the working</summary>

- No method works for all grammars.
- **Undecidable**

</details>

**8.** Do two given context-free grammars make the same language?

<details><summary>Show the working</summary>

- This is true even though emptiness is decidable.
- **Undecidable**

</details>

**9.** Does a context-free grammar make all strings over its alphabet?

<details><summary>Show the working</summary>

- This is the universality question.
- **Undecidable**

</details>

**10.** Does a given Turing machine stop on a given input?

<details><summary>Show the working</summary>

- You can run it and say yes if it stops, but you may wait for ever.
- **Undecidable, but recursively enumerable**

</details>

**11.** Does a given Turing machine never stop on a given input?

<details><summary>Show the working</summary>

- It is the complement of the halting problem.
- **Not even recursively enumerable**

</details>

**12.** Does a given Turing machine accept the empty string?

<details><summary>Show the working</summary>

- By Rice’s theorem.
- **Undecidable**

</details>

**13.** Is the language of a given Turing machine regular?

<details><summary>Show the working</summary>

- By Rice’s theorem: it is a property of the language.
- **Undecidable**

</details>

**14.** Does a given Turing machine have more than 5 states?

<details><summary>Show the working</summary>

- Count them. It is about the machine, not its language.
- **Decidable**

</details>

**15.** Does a given Turing machine stop on this input within 100 steps?

<details><summary>Show the working</summary>

- Run it for 100 steps and look.
- **Decidable**

</details>

**16.** Does a given linear bounded automaton accept a given string?

<details><summary>Show the working</summary>

- It has only a finite number of configurations.
- **Decidable**

</details>

**17.** Is the language of a given linear bounded automaton empty?

<details><summary>Show the working</summary>

- Acceptance can be decided, but emptiness cannot.
- **Undecidable**

</details>

**18.** The Post correspondence problem with two or more letters.

<details><summary>Show the working</summary>

- There is no general method to find a match.
- **Undecidable**

</details>

**19.** L and its complement are both recursively enumerable. What is L?

<details><summary>Show the working</summary>

- Run both machines together. One of them must stop.
- **Recursive (decidable)**

</details>

**20.** L is undecidable and L reduces to M. What is M?

<details><summary>Show the working</summary>

- If M were decidable, L would be too.
- **Undecidable**

</details>

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### The halting problem

**Start here.** Could a program H look at any program and input and say, always correctly, "it stops" or "it runs for ever"? No.

**Proof.** Suppose H exists. Write:

```text
D(program p):
    if H(p, p) says "stops": loop for ever
    else: stop
```

Run D(D). If H says that it stops, it loops. If H says that it loops, it stops. H is wrong in either case, so H cannot exist. It is Russell's paradox again.

Halting is **RE**: just run the program, and say yes if it stops.

### Reductions

If you could solve B, you could solve A. But A is unsolvable, so B is too. This is **A ≤ B**.

- A ≤ B and A undecidable → B undecidable.
- A ≤ B and B decidable → A decidable.

**Rice's theorem:** every *non-trivial* property of the **language** of a Turing machine is undecidable. "Does it accept ε?" "Is its language finite?" are undecidable. "Has it more than 5 states?" is about the *machine*, so it is decidable.

#### Post correspondence problem

Dominoes have a top and a bottom string. Can you lay a row (repeats allowed) so that the top reads like the bottom?

| Domino | 1 | 2 | 3 |
|---|---|---|---|
| Top | a | ab | bba |
| Bottom | baa | aa | bb |

The row 3, 2, 3, 1 gives top **bba·ab·bba·a** and bottom **bb·aa·bb·baa**: both are bbaabbbaa. So it has a solution. In general the question is **undecidable** (with a one-letter alphabet it is decidable).

### Decidability table

| Question | Regular | CFL | Context-sensitive | Recursive | RE |
|---|---|---|---|---|---|
| w in L? | Yes | Yes | Yes | Yes | **No** |
| L empty? | Yes | Yes | No | No | No |
| L finite? | Yes | Yes | No | No | No |
| L = Σ*? | Yes | No | No | No | No |
| L₁ = L₂? | Yes | **No** | No | No | No |

(Yes = decidable. For *deterministic* CFLs equality is decidable.)

### Complexity

Decidable problems still differ in cost. Time and space are measured on a Turing machine.

- **Tractable:** polynomial time (P). **Intractable:** no polynomial method exists, or none is known.
- P ⊆ NP ⊆ PSPACE ⊆ EXPTIME, and P ≠ EXPTIME is proved.
- **Savitch:** NPSPACE = PSPACE.

P, NP and reductions are explained in [Unit 7](../unit-07/08-complexity-theory.md).

**Expert note.** *Busy beaver:* the greatest number of steps of a halting n-state machine grows faster than any computable function. If it were computable, halting could be decided.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. L and its complement are both RE. What is L?
2. Is "does program P have a line that is never executed?" decidable?
3. A ≤ B, and A is decidable. What do we know about B?

<details>
<summary>Show answers</summary>

1. **Recursive**.
2. **No**, in general.
3. **Nothing**.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Decidable.* Which are decidable?

- **A.** Does a given DFA accept a given word?
- **B.** Does a given Turing machine halt on a given input?
- **C.** Is the language of a given CFG finite?
- **D.** Is a given CFG ambiguous?

Options:

- (A) B and C only
- (B) A and C only
- (C) C only
- (D) A only

<details><summary>Show answer</summary>

**(B)** A and C only

For regular languages nearly every question can be decided, for Turing machines nearly none.

</details>

**Q2.** *Post.* The pairs are (upper, lower): 1 = (a, ab), 2 = (ba, a). Which order of pairs gives the same word above and below?

- (A) 2, 2
- (B) 1, 1
- (C) 1, 2
- (D) 2, 1

<details><summary>Show answer</summary>

**(C)** 1, 2

Above: a·ba = aba. Below: ab·a = aba.

</details>

**Q3.** *Rice.* Rice's theorem speaks about

- (A) non-trivial properties of the language of a Turing machine
- (B) the length of a program
- (C) properties of finite automata
- (D) the number of states of a machine

<details><summary>Show answer</summary>

**(A)** non-trivial properties of the language of a Turing machine

"Has the machine 5 states?" is about the machine, not about its language, and can be decided.

</details>

**Q4.** *Halting.* Read the assertion and the reason, then choose.

- **Assertion A:** The halting problem is recursively enumerable.
- **Reason R:** One can run the program and say "yes" when it stops.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

But if it never stops, no answer comes. So the problem is not decidable.

</details>

**Q5.** *Post correspondence problem.* Pairs (top, bottom) are 1: (a, ab) and 2: (ba, a). Which sequence is a solution?

- (A) 2, 2
- (B) 1, 2
- (C) 1, 1
- (D) 2, 1

<details><summary>Show answer</summary>

**(B)** For 1, 2 the top is a·ba = aba and the bottom is ab·a = aba. The existence of a solution is undecidable in general, but a given sequence is easy to check.

</details>

**Q6.** *Space complexity.* PSPACE = NPSPACE follows from

- (A) Rice's theorem
- (B) Cook's theorem
- (C) Savitch's theorem
- (D) The pumping lemma

<details><summary>Show answer</summary>

**(C)** NSPACE(f) ⊆ DSPACE(f²), and the square of a polynomial is a polynomial. Cook's theorem is about SAT and NP-completeness.

</details>

## Past papers

11 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 66 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 65, 66 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 55, 87 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 51, 52 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 77, 79 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 37, 38 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q40: Equality of Turing machines, and halting.
