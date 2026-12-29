# November 2021: practice paper

[2021 past papers](../2021.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real November 2021 paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *HTML.* Match each tag with its use.

| | List I | | List II |
|---|---|---|---|
| **A** | `<a>` | **I** | Rows and columns |
| **B** | `<img>` | **II** | Link |
| **C** | `<form>` | **III** | Picture |
| **D** | `<table>` | **IV** | Input for the user |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-I, B-II, C-IV, D-III
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-III, C-IV, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-IV, D-I

&lt;img> has no closing tag.

Topic: [Web programming](../../paper-2/unit-03/06-web-programming.md)

</details>

**Q2.** *Static.* What does this program print?

```c
#include <stdio.h>
int f(void) {
    static int n = 2;
    n = n * 2;
    return n;
}
int main(void) {
    f(); f();
    printf("%d", f());
    return 0;
}
```

- (A) 16
- (B) 4
- (C) 8
- (D) 2

<details><summary>Show answer</summary>

**(A)** 16

A static variable is set only once and keeps its value: 4, 8, 16.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q3.** *Call by value.* Read the assertion and the reason, then choose.

- **Assertion A:** In C, a function can change the caller's int variable even if only the variable's value is passed.
- **Reason R:** C passes copies of the arguments to a function.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

The function gets a copy, so the original is safe. To change it, pass its address. A is false and R is true.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q4.** *XML.* Which rules must a well-formed XML document obey?

- **A.** There is exactly one root element
- **B.** Every opened tag is closed
- **C.** Tags may overlap
- **D.** Names in capital and small letters are different

Options:

- (A) A, B and D only
- (B) B, C and D only
- (C) D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

If it also follows its DTD or schema, it is **valid**.

Topic: [Web programming](../../paper-2/unit-03/06-web-programming.md)

</details>

**Q5.** *Paradigms.* Match each paradigm with a language.

| | List I | | List II |
|---|---|---|---|
| **A** | Imperative | **I** | Haskell |
| **B** | Object-oriented | **II** | Prolog |
| **C** | Functional | **III** | C |
| **D** | Logic | **IV** | Smalltalk |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-III, B-IV, C-I, D-II
- (C) A-IV, B-II, C-I, D-III
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-I, D-II

Many modern languages, such as Python, mix several paradigms.

Topic: [Language design and translation](../../paper-2/unit-03/01-language-design-and-translation.md)

</details>

**Q6.** *Frame buffer.* How much memory does a screen of 1024 × 1024 pixels with 256 colours need?

- (A) 8 MB
- (B) 1 MB
- (C) 3 MB
- (D) 256 KB

<details><summary>Show answer</summary>

**(B)** 1 MB

256 colours need 8 bits = 1 byte. 1024 × 1024 bytes = 1 MB.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q7.** *Bresenham start.* A line goes from (1, 1) to (8, 5). What is the first decision value 2Δy − Δx?

- (A) −1
- (B) 8
- (C) 3
- (D) 1

<details><summary>Show answer</summary>

**(D)** 1

Δx = 7 and Δy = 4: 8 − 7 = 1.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q8.** *Matrices.* Match each change with its effect on (x, y).

| | List I | | List II |
|---|---|---|---|
| **A** | Translation | **I** | (x + a, y + b) |
| **B** | Scaling | **II** | (ax, by) |
| **C** | Shear in x | **III** | (y, x) |
| **D** | Reflection in y = x | **IV** | (x + ay, y) |

Options:

- (A) A-II, B-IV, C-I, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-II, C-IV, D-III
- (D) A-IV, B-II, C-III, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-II, C-IV, D-III

With homogeneous coordinates all of them become a 3 × 3 matrix.

Topic: [2-D geometry and viewing](../../paper-2/unit-03/08-2-d-geometry-and-viewing.md)

</details>

**Q9.** *Bézier curves.* Which are true?

- **A.** The curve starts at the first control point
- **B.** It stays inside the convex hull of its points
- **C.** It always goes through all control points
- **D.** Moving one point changes the whole curve

Options:

- (A) A, B and C only
- (B) A, B and D only
- (C) A, C and D only
- (D) All of them

<details><summary>Show answer</summary>

**(B)** A, B and D only

With B-splines, moving one point changes only a part of the curve.

Topic: [3-D graphics](../../paper-2/unit-03/09-3-d-graphics.md)

</details>

**Q10.** *Order matters.* The point (1, 0) is first moved by (2, 0) and then turned by 90° anticlockwise about the origin. Where is it?

- (A) (3, 0)
- (B) (−3, 0)
- (C) (2, 1)
- (D) (0, 3)

<details><summary>Show answer</summary>

**(D)** (0, 3)

After the move it is at (3, 0). The turn gives (0, 3). In the other order it would be (2, 1).

Topic: [2-D geometry and viewing](../../paper-2/unit-03/08-2-d-geometry-and-viewing.md)

</details>

**Q11.** *Levels.* Match each test with its aim.

| | List I | | List II |
|---|---|---|---|
| **A** | Unit | **I** | The whole product against its needs |
| **B** | Integration | **II** | The customer decides |
| **C** | System | **III** | The links between modules |
| **D** | Acceptance | **IV** | One module alone |

Options:

- (A) A-IV, B-II, C-III, D-I
- (B) A-IV, B-III, C-II, D-I
- (C) A-IV, B-I, C-III, D-II
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-IV, B-III, C-I, D-II

This is also the usual order of testing.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q12.** *Good design.* Which are signs of a good design?

- **A.** High cohesion
- **B.** High coupling
- **C.** Information hiding
- **D.** Clear interfaces

Options:

- (A) C only
- (B) A, B and D only
- (C) A only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

Aim for high cohesion and **low** coupling.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q13.** *Aspect-oriented development.* Which is the best candidate for a separate aspect?

- (A) The tax formula used in one class
- (B) A sort routine called from one place
- (C) Logging needed in many unrelated modules
- (D) The main function of a program

<details><summary>Show answer</summary>

**(C)** Aspects hold cross-cutting concerns, which would otherwise be repeated across modules.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q14.** *SRS.* "The system shall be fast." What is wrong with this requirement?

- (A) It is functional
- (B) It cannot be tested
- (C) It is too long
- (D) It names a user

<details><summary>Show answer</summary>

**(B)** It cannot be tested

"95% of answers within one second" could be tested.

Topic: [Requirements](../../paper-2/unit-06/02-requirements.md)

</details>

**Q15.** *Risk exposure.* A project planned to reuse 40 components, but only 75% may be usable. Each missing one needs 100 LOC at ₹15 per LOC. If the probability of this risk is 0.6, the risk exposure is

- (A) ₹27,000
- (B) ₹15,000
- (C) ₹36,000
- (D) ₹9,000

<details><summary>Show answer</summary>

**(D)** 10 components must be written: 10 × 100 × 15 = ₹15,000. Exposure = 0.6 × 15,000 = ₹9,000.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q16.** *Words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Baseline | **I** | Agreed state that needs control |
| **B** | Version | **II** | Version for another platform or customer |
| **C** | Release | **III** | Version given to customers |
| **D** | Variant | **IV** | One state in the life of an item |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-III, C-II, D-IV
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-III, D-II

A tool such as Git keeps all versions.

Topic: [Configuration management](../../paper-2/unit-06/07-configuration-management.md)

</details>

**Q17.** *Activities.* Which framework activity comes first in the generic process model?

- (A) Planning
- (B) Communication
- (C) Construction
- (D) Modelling

<details><summary>Show answer</summary>

**(B)** Communication

The order is communication, planning, modelling, construction, deployment.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q18.** *CMM levels.* Match each level with its key phrase.

| | List I | | List II |
|---|---|---|---|
| **A** | Initial | **I** | Basic project management |
| **B** | Repeatable | **II** | One written process for the whole organisation |
| **C** | Defined | **III** | Depends on single heroes |
| **D** | Managed | **IV** | Measured with numbers |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-II, B-I, C-III, D-IV
- (C) A-II, B-I, C-IV, D-III
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

The fifth level, optimising, keeps improving the process.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q19.** *Risk.* Which model looks at risk again in every round?

- (A) Spiral
- (B) Incremental
- (C) Waterfall
- (D) Prototype

<details><summary>Show answer</summary>

**(A)** Spiral

Each loop of the spiral has a step for risk analysis.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q20.** *Cyclomatic complexity.* A flow graph has 11 edges and 8 nodes, in one piece. What is its cyclomatic complexity?

- (A) 19
- (B) 4
- (C) 3
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

E − N + 2 = 11 − 8 + 2 = 5.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q21.** *Wrong converse.* Read the assertion and the reason, then choose.

- **Assertion A:** From "p → q" and "q" we can conclude p.
- **Reason R:** p → q is true whenever p is false.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

With p false and q true, both given statements hold, but p does not. This wrong step is called affirming the conclusion.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q22.** *Functions.* A has 3 items and B has 5. How many one-to-one functions go from A to B?

- (A) 10
- (B) 243
- (C) 60
- (D) 125

<details><summary>Show answer</summary>

**(C)** 60

5 × 4 × 3 = 60.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q23.** *Onto functions.* In how many ways can 5 different tasks go to 2 people if each person gets at least one?

- (A) 10
- (B) 25
- (C) 32
- (D) 30

<details><summary>Show answer</summary>

**(D)** 30

2⁵ − 2 = 30. The two cases where one person gets everything are removed.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q24.** *Pigeonhole.* How many people must be in a room so that at least 4 were born in the same month?

- (A) 13
- (B) 48
- (C) 37
- (D) 36

<details><summary>Show answer</summary>

**(C)** 37

With 36 people every month could have exactly 3. One more gives a fourth: 12 × 3 + 1 = 37.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q25.** *Stars and bars.* In how many ways can 9 equal pens go to 4 children?

- (A) 495
- (B) 220
- (C) 126
- (D) 84

<details><summary>Show answer</summary>

**(B)** 220

C(9 + 3, 3) = C(12, 3) = 220.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q26.** *Handshaking.* A simple graph has the degrees 4, 3, 3, 2, 2, 2. How many edges has it?

- (A) 6
- (B) 8
- (C) 16
- (D) 9

<details><summary>Show answer</summary>

**(B)** 8

The sum 16 counts each edge twice.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q27.** *Planar limit.* What is the largest number of edges of a simple planar graph with 7 vertices?

- (A) 12
- (B) 21
- (C) 14
- (D) 15

<details><summary>Show answer</summary>

**(D)** 15

3V − 6 = 15.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q28.** *Complete sets.* Which sets are functionally complete on their own?

- **A.** {NAND}
- **B.** {NOR}
- **C.** {AND, NOT}
- **D.** {AND, OR}

Options:

- (A) B and C only
- (B) All of them
- (C) A, B and C only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(C)** A, B and C only

Without some kind of NOT, the constant 0 on all inputs can never give 1.

Topic: [Boolean algebra](../../paper-2/unit-01/07-boolean-algebra.md)

</details>

**Q29.** *Lagrange.* A group has 24 elements. Which can **not** be the size of a subgroup?

- (A) 9
- (B) 12
- (C) 8
- (D) 6

<details><summary>Show answer</summary>

**(A)** 9

The size of a subgroup must divide 24.

Topic: [Group theory](../../paper-2/unit-01/05-group-theory.md)

</details>

**Q30.** *Graph method.* Maximise 5x + 4y with x + y ≤ 6, 2x + y ≤ 8 and x, y ≥ 0. What is the largest value?

- (A) 20
- (B) 30
- (C) 24
- (D) 26

<details><summary>Show answer</summary>

**(D)** 26

Corners: (0, 6) 24, (4, 0) 20, (2, 4) 26.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q31.** *Closure.* L and M are regular. Which languages must be regular too?

- **A.** L ∩ M
- **B.** The complement of L
- **C.** The reverse of L
- **D.** Every subset of L

Options:

- (A) B, C and D only
- (B) A, B and D only
- (C) A, B and C only
- (D) B only

<details><summary>Show answer</summary>

**(C)** A, B and C only

Subsets can be anything. For example, {aⁿbⁿ} is a subset of the regular language a\*b\*.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q32.** *Ambiguous grammar.* Which grammar is ambiguous?

- (A) S → S + S ∣ a
- (B) S → aSa ∣ bSb ∣ c
- (C) S → aSb ∣ ε
- (D) S → aS ∣ b

<details><summary>Show answer</summary>

**(A)** S → S + S ∣ a

a + a + a has two parse trees. In the other grammars each word has only one.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q33.** *Which are context-free?.* Which languages are context-free?

- **A.** {aⁿbⁿcᵐ ∣ n, m ≥ 0}
- **B.** {aⁿbⁿcⁿ ∣ n ≥ 0}
- **C.** {aⁿbᵐcᵐ⁺ⁿ ∣ n, m ≥ 0}
- **D.** {ww ∣ w over {a, b}}

Options:

- (A) C only
- (B) A and C only
- (C) A and B only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(B)** A and C only

One stack can check one pair, or nested pairs. It cannot check three equal counts or a plain copy.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q34.** *Automata and languages.* Match each machine with its language family.

| | List I | | List II |
|---|---|---|---|
| **A** | Finite automaton | **I** | Recursively enumerable |
| **B** | Pushdown automaton | **II** | Context-sensitive |
| **C** | Linear bounded automaton | **III** | Regular |
| **D** | Turing machine | **IV** | Context-free |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-III, B-IV, C-II, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-II, D-I

More memory means a larger family: none, a stack, a tape as long as the input, an endless tape.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q35.** *Counting states.* What is the smallest number of states of a complete DFA over {0, 1} for binary words whose number of 1s divides by 5?

- (A) 32
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 5

Only the remainder of the count of 1s matters: 0, 1, 2, 3 or 4. That is five states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q36.** *Finite languages.* Read the assertion and the reason, then choose.

- **Assertion A:** Every finite language is regular.
- **Reason R:** Every regular language is finite.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

A finite union of single words is a regular expression, so A is true. But a\* is regular and has endlessly many words.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q37.** *Deterministic PDA.* Read the assertion and the reason, then choose.

- **Assertion A:** Deterministic and non-deterministic pushdown automata accept the same languages.
- **Reason R:** Even-length palindromes {wwᴿ} need a guess of where the middle is.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

No deterministic PDA accepts {wwᴿ}, but a non-deterministic one does. For finite automata, guessing adds no power.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q38.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

- **A.** Remove unit rules
- **B.** Remove ε-rules
- **C.** Remove useless symbols
- **D.** Break long right sides into pairs

Options:

- (A) B, C, D, A
- (B) B, D, C, A
- (C) B, A, C, D
- (D) B, A, D, C

<details><summary>Show answer</summary>

**(C)** B, A, C, D

Removing ε-rules can create unit rules, so it comes first.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q39.** *Leaders.* 1: i = 1; 2: t = i × 4; 3: i = i + 1; 4: if i &lt; 10 goto 2; 5: x = t. How many basic blocks are there?

- (A) 3
- (B) 4
- (C) 5
- (D) 2

<details><summary>Show answer</summary>

**(A)** 3

Leaders are line 1 (start), 2 (target of the jump) and 5 (after the jump).

Topic: [Code generation and optimization](../../paper-2/unit-08/09-code-generation-and-optimization.md)

</details>

**Q40.** *Tokens.* How many tokens has the C line: total = total + 25 ; ?

- (A) 7
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(C)** 6

total, =, total, +, 25, ; are six tokens. Spaces are not tokens.

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q41.** *Uses.* Match each structure with a use.

| | List I | | List II |
|---|---|---|---|
| **A** | Stack | **I** | Calls of functions |
| **B** | Queue | **II** | Jobs of a printer |
| **C** | Priority queue | **III** | Checking a palindrome from both ends |
| **D** | Deque | **IV** | Patients in an emergency room |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-II, B-IV, C-I, D-III
- (C) A-I, B-IV, C-III, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(D)** A-I, B-II, C-IV, D-III

A priority queue is usually built as a heap.

Topic: [Arrays, stacks, queues, linked lists](../../paper-2/unit-07/01-arrays-stacks-queues-linked-lists.md)

</details>

**Q42.** *Row-major address.* int A[20][30] starts at address 500 and an int has 4 bytes. Where is A[3][5] in row-major order?

- (A) 952
- (B) 760
- (C) 880
- (D) 595

<details><summary>Show answer</summary>

**(C)** 880

500 + 4 × (3 × 30 + 5) = 500 + 380.

Topic: [Arrays, stacks, queues, linked lists](../../paper-2/unit-07/01-arrays-stacks-queues-linked-lists.md)

</details>

**Q43.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 14
- (B) 5
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(A)** 14

C(8, 4)/5 = 70/5 = 14.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q44.** *B-trees.* Which statements are true for a B-tree of order m (at most m children)?

- **A.** All leaves are on the same level
- **B.** A node has at most m − 1 keys
- **C.** The root must be at least half full
- **D.** A split can raise the height by 1

Options:

- (A) A, B and C only
- (B) B and D only
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

The root is the exception: it may have only two children, or even one key.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q45.** *Spanning tree.* Edges: AB 3, AC 1, BC 2, BD 6, CD 5. What is the weight of the minimum spanning tree?

- (A) 8
- (B) 11
- (C) 9
- (D) 6

<details><summary>Show answer</summary>

**(A)** 8

Kruskal: AC 1, BC 2, skip AB (it closes a loop), CD 5. Total 8.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q46.** *Prefix code.* Which set of codewords is a prefix code?

- (A) {1, 10, 00}
- (B) {0, 01, 11}
- (C) {0, 10, 110, 111}
- (D) {00, 0, 11}

<details><summary>Show answer</summary>

**(C)** No codeword may begin another. In the other sets, 0 begins 01, 1 begins 10 and 0 begins 00.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q47.** *Subtract and conquer.* T(n) = T(n − 1) + n with T(1) = 1. What is T(10)?

- (A) 55
- (B) 100
- (C) 45
- (D) 20

<details><summary>Show answer</summary>

**(A)** 55

1 + 2 + … + 10 = 55, in general n(n + 1)/2.

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q48.** *Dense and sparse.* Read the assertion and the reason, then choose.

- **Assertion A:** A sparse index can be used only if the file is ordered by the key.
- **Reason R:** A sparse index has one entry for each block and not for each row.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

The rows between two entries can be found only if they lie in order.

Topic: [Query processing and optimization](../../paper-2/unit-04/06-query-processing-and-optimization.md)

</details>

**Q49.** *Union-find.* Which are true?

- **A.** Union by rank keeps the trees low
- **B.** Path compression makes later searches quicker
- **C.** Two items are in the same set if their depths are equal
- **D.** Kruskal's method uses it to find loops

Options:

- (A) A, B and D only
- (B) B, C and D only
- (C) A and D only
- (D) A and B only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Two items are in the same set if they have the same **root**.

Topic: [Graphs and hashing](../../paper-2/unit-07/03-graphs-and-hashing.md)

</details>

**Q50.** *Which method.* A graph has some **negative** edges but no negative loop. Which method finds the shortest paths from one start?

- (A) Breadth-first search
- (B) Dijkstra
- (C) Bellman-Ford
- (D) Prim

<details><summary>Show answer</summary>

**(C)** Bellman-Ford

Dijkstra fixes a distance too early when a later edge can be negative.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q51.** *Agents.* Match each kind of agent with its way of deciding.

| | List I | | List II |
|---|---|---|---|
| **A** | Simple reflex | **I** | Asks: does this lead to my aim? |
| **B** | Model-based | **II** | Only by what it sees now |
| **C** | Goal-based | **III** | Compares how good the results are |
| **D** | Utility-based | **IV** | Keeps a picture of the world |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-II, B-IV, C-I, D-III
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-II, B-IV, C-I, D-III

A learning agent improves any of these.

Topic: [Approaches to AI](../../paper-2/unit-10/01-approaches-to-ai.md)

</details>

**Q52.** *A-star search.* Node P has g = 6, h = 5. Q has g = 9, h = 1. R has g = 4, h = 8. Which node does A\* open next?

- (A) R
- (B) P
- (C) P and Q together
- (D) Q

<details><summary>Show answer</summary>

**(D)** Q

f = g + h: P 11, Q 10, R 12. The smallest is Q.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q53.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q54.** *Hill climbing trouble.* Match each problem with its picture.

| | List I | | List II |
|---|---|---|---|
| **A** | Local maximum | **I** | A narrow high path that single steps miss |
| **B** | Plateau | **II** | Flat ground, no direction looks better |
| **C** | Ridge | **III** | A small hill, not the highest one |
| **D** | Random restart | **IV** | Begin again from another place |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-IV, B-III, C-I, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(A)** A-III, B-II, C-I, D-IV

The last one is a cure, not a problem.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q55.** *English to logic.* Which formula says "Every student likes some subject"?

- (A) ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))
- (B) ∃y (Subject(y) ∧ ∀x (Student(x) → Likes(x, y)))
- (C) ∀x (Student(x) ∧ ∃y (Subject(y) → Likes(x, y)))
- (D) ∃x (Student(x) → ∀y (Subject(y) ∧ Likes(x, y)))

<details><summary>Show answer</summary>

**(A)** ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))

With ∃y in front, **one** subject would have to be liked by all. With ∧ after ∀x, everything in the world would be a student.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q56.** *Joint table.* P(cold and cough) = 0.06, P(cold, no cough) = 0.02, P(no cold, cough) = 0.09. What is P(cold given cough)?

- (A) 0.75
- (B) 0.06
- (C) 0.40
- (D) 0.15

<details><summary>Show answer</summary>

**(C)** 0.40

P(cough) = 0.06 + 0.09 = 0.15 and 0.06/0.15 = 0.4.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q57.** *Semantic networks.* Read the assertion and the reason, then choose.

- **Assertion A:** In a semantic network a sparrow can inherit "has wings" from bird.
- **Reason R:** The arrow "is a" passes properties from the general thing to the special one.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Exceptions, such as a penguin that cannot fly, are stored directly at the special thing.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q58.** *Semantic Web.* An RDF statement consists of

- (A) Entity, table, key
- (B) Header, body, footer
- (C) Class, method, message
- (D) Subject, predicate, object

<details><summary>Show answer</summary>

**(D)** Each triple states one relation, for example (Delhi, isCapitalOf, India).

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q59.** *Clauses.* Which of these are Horn clauses?

- **A.** ¬A ∨ ¬B ∨ C
- **B.** A ∨ B ∨ ¬C
- **C.** ¬A ∨ ¬B
- **D.** A

Options:

- (A) D only
- (B) A, C and D only
- (C) All of them
- (D) C and D only

<details><summary>Show answer</summary>

**(B)** A, C and D only

A Horn clause has at most one positive literal. A ∨ B ∨ ¬C has two.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q60.** *Semantic Web.* Which language is used to query RDF data?

- (A) SPARQL
- (B) OWL
- (C) KQML
- (D) XSLT

<details><summary>Show answer</summary>

**(A)** OWL describes ontologies, XSLT transforms XML and KQML is an agent communication language.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q61.** *Why a DBMS?.* Which are advantages of a DBMS over simple files?

- **A.** Less repeated data
- **B.** Several users can work safely at the same time
- **C.** No need for any backup
- **D.** Access rights can be set

Options:

- (A) D only
- (B) A, B and C only
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

A DBMS makes backup and recovery easier, but not needless.

Topic: [Database concepts and architecture](../../paper-2/unit-04/01-database-concepts-and-architecture.md)

</details>

**Q62.** *Attributes.* Match each kind of attribute with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Composite | **I** | Languages a person speaks |
| **B** | Multivalued | **II** | Full name: first and last |
| **C** | Derived | **III** | Years of service, from the joining date |
| **D** | Key | **IV** | Employee number |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-IV, B-II, C-III, D-I
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Derived values are worked out, so they are usually not stored.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q63.** *Nested loops.* Table R has 40 blocks and S has 300 blocks. Block nested loops use one block for each. How many block reads are needed at least?

- (A) 12,300
- (B) 12,040
- (C) 12,000
- (D) 340

<details><summary>Show answer</summary>

**(B)** 12,040

Smaller table outside: 40 + 40 × 300 = 12,040.

Topic: [Query processing and optimization](../../paper-2/unit-04/06-query-processing-and-optimization.md)

</details>

**Q64.** *Algebra signs.* Match each operation with its result.

| | List I | | List II |
|---|---|---|---|
| **A** | Selection σ | **I** | Some of the rows |
| **B** | Projection π | **II** | Same rows, new names |
| **C** | Division ÷ | **III** | Some of the columns |
| **D** | Renaming ρ | **IV** | Rows linked with **every** row of another table |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-I, B-III, C-IV, D-II
- (C) A-III, B-II, C-IV, D-I
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

Division answers questions with the word "every", such as students who took every course.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q65.** *Logical order.* In which order does SQL work out these parts of a query?

- **A.** SELECT
- **B.** WHERE
- **C.** GROUP BY
- **D.** HAVING
- **E.** FROM

Options:

- (A) E, C, D, A, B
- (B) D, B, C, A, E
- (C) E, B, C, D, A
- (D) C, E, D, B, A

<details><summary>Show answer</summary>

**(C)** E, B, C, D, A

SELECT is written first but worked out late. ORDER BY comes after it.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q66.** *Heuristic.* Which rule usually makes a query quicker?

- (A) Join the largest tables first
- (B) Do Cartesian products first
- (C) Do projections last
- (D) Do selections as early as possible

<details><summary>Show answer</summary>

**(D)** Do selections as early as possible

Early selection makes all later steps smaller.

Topic: [Query processing and optimization](../../paper-2/unit-04/06-query-processing-and-optimization.md)

</details>

**Q67.** *Normal forms.* Match each normal form with what it removes.

| | List I | | List II |
|---|---|---|---|
| **A** | 2NF | **I** | Transitive dependencies of non-key columns |
| **B** | 3NF | **II** | Join dependencies that do not come from keys |
| **C** | 4NF | **III** | Partial dependencies on a key |
| **D** | 5NF | **IV** | Non-trivial multivalued dependencies |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-III, B-IV, C-II, D-I
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-III, B-I, C-IV, D-II

Each step assumes that the earlier forms already hold.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q68.** *Tables from an ER diagram.* Two entity sets E and F are linked by a many-to-many relationship that has one attribute. What is the smallest number of tables?

- (A) 1
- (B) 4
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

One table for E, one for F and one for the relationship, which holds both keys and its attribute.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q69.** *Conflict.* Which pair of operations is **in conflict**?

- (A) T1 writes X, T2 writes Y
- (B) T1 reads X, T1 writes X
- (C) T1 reads X, T2 reads X
- (D) T1 reads X, T2 writes X

<details><summary>Show answer</summary>

**(D)** T1 reads X, T2 writes X

There must be different transactions, the same item and at least one write.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q70.** *Design phases.* Put the phases of database design in order.

- **A.** Collect the requirements
- **B.** Logical design (tables)
- **C.** Physical design (files and indexes)
- **D.** Conceptual design (ER diagram)

Options:

- (A) A, D, B, C
- (B) D, A, B, C
- (C) C, D, A, B
- (D) B, D, A, C

<details><summary>Show answer</summary>

**(A)** A, D, B, C

Between the second and the third phase the DBMS is chosen.

Topic: [Database concepts and architecture](../../paper-2/unit-04/01-database-concepts-and-architecture.md)

</details>

**Q71.** *TLB time.* TLB search takes 10 ns, memory 100 ns, hit rate 90%, one-level page table. What is the average access time?

- (A) 111 ns
- (B) 110 ns
- (C) 210 ns
- (D) 120 ns

<details><summary>Show answer</summary>

**(D)** 120 ns

Hit: 10 + 100 = 110. Miss: 10 + 200 = 210. 0.9 × 110 + 0.1 × 210 = 120.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q72.** *File allocation.* Match each method with its main property.

| | List I | | List II |
|---|---|---|---|
| **A** | Contiguous | **I** | Very quick, but external gaps appear |
| **B** | Linked | **II** | No external gaps, but slow jumps |
| **C** | Indexed | **III** | Linked list kept in one table |
| **D** | FAT | **IV** | Quick jumps, but needs an index block |

Options:

- (A) A-II, B-III, C-IV, D-I
- (B) A-I, B-II, C-IV, D-III
- (C) A-I, B-III, C-II, D-IV
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

FAT makes the jumps of the linked method faster, because the links are together.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q73.** *Priority interrupt.* In a daisy-chain priority interrupt, the highest priority belongs to the device

- (A) Nearest to the CPU on the acknowledge line
- (B) That asked for service first
- (C) With the fastest data rate
- (D) Farthest from the CPU on the acknowledge line

<details><summary>Show answer</summary>

**(A)** The acknowledge signal passes from device to device. The first one with a pending request stops it.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q74.** *Child processes.* What does this program print?

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void) {
    int x = 5;
    if (fork() == 0) { x = x + 3; return 0; }
    wait(0);
    printf("%d", x);
    return 0;
}
```

- (A) 8
- (B) 13
- (C) 5
- (D) 58

<details><summary>Show answer</summary>

**(C)** 5

The child has its own copy of x. Its change does not reach the parent.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q75.** *Next burst.* The last guess was 10 ms and the last burst 6 ms. With α = 0.5, what is the next guess?

- (A) 16 ms
- (B) 10 ms
- (C) 8 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 8 ms

0.5 × 6 + 0.5 × 10 = 8.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q76.** *Address translation.* Pages have 1000 bytes. Page 3 is in frame 7. Where is logical address 3250?

- (A) 10250
- (B) 3725
- (C) 7250
- (D) 7325

<details><summary>Show answer</summary>

**(C)** 7250

3250 is page 3, offset 250. Frame 7 starts at 7000.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q77.** *Thrashing.* Read the assertion and the reason, then choose.

- **Assertion A:** When a system is thrashing, starting more processes raises CPU use.
- **Reason R:** With more processes, each one has fewer frames and waits longer for pages.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

CPU use falls further. The cure is to run fewer processes or add memory.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q78.** *Allocation of frames.* 60 frames are shared in proportion to size by two processes of 30 and 90 pages. They receive

- (A) 30 and 30 frames
- (B) 20 and 40 frames
- (C) 15 and 45 frames
- (D) 30 and 90 frames

<details><summary>Show answer</summary>

**(C)** The total size is 120 pages. 30/120 × 60 = 15 and 90/120 × 60 = 45.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q79.** *Page replacement.* Match each method with its rule for the page to remove.

| | List I | | List II |
|---|---|---|---|
| **A** | FIFO | **I** | The one that came in first |
| **B** | LRU | **II** | The oldest one whose reference bit is 0 |
| **C** | Optimal | **III** | The one that will not be needed for the longest time |
| **D** | Second chance | **IV** | The one not used for the longest time |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-III, D-II

Optimal needs to know the future, so it is used only for comparison.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q80.** *Page number bits.* Logical addresses have 20 bits and a page has 2 KB. How many pages can a process have?

- (A) 256
- (B) 512
- (C) 2048
- (D) 1024

<details><summary>Show answer</summary>

**(B)** 512

2 KB = 2¹¹, so 11 bits are the offset. 20 − 11 = 9 bits: 2⁹ = 512 pages.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q81.** *Codes.* Match each code for the digit 7.

| | List I | | List II |
|---|---|---|---|
| **A** | 8421 BCD | **I** | 0100 |
| **B** | Excess-3 | **II** | 0111 |
| **C** | 2421 | **III** | 1101 |
| **D** | 7 in Gray code | **IV** | 1010 |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-II, C-III, D-I
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-III, D-I

Excess-3 is 7 + 3 = 10. In 2421, 2 + 4 + 1 = 7.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q82.** *Base change.* The number (3F)₁₆ in octal is

- (A) 63
- (B) 37
- (C) 76
- (D) 77

<details><summary>Show answer</summary>

**(D)** 77

3F = 0011 1111 = 111 111 in groups of three = 77. In decimal it is 63.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q83.** *Common bus.* 16 registers of 32 bits share a bus made of multiplexers. How many multiplexers are needed and of which size?

- (A) 32 of size 32 × 1
- (B) 16 of size 32 × 1
- (C) 32 of size 16 × 1
- (D) 16 of size 16 × 1

<details><summary>Show answer</summary>

**(C)** 32 of size 16 × 1

One for each bit, with one input for each register.

Topic: [Register transfer and microoperations](../../paper-2/unit-02/05-register-transfer-and-microoperations.md)

</details>

**Q84.** *Assembler directives.* Which one is a pseudo-instruction, which gives no machine code?

- (A) HLT
- (B) END
- (C) ADD
- (D) LDA

<details><summary>Show answer</summary>

**(B)** END

END and ORG only tell the assembler something.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

</details>

**Q85.** *Stack output.* 1, 2, 3, 4 are pushed in this order, and pops are allowed at any time. Which output is **impossible**?

- (A) 4 1 2 3
- (B) 3 2 4 1
- (C) 1 2 3 4
- (D) 2 1 4 3

<details><summary>Show answer</summary>

**(A)** 4 1 2 3

When 4 comes out first, 3 lies on top, so 3 would have to follow.

Topic: [Arrays, stacks, queues, linked lists](../../paper-2/unit-07/01-arrays-stacks-queues-linked-lists.md)

</details>

**Q86.** *Cycle stealing.* In cycle stealing the DMA controller

- (A) reads the registers of the CPU
- (B) changes the clock speed
- (C) takes the bus for one memory cycle at a time
- (D) stops the CPU for the whole transfer

<details><summary>Show answer</summary>

**(C)** takes the bus for one memory cycle at a time

Taking the bus for a whole block is called **burst mode**.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q87.** *Decoder size.* How many 3-to-8 decoders are needed to build a 6-to-64 decoder out of 3-to-8 decoders only?

- (A) 16
- (B) 9
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(B)** 9

8 for the outputs and 1 to choose among them.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

</details>

**Q88.** *Test and set.* Why must "test and set" be one step that cannot be divided?

- (A) So that the clock can be slower
- (B) So that the program becomes shorter
- (C) So that two processors cannot both see the lock free
- (D) So that the cache is emptied

<details><summary>Show answer</summary>

**(C)** So that two processors cannot both see the lock free

Between a separate test and a separate set, another processor could slip in.

Topic: [Multiprocessors](../../paper-2/unit-02/12-multiprocessors.md)

</details>

**Q89.** *RISC.* Which fit a RISC processor?

- **A.** Only load and store use the memory
- **B.** Many registers
- **C.** Instructions of many different lengths
- **D.** Easy to use with a pipeline

Options:

- (A) A only
- (B) B and D only
- (C) A, B and D only
- (D) D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Different lengths and many addressing modes are typical of CISC.

Topic: [Central processing unit](../../paper-2/unit-02/08-central-processing-unit.md)

</details>

**Q90.** *Two kinds of microcode.* Match each with its property.

| | List I | | List II |
|---|---|---|---|
| **A** | Horizontal | **I** | Chooses the next address |
| **B** | Vertical | **II** | Short words, needs decoders |
| **C** | Control memory | **III** | Holds the microprogram |
| **D** | Sequencer | **IV** | Long words, many signals at once |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-IV, B-II, C-III, D-I
- (C) A-I, B-II, C-IV, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

Horizontal microcode is quicker, vertical microcode saves memory.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

</details>

**Q91.** *From the user to the cable.* Order the OSI layers from top to bottom.

- **A.** Session
- **B.** Physical
- **C.** Application
- **D.** Network

Options:

- (A) A, D, C, B
- (B) C, A, D, B
- (C) A, C, D, B
- (D) B, A, C, D

<details><summary>Show answer</summary>

**(B)** C, A, D, B

The full list is application, presentation, session, transport, network, data link, physical.

Topic: [Network models](../../paper-2/unit-09/03-network-models.md)

</details>

**Q92.** *Satellites.* Which are true?

- **A.** A geostationary satellite seems to stand still
- **B.** A low orbit gives a shorter delay
- **C.** One low satellite covers a country all day long
- **D.** GPS uses satellites in a medium orbit

Options:

- (A) A and D only
- (B) B and D only
- (C) A and B only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

Low satellites move quickly over the sky, so many are needed.

Topic: [Mobile technology](../../paper-2/unit-09/07-mobile-technology.md)

</details>

**Q93.** *Layer and device.* Match each device with the highest layer it normally uses.

| | List I | | List II |
|---|---|---|---|
| **A** | Repeater | **I** | Physical |
| **B** | Switch | **II** | Data link |
| **C** | Router | **III** | Application |
| **D** | Application gateway | **IV** | Network |

Options:

- (A) A-III, B-II, C-IV, D-I
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-II, C-IV, D-III
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(C)** A-I, B-II, C-IV, D-III

A switch reads MAC addresses, a router reads IP addresses.

Topic: [Network models](../../paper-2/unit-09/03-network-models.md)

</details>

**Q94.** *Nyquist.* A noiseless channel has 5 kHz bandwidth and uses 16 levels. What is its largest bit rate?

- (A) 20 kbps
- (B) 160 kbps
- (C) 40 kbps
- (D) 80 kbps

<details><summary>Show answer</summary>

**(C)** 40 kbps

2 × 5000 × log₂ 16 = 10,000 × 4.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q95.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

- **A.** Time to live
- **B.** Header checksum
- **C.** Destination address
- **D.** Fragment offset

Options:

- (A) B and D only
- (B) All of them
- (C) A, B and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

TTL falls by 1, so the checksum must be worked out again. If the router fragments the packet, the offset changes too. The destination stays the same.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q96.** *Protocol and transport.* Match each protocol with its usual transport and port.

| | List I | | List II |
|---|---|---|---|
| **A** | DNS query | **I** | TCP 25 |
| **B** | HTTPS | **II** | UDP 53 |
| **C** | SMTP | **III** | UDP 69 |
| **D** | TFTP | **IV** | TCP 443 |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-II, B-IV, C-I, D-III
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-I, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-II, B-IV, C-I, D-III

Short questions such as DNS queries go over UDP. Mail and web need a reliable stream, so they use TCP.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q97.** *Number of keys.* 12 people want to talk secretly, each pair with its own secret key. How many keys are needed?

- (A) 132
- (B) 66
- (C) 24
- (D) 12

<details><summary>Show answer</summary>

**(B)** 66

12 × 11/2 = 66. With public-key methods 12 pairs of keys would be enough.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q98.** *Decibel.* A signal goes from 10 mW to 0.1 mW. What is the loss?

- (A) 2 dB
- (B) 20 dB
- (C) 10 dB
- (D) 100 dB

<details><summary>Show answer</summary>

**(B)** 20 dB

10 × log₁₀(100) = 20.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q99.** *Mesh.* How many lines does a full mesh of 8 devices need?

- (A) 64
- (B) 8
- (C) 28
- (D) 56

<details><summary>Show answer</summary>

**(C)** 28

8 × 7/2 = 28.

Topic: [Networks and topologies](../../paper-2/unit-09/02-networks-and-topologies.md)

</details>

**Q100.** *Hamming distance.* A code has smallest distance 7. How many wrong bits can it always correct?

- (A) 3
- (B) 6
- (C) 7
- (D) 4

<details><summary>Show answer</summary>

**(A)** 3

Correcting t errors needs distance 2t + 1. 2 × 3 + 1 = 7.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>
