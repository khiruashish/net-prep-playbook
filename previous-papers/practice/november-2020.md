# November 2020: practice paper

[2020 past papers](../2020.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real November 2020 paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Inclusion-exclusion.* How many numbers from 1 to 300 divide by 4 or by 6?

- (A) 75
- (B) 125
- (C) 112
- (D) 100

<details><summary>Show answer</summary>

**(D)** 100

75 + 50 − 25 (those that divide by 12) = 100.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q2.** *Onto functions.* In how many ways can 5 different tasks go to 2 people if each person gets at least one?

- (A) 10
- (B) 25
- (C) 32
- (D) 30

<details><summary>Show answer</summary>

**(D)** 30

2⁵ − 2 = 30. The two cases where one person gets everything are removed.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q3.** *Everyday sentences.* B(x) means "x is a bird" and F(x) means "x can fly". Match.

| | List I | | List II |
|---|---|---|---|
| **A** | All birds can fly | **I** | ∀x (B(x) → ¬F(x)) |
| **B** | Some birds can fly | **II** | ∃x (B(x) ∧ ¬F(x)) |
| **C** | No bird can fly | **III** | ∃x (B(x) ∧ F(x)) |
| **D** | Some birds cannot fly | **IV** | ∀x (B(x) → F(x)) |

Options:

- (A) A-III, B-IV, C-I, D-II
- (B) A-IV, B-I, C-III, D-II
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(C)** A-IV, B-III, C-I, D-II

"All" goes with →. "Some" goes with ∧.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q4.** *Resource levelling.* Resource levelling in a project network mainly works by

- (A) Shifting non-critical activities within their float
- (B) Shortening every critical activity
- (C) Raising the number of workers each day
- (D) Removing dummy activities

<details><summary>Show answer</summary>

**(A)** Moving activities that have float smooths the daily demand without changing the project time.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q5.** *Set-associative.* A 4-way cache has 256 blocks of 16 bytes. Addresses have 24 bits. How many tag bits are there?

- (A) 16
- (B) 14
- (C) 12
- (D) 10

<details><summary>Show answer</summary>

**(B)** 14

256/4 = 64 sets: 6 bits. Offset: 4 bits. 24 − 6 − 4 = 14.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q6.** *Fetch and execute.* Put the steps in order.

- **A.** AR ← PC
- **B.** Find the effective address
- **C.** Execute
- **D.** Decode the operation code
- **E.** IR ← M[AR], PC ← PC + 1

Options:

- (A) A, C, E, B, D
- (B) E, A, D, C, B
- (C) E, C, D, A, B
- (D) A, E, D, B, C

<details><summary>Show answer</summary>

**(D)** A, E, D, B, C

The effective address is needed only by instructions that use memory.

Topic: [Basic computer organization](../../paper-2/unit-02/06-basic-computer-organization.md)

</details>

**Q7.** *Hazards.* Match each hazard with its cause.

| | List I | | List II |
|---|---|---|---|
| **A** | Structural | **I** | A result is needed before it is ready |
| **B** | Data | **II** | The target of a jump is not known yet |
| **C** | Control | **III** | Two instructions need the same unit |
| **D** | Forwarding | **IV** | Passes a result on early: a cure |

Options:

- (A) A-IV, B-III, C-II, D-I
- (B) A-III, B-II, C-IV, D-I
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-III, B-I, C-II, D-IV

Branch prediction helps against control hazards.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q8.** *Unknown base.* (34) in base b equals (22) in base 10. What is b?

- (A) 5
- (B) 7
- (C) 6
- (D) 8

<details><summary>Show answer</summary>

**(C)** 6

3b + 4 = 22, so b = 6.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q9.** *Loops.* for (i = 1; i &lt;= n; i = i \* 2) for (j = 0; j &lt; n; j++) work(); How often does work() run?

- (A) About log n times
- (B) About 2n times
- (C) About n² times
- (D) About n log n times

<details><summary>Show answer</summary>

**(D)** About n log n times

The outer loop doubles i, so it runs log n times. The inner loop always runs n times.

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q10.** *HTML.* Match each tag with its use.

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

**Q11.** *Macro.* What does this program print?

```c
#include <stdio.h>
#define DOUBLE(x) x + x
int main(void) {
    printf("%d", 3 * DOUBLE(4));
    return 0;
}
```

- (A) 12
- (B) 16
- (C) 24
- (D) 28

<details><summary>Show answer</summary>

**(B)** 16

The macro is pasted as text: 3 \* 4 + 4 = 16. With brackets, ((x) + (x)), the answer would be 24.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q12.** *Call by value.* Read the assertion and the reason, then choose.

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

**Q13.** *Vs of big data.* Match each V with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Volume | **I** | Tables, texts, pictures, sound |
| **B** | Velocity | **II** | Data arrive quickly |
| **C** | Variety | **III** | Can we trust the data? |
| **D** | Veracity | **IV** | Very much data |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-I, B-IV, C-II, D-III
- (C) A-II, B-III, C-I, D-IV
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(D)** A-IV, B-II, C-I, D-III

Value is often named as the fifth V.

Topic: [Big data and NoSQL](../../paper-2/unit-04/09-big-data-and-nosql.md)

</details>

**Q14.** *BCNF.* Read the assertion and the reason, then choose.

- **Assertion A:** A table can be in 3NF but not in BCNF.
- **Reason R:** Every dependency X → A that 3NF allows has a superkey as X.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

3NF also allows X → A when A is part of a candidate key. That exception is the only difference between the two.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q15.** *Page replacement.* Match each method with its rule for the page to remove.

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

**Q16.** *Disk scheduling.* Which statements are true?

- **A.** SSTF can make a far request wait very long
- **B.** C-SCAN serves requests in one direction only
- **C.** LOOK always goes to the last track of the disk
- **D.** FCFS never starves a request

Options:

- (A) A, C and D only
- (B) A, B and D only
- (C) A, B and C only
- (D) A and B only

<details><summary>Show answer</summary>

**(B)** A, B and D only

LOOK turns round at the last **request**. SCAN goes to the end of the disk.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q17.** *File sharing.* In session semantics, the writes made to an open file become visible to other users

- (A) Only after the system restarts
- (B) Immediately
- (C) Never, because shared files cannot be changed
- (D) In sessions opened after the file is closed

<details><summary>Show answer</summary>

**(D)** Under UNIX semantics, in contrast, writes are visible at once.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q18.** *Best fit.* Free holes in order: 300, 120, 500, 200 KB. Which hole does best fit give to a 180 KB process?

- (A) 200 KB
- (B) 120 KB
- (C) 300 KB
- (D) 500 KB

<details><summary>Show answer</summary>

**(A)** 200 KB

Best fit takes the smallest hole that is large enough. First fit would take 300 and worst fit 500.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q19.** *Design patterns.* Match each pattern with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Singleton | **I** | Create objects without naming the exact class |
| **B** | Observer | **II** | Only one object of the class |
| **C** | Factory | **III** | Tell all listeners about a change |
| **D** | Adapter | **IV** | Make two unlike interfaces fit |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-III, C-I, D-II
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(C)** A-II, B-III, C-I, D-IV

Singleton and Factory create objects. Adapter is structural. Observer is about behaviour.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q20.** *Lehman.* One of Lehman's laws says that a program in use

- (A) becomes simpler by itself
- (B) never needs a change
- (C) loses its bugs with time
- (D) must be changed again and again to stay useful

<details><summary>Show answer</summary>

**(D)** must be changed again and again to stay useful

Another law says that it grows more complex unless work is done against it.

Topic: [Configuration management](../../paper-2/unit-06/07-configuration-management.md)

</details>

**Q21.** *COCOMO modes.* Match each mode with its project.

| | List I | | List II |
|---|---|---|---|
| **A** | Organic | **I** | Small team, familiar problem |
| **B** | Semi-detached | **II** | Used in intermediate COCOMO |
| **C** | Embedded | **III** | Mixed team, medium size |
| **D** | Cost drivers | **IV** | Tight limits of hardware and rules |

Options:

- (A) A-I, B-II, C-IV, D-III
- (B) A-I, B-III, C-IV, D-II
- (C) A-II, B-III, C-I, D-IV
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

The last line belongs to a stage of the model, not to a mode.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q22.** *Earned value.* BCWP is ₹90,000 and ACWP is ₹1,00,000. What is the cost performance index?

- (A) 1.90
- (B) 1.11
- (C) 0.10
- (D) 0.90

<details><summary>Show answer</summary>

**(D)** 0.90

90/100 = 0.9: below 1, so the project is too dear.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q23.** *Smallest AVL tree.* The height of one node is 0. What is the smallest number of nodes in an AVL tree of height 4?

- (A) 31
- (B) 12
- (C) 7
- (D) 20

<details><summary>Show answer</summary>

**(B)** 12

N(h) = N(h − 1) + N(h − 2) + 1: 1, 2, 4, 7, 12.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q24.** *Heap array.* A max-heap is stored as [50, 30, 40, 10, 20, 35]. After the largest item is removed, what is the array?

- (A) [40, 30, 20, 10, 35]
- (B) [40, 35, 30, 10, 20]
- (C) [40, 30, 35, 10, 20]
- (D) [35, 30, 40, 10, 20]

<details><summary>Show answer</summary>

**(C)** [40, 30, 35, 10, 20]

Put the last item, 35, at the top. Its larger child is 40, so they swap. 35 has no larger child now.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q25.** *Master theorem.* T(n) = 8T(n/2) + n². The solution is

- (A) Θ(n² log n)
- (B) Θ(n⁸)
- (C) Θ(n²)
- (D) Θ(n³)

<details><summary>Show answer</summary>

**(D)** Θ(n³)

n to the power log₂ 8 is n³, which is larger than n².

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q26.** *Dijkstra.* Roads: S–A 4, S–B 1, B–A 2, A–C 5, B–C 8. What is the shortest distance from S to C?

- (A) 8
- (B) 9
- (C) 7
- (D) 10

<details><summary>Show answer</summary>

**(A)** 8

S–B–A–C = 1 + 2 + 5 = 8. S–B–C is 9 and S–A–C is 9.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q27.** *Deterministic PDA.* Read the assertion and the reason, then choose.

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

**Q28.** *Regular expression.* Which expression describes all words over {a, b} that contain **no** two a's side by side?

- (A) (a + b)\*bb(a + b)\*
- (B) (ab + ba)\*
- (C) (b + ab)\*
- (D) (b + ab)\*(a + ε)

<details><summary>Show answer</summary>

**(D)** (b + ab)\*(a + ε)

Every a must be followed by b, except perhaps the last one. (b + ab)\* alone misses words that end in a, such as "a".

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q29.** *Automata and languages.* Match each machine with its language family.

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

**Q30.** *DAG.* How many inner nodes (operations) has the DAG of (a + b) × (a + b)?

- (A) 3
- (B) 4
- (C) 1
- (D) 2

<details><summary>Show answer</summary>

**(D)** 2

The repeated part a + b is drawn only once: one + and one ×.

Topic: [Run-time system and intermediate code](../../paper-2/unit-08/08-run-time-system-and-intermediate-code.md)

</details>

**Q31.** *Hamming distance.* A code has smallest distance 7. How many wrong bits can it always correct?

- (A) 3
- (B) 6
- (C) 7
- (D) 4

<details><summary>Show answer</summary>

**(A)** 3

Correcting t errors needs distance 2t + 1. 2 × 3 + 1 = 7.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q32.** *Diffie-Hellman.* p = 13, g = 2. Asha's secret is 3 and Bala's secret is 5. What is their common key?

- (A) 2
- (B) 6
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(C)** 8

Asha sends 2³ mod 13 = 8. Bala works out 8⁵ mod 13 = 8. The other way: 2⁵ mod 13 = 6 and 6³ mod 13 = 8.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q33.** *Multiple access.* Match each method with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Pure ALOHA | **I** | Try to avoid clashes, used in Wi-Fi |
| **B** | Token passing | **II** | All send together with different codes |
| **C** | CSMA/CA | **III** | Send at any moment |
| **D** | CDMA | **IV** | Send only while holding the token |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-I, D-II

Wi-Fi cannot easily notice a clash while sending, so it avoids clashes instead.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q34.** *Transfer.* How long does it take to **send out** a file of 2 MB (16 million bits) at 8 Mbps?

- (A) 16 s
- (B) 0.25 s
- (C) 4 s
- (D) 2 s

<details><summary>Show answer</summary>

**(D)** 2 s

16/8 = 2. The travel time of the signal would be added.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q35.** *Space of DFS.* Branching factor 3, largest depth 10. How does the memory of depth-first **tree** search grow?

- (A) With 3 + 10¹⁰
- (B) With 3¹⁰
- (C) With 10³
- (D) With 3 × 10

<details><summary>Show answer</summary>

**(D)** With 3 × 10

DFS stores one path and the brothers along it: O(bm). BFS would need O(bᵈ).

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q36.** *Turing test.* In the Turing test, a machine passes if

- (A) it wins a game of chess
- (B) it calculates faster than a human
- (C) a person cannot tell it from a human in conversation
- (D) it knows all facts

<details><summary>Show answer</summary>

**(C)** a person cannot tell it from a human in conversation

It tests behaviour, not consciousness.

Topic: [Approaches to AI](../../paper-2/unit-10/01-approaches-to-ai.md)

</details>

**Q37.** *English to logic.* Which formula says "Every student likes some subject"?

- (A) ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))
- (B) ∃y (Subject(y) ∧ ∀x (Student(x) → Likes(x, y)))
- (C) ∀x (Student(x) ∧ ∃y (Subject(y) → Likes(x, y)))
- (D) ∃x (Student(x) → ∀y (Subject(y) ∧ Likes(x, y)))

<details><summary>Show answer</summary>

**(A)** ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))

With ∃y in front, **one** subject would have to be liked by all. With ∧ after ∀x, everything in the world would be a student.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q38.** *Tautologies.* Which formulas are always true?

- **A.** p → (p ∨ q)
- **B.** (p ∨ q) → p
- **C.** (p ∧ q) → p
- **D.** p ∨ ¬p

Options:

- (A) D only
- (B) A only
- (C) C and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

The second fails when p is false and q is true.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q39.** *Relations on people.* Match each relation with its property.

| | List I | | List II |
|---|---|---|---|
| **A** | Has the same birthday as | **I** | Equivalence relation |
| **B** | Is taller than | **II** | Transitive, never reflexive |
| **C** | Is married to | **III** | Reflexive and transitive |
| **D** | Is at least as old as | **IV** | Symmetric, not transitive |

Options:

- (A) A-I, B-II, C-IV, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-II, C-I, D-IV
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(A)** A-I, B-II, C-IV, D-III

"Same as" relations are usually equivalence relations.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q40.** *Quantifiers.* The letters stand for whole numbers (positive, negative or zero). Which are true?

- **A.** ∀x ∃y (y = x + 3)
- **B.** ∃y ∀x (y > x)
- **C.** ∃x ∀y (xy = x)
- **D.** ∀x (x² > x)

Options:

- (A) A only
- (B) A, B and C only
- (C) A and B only
- (D) A and C only

<details><summary>Show answer</summary>

**(D)** A and C only

No number is larger than all others, so the second is false. In the third, x = 0 works. In the fourth, x = 0 and x = 1 fail.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q41.** *Activation record.* Which is **not** in an activation record?

- (A) The local variables
- (B) The return address
- (C) The code of the function
- (D) The parameters

<details><summary>Show answer</summary>

**(C)** The code of the function

The code exists only once, however often the function is called.

Topic: [Run-time system and intermediate code](../../paper-2/unit-08/08-run-time-system-and-intermediate-code.md)

</details>

**Q42.** *Group size.* In a K-map with 4 variables, a group of 8 ones gives a term with

- (A) 3 letters
- (B) 2 letters
- (C) 1 letter
- (D) 4 letters

<details><summary>Show answer</summary>

**(C)** 1 letter

Each doubling of the group removes one letter: 4 − 3 = 1.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

</details>

**Q43.** *Stalls.* The ideal CPI is 1. 25% of the instructions are loads, and 40% of the loads cause 1 stall. What is the real CPI?

- (A) 1.65
- (B) 1.10
- (C) 1.40
- (D) 1.25

<details><summary>Show answer</summary>

**(B)** 1.10

0.25 × 0.4 × 1 = 0.1 extra.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q44.** *Memory of multiprocessors.* Which are true?

- **A.** In UMA, all memory is equally far from every processor
- **B.** In NUMA, the own memory is quicker
- **C.** In a loosely coupled system all processors share one memory
- **D.** Private caches can cause coherence problems

Options:

- (A) A, B and D only
- (B) A only
- (C) D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Loosely coupled processors have their own memory and send messages.

Topic: [Multiprocessors](../../paper-2/unit-02/12-multiprocessors.md)

</details>

**Q45.** *XML.* Which rules must a well-formed XML document obey?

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

**Q46.** *Bézier curves.* Which are true?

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

**Q47.** *Shading quality.* Order these from the simplest to the best looking.

- **A.** Gouraud shading
- **B.** Phong shading
- **C.** Flat shading

Options:

- (A) C, A, B
- (B) B, A, C
- (C) B, C, A
- (D) C, B, A

<details><summary>Show answer</summary>

**(A)** C, A, B

Flat uses one colour for each face, Gouraud blends colours, and Phong blends the normals.

Topic: [3-D graphics](../../paper-2/unit-03/09-3-d-graphics.md)

</details>

**Q48.** *Serialisable?.* The schedule is r1(X), w2(X), w1(X). What is it?

- (A) Conflict serialisable as T2, T1
- (B) Not conflict serialisable
- (C) Serial
- (D) Conflict serialisable as T1, T2

<details><summary>Show answer</summary>

**(B)** Not conflict serialisable

r1 before w2 gives T1 → T2, and w2 before w1 gives T2 → T1: a loop.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q49.** *ISO 9126.* Which is NOT one of the six main quality characteristics of ISO 9126?

- (A) Efficiency
- (B) Usability
- (C) Portability
- (D) Testability

<details><summary>Show answer</summary>

**(D)** The six are functionality, reliability, usability, efficiency, maintainability and portability. Testability is a sub-characteristic of maintainability.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q50.** *UML.* Match each diagram with its question.

| | List I | | List II |
|---|---|---|---|
| **A** | Class | **I** | Which messages are sent, in which order? |
| **B** | Sequence | **II** | Which classes exist, and how are they linked? |
| **C** | State | **III** | How does one object change over time? |
| **D** | Use case | **IV** | Who uses the system for what? |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-III, B-I, C-II, D-IV
- (C) A-II, B-I, C-III, D-IV
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-III, D-IV

Class diagrams are static. The others show behaviour.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q51.** *Which box?.* Match each method with its kind.

| | List I | | List II |
|---|---|---|---|
| **A** | Equivalence partitioning | **I** | Plants small mistakes to check the tests |
| **B** | Boundary value analysis | **II** | Black box, groups of similar inputs |
| **C** | Basis path testing | **III** | White box, independent paths |
| **D** | Mutation testing | **IV** | Black box, edges of the groups |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-I, C-III, D-II
- (C) A-I, B-IV, C-III, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-III, D-I

White box needs the code. Black box needs only the description.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q52.** *Notation.* Which are true?

- **A.** 3n + 5 is O(n)
- **B.** n is O(n²)
- **C.** n² is O(n)
- **D.** 5n² + n is Θ(n²)

Options:

- (A) A and D only
- (B) A and B only
- (C) A, B and D only
- (D) A only

<details><summary>Show answer</summary>

**(C)** A, B and D only

O gives an upper limit, and the limit need not be close.

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q53.** *Planar limit.* What is the largest number of edges of a simple planar graph with 7 vertices?

- (A) 12
- (B) 21
- (C) 14
- (D) 15

<details><summary>Show answer</summary>

**(D)** 15

3V − 6 = 15.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q54.** *Steganography.* Hiding a message in the least significant bits of an image so that nobody suspects it is

- (A) Steganography
- (B) A digital signature
- (C) Hashing
- (D) Symmetric encryption

<details><summary>Show answer</summary>

**(A)** Steganography hides that a message exists. Encryption hides only its meaning.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q55.** *Decidable.* Which are decidable?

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

Topic: [Unsolvable problems](../../paper-2/unit-08/05-unsolvable-problems.md)

</details>

**Q56.** *Linear grammars.* The grammar S → aA, A → Sb \| b generates

- (A) a⁺b⁺, which is regular
- (B) {aⁿbⁿ : n ≥ 1}, which is not regular
- (C) {aⁿbⁿ : n ≥ 0}, which is not regular
- (D) {aⁿbⁿ : n ≥ 1}, which is regular

<details><summary>Show answer</summary>

**(B)** S gives aSb or ab. Mixing right-linear and left-linear rules can leave the class of regular languages.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q57.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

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

**Q58.** *Internet of Things.* Which fit the Internet of Things?

- **A.** Sensors that send small messages
- **B.** MQTT with a broker
- **C.** Devices that always have strong processors
- **D.** Edge computing near the device

Options:

- (A) A, B and D only
- (B) A and D only
- (C) A only
- (D) B only

<details><summary>Show answer</summary>

**(A)** A, B and D only

Many devices are weak and run on a battery.

Topic: [Cloud and Internet of Things](../../paper-2/unit-09/08-cloud-and-internet-of-things.md)

</details>

**Q59.** *Reverse DNS.* Which DNS record maps an IP address to a name?

- (A) PTR
- (B) CNAME
- (C) A
- (D) MX

<details><summary>Show answer</summary>

**(A)** A maps a name to an IPv4 address, MX gives the mail server and CNAME gives an alias.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q60.** *Firewall.* By which of these can a packet-filtering firewall decide?

- **A.** Source address
- **B.** Destination port
- **C.** Protocol, such as TCP or UDP
- **D.** The meaning of an e-mail attachment

Options:

- (A) A only
- (B) A, B and C only
- (C) C only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(B)** A, B and C only

A packet filter looks only at headers. Looking at the content needs an application gateway.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q61.** *Resolution proof.* Put the steps in order.

- **A.** Write everything in logic
- **B.** Add the opposite of the goal
- **C.** Resolve until the empty clause appears
- **D.** Change it to clauses

Options:

- (A) A, D, C, B
- (B) C, A, B, D
- (C) D, B, A, C
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(D)** A, D, B, C

The empty clause is a contradiction, so the goal must be true.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q62.** *Reasoning.* Match each kind with its direction.

| | List I | | List II |
|---|---|---|---|
| **A** | Forward chaining | **I** | Add the opposite and look for a contradiction |
| **B** | Backward chaining | **II** | From an effect to a likely cause |
| **C** | Resolution | **III** | From known facts to new facts |
| **D** | Abduction | **IV** | From the goal back to facts |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

Doctors often use abduction: fever could mean an infection. It is useful but not certain.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q63.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q64.** *Divisor order.* In the set {2, 3, 4, 6, 12} ordered by "divides", which items are minimal?

- (A) 12
- (B) 2 and 3
- (C) 1
- (D) 2 only

<details><summary>Show answer</summary>

**(B)** 2 and 3

Nothing else in the set divides 2 or 3. There are two minimal items, so there is no least item. 12 is the greatest.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q65.** *Modes of transfer.* Match each mode with its behaviour.

| | List I | | List II |
|---|---|---|---|
| **A** | Programmed I/O | **I** | Devices use memory addresses |
| **B** | Interrupt-driven | **II** | The CPU keeps asking the device |
| **C** | DMA | **III** | Blocks move without the CPU |
| **D** | Memory-mapped I/O | **IV** | The device calls when it is ready |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-II, B-III, C-IV, D-I
- (C) A-II, B-IV, C-I, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-IV, C-III, D-I

The last one is a way of addressing, not of moving data.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q66.** *Matrices.* Match each change with its effect on (x, y).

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

**Q67.** *Keys.* Which statements are true?

- **A.** Every candidate key is a superkey
- **B.** Every superkey is a candidate key
- **C.** A table can have several candidate keys
- **D.** A primary key may contain a null value

Options:

- (A) A and D only
- (B) C and D only
- (C) A and C only
- (D) B and C only

<details><summary>Show answer</summary>

**(C)** A and C only

A candidate key is a smallest superkey. One candidate key becomes the primary key, which can never be null.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q68.** *CMM levels.* Match each level with its key phrase.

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

**Q69.** *Searches.* Match each search with the node it opens next.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first | **I** | The smallest g(n) + h(n) |
| **B** | Uniform cost | **II** | The shallowest |
| **C** | Greedy best-first | **III** | The smallest h(n) |
| **D** | A\* | **IV** | The smallest g(n) |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-IV, C-III, D-I
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(C)** A-II, B-IV, C-III, D-I

g is the cost so far and h is the guess for the rest.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q70.** *Which method.* A graph has some **negative** edges but no negative loop. Which method finds the shortest paths from one start?

- (A) Breadth-first search
- (B) Dijkstra
- (C) Bellman-Ford
- (D) Prim

<details><summary>Show answer</summary>

**(C)** Bellman-Ford

Dijkstra fixes a distance too early when a later edge can be negative.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q71.** *Which class.* A Turing machine halts on every input. The language it accepts is

- (A) Recursively enumerable but not recursive
- (B) Always regular
- (C) Not computable
- (D) Recursive (decidable)

<details><summary>Show answer</summary>

**(D)** Recursive (decidable)

Always halting means that it always answers yes or no.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q72.** *From the user to the cable.* Order the OSI layers from top to bottom.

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

**Q73.** *Hill climbing trouble.* Match each problem with its picture.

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

**Q74.** *Relation "divides".* On the positive whole numbers, "a divides b" is

- **A.** Reflexive
- **B.** Symmetric
- **C.** Antisymmetric
- **D.** Transitive

Options:

- (A) C only
- (B) A, B and C only
- (C) A and C only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

2 divides 6, but 6 does not divide 2. The other three make it a partial order.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q75.** *Flynn's classes.* Match each class with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | SISD | **I** | Vector or array processor |
| **B** | SIMD | **II** | Classic one-processor computer |
| **C** | MISD | **III** | Multicore computer |
| **D** | MIMD | **IV** | Hardly ever built |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-IV, D-III

S is single and M is multiple; I is instruction and D is data.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q76.** *Spline continuity.* Two curve sections meet at a point. Their tangent vectors there have the same direction but different lengths. The strongest continuity that must hold is

- (A) C¹
- (B) C²
- (C) C⁰ only
- (D) G¹

<details><summary>Show answer</summary>

**(D)** G¹ needs only the same tangent direction. C¹ needs equal first derivatives, including length.

Topic: [3-D graphics](../../paper-2/unit-03/09-3-d-graphics.md)

</details>

**Q77.** *Cohesion.* Order these from weakest to strongest.

- **A.** Coincidental
- **B.** Temporal
- **C.** Functional
- **D.** Communicational

Options:

- (A) A, B, D, C
- (B) C, B, A, D
- (C) D, B, C, A
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(A)** A, B, D, C

The full order is coincidental, logical, temporal, procedural, communicational, sequential, functional.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q78.** *Unique tree.* Read the assertion and the reason, then choose.

- **Assertion A:** If all edge weights are different, there is only one minimum spanning tree.
- **Reason R:** Kruskal and Prim always choose the edges in the same order.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

A is a known fact. Kruskal takes the lightest edge anywhere and Prim the lightest edge that leaves its tree, so the orders usually differ.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q79.** *Expression to small DFA.* Put the usual steps from a regular expression to a smallest DFA in order.

- **A.** Build an NFA with ε-moves
- **B.** Join states that behave the same
- **C.** Write the regular expression
- **D.** Use the subset construction

Options:

- (A) C, B, A, D
- (B) B, C, D, A
- (C) C, D, B, A
- (D) C, A, D, B

<details><summary>Show answer</summary>

**(D)** C, A, D, B

The subset construction makes the DFA. Joining equal states comes last.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q80.** *Stars and bars.* In how many ways can 9 equal pens go to 4 children?

- (A) 495
- (B) 220
- (C) 126
- (D) 84

<details><summary>Show answer</summary>

**(B)** 220

C(9 + 3, 3) = C(12, 3) = 220.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q81.** *Control unit.* Compared with a hardwired control unit, a microprogrammed one is

- (A) easier to change but slower
- (B) faster but harder to change
- (C) slower and harder to change
- (D) faster and easier to change

<details><summary>Show answer</summary>

**(A)** easier to change but slower

Its control signals are read from a control memory, and this costs time.

Topic: [Basic computer organization](../../paper-2/unit-02/06-basic-computer-organization.md)

</details>

**Q82.** *Light.* Match each part of the light with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Ambient | **I** | Same everywhere, from all sides |
| **B** | Diffuse | **II** | Bright spot that depends on the viewer |
| **C** | Specular | **III** | Light gets weaker with distance |
| **D** | Attenuation | **IV** | Depends on the angle of the light only |

Options:

- (A) A-IV, B-II, C-I, D-III
- (B) A-I, B-III, C-IV, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-IV, C-II, D-III

The Phong model adds the first three.

Topic: [3-D graphics](../../paper-2/unit-03/09-3-d-graphics.md)

</details>

**Q83.** *Warehouse words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Fact table | **I** | Describes who, what, when and where |
| **B** | Dimension table | **II** | Holds the measured numbers |
| **C** | Star schema | **III** | Dimensions are split into further tables |
| **D** | Snowflake schema | **IV** | One fact table with simple dimensions around it |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-II, B-IV, C-I, D-III
- (C) A-II, B-I, C-IV, D-III
- (D) A-III, B-I, C-IV, D-II

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

A galaxy (fact constellation) has several fact tables.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q84.** *Waiting processes.* A semaphore has the value −4. What does this mean, if negative values are allowed?

- (A) 4 places are free
- (B) 4 processes are inside
- (C) An error has happened
- (D) 4 processes are waiting

<details><summary>Show answer</summary>

**(D)** 4 processes are waiting

The size of a negative value is the number of processes in the queue.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q85.** *Risk exposure.* A project planned to reuse 40 components, but only 75% may be usable. Each missing one needs 100 LOC at ₹15 per LOC. If the probability of this risk is 0.6, the risk exposure is

- (A) ₹27,000
- (B) ₹15,000
- (C) ₹36,000
- (D) ₹9,000

<details><summary>Show answer</summary>

**(D)** 10 components must be written: 10 × 100 × 15 = ₹15,000. Exposure = 0.6 × 15,000 = ₹9,000.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q86.** *Kruskal.* Put the steps in order.

- **A.** Sort the edges by weight
- **B.** Keep it if it closes no loop
- **C.** Take the lightest edge not yet looked at
- **D.** Stop when V − 1 edges are kept

Options:

- (A) A, B, D, C
- (B) A, D, B, C
- (C) A, C, B, D
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(C)** A, C, B, D

Taking and testing edges repeats until the tree is complete.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q87.** *Halting.* Read the assertion and the reason, then choose.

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

Topic: [Unsolvable problems](../../paper-2/unit-08/05-unsolvable-problems.md)

</details>

**Q88.** *Changing the signal.* Match each word with its change.

| | List I | | List II |
|---|---|---|---|
| **A** | Line coding | **I** | Analogue data to analogue signal |
| **B** | PCM | **II** | Digital data to digital signal |
| **C** | FSK | **III** | Analogue data to digital signal |
| **D** | AM | **IV** | Digital data to analogue signal |

Options:

- (A) A-II, B-III, C-IV, D-I
- (B) A-I, B-III, C-II, D-IV
- (C) A-I, B-III, C-IV, D-II
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-III, C-IV, D-I

A modem changes between digital and analogue.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q89.** *RSA keys.* p = 5, q = 11 and e = 3. What is the private exponent d?

- (A) 37
- (B) 7
- (C) 13
- (D) 27

<details><summary>Show answer</summary>

**(D)** 27

φ(n) = 4 × 10 = 40. 3 × 27 = 81 = 2 × 40 + 1, so 3 × 27 leaves the remainder 1.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q90.** *Iterative deepening.* Read the assertion and the reason, then choose.

- **Assertion A:** Iterative deepening needs as much memory as breadth-first search.
- **Reason R:** It runs depth-first search again and again with a growing depth limit.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Because it works depth-first, it stores only one path and the brothers along it.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q91.** *RAID 5 space.* Five disks of 2 TB form RAID 5. How much data can be stored?

- (A) 6 TB
- (B) 10 TB
- (C) 5 TB
- (D) 8 TB

<details><summary>Show answer</summary>

**(D)** 8 TB

One disk's worth of space goes to parity: 4 × 2 = 8 TB.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q92.** *Bitmap.* A disk of 64 GB has blocks of 4 KB. How large is the free-space bitmap?

- (A) 2 MB
- (B) 4 MB
- (C) 512 KB
- (D) 16 MB

<details><summary>Show answer</summary>

**(A)** 2 MB

2³⁶/2¹² = 2²⁴ blocks, one bit each. 2²⁴/8 = 2²¹ bytes = 2 MB.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q93.** *Rotation.* A disk turns 6000 times a minute. What is the average rotational delay?

- (A) 2.5 ms
- (B) 10 ms
- (C) 5 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 5 ms

100 turns a second: 10 ms for one turn. On average, half a turn: 5 ms.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q94.** *SSTF.* The head is at 40. Requests: 60, 25, 90, 10. How far does the head move with SSTF?

- (A) 80
- (B) 130
- (C) 145
- (D) 110

<details><summary>Show answer</summary>

**(D)** 110

Nearest first: 25 (15), 10 (15), then 60 (50), 90 (30). Total 110.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q95.** *Tape.* Read the assertion and the reason, then choose.

- **Assertion A:** A tape is a poor place for data that must be reached in random order.
- **Reason R:** Tapes are a cheap way to keep large backups.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The real reason for A is that a tape has to be wound past all the data in between.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q96.** *Not equal to all.* Prices in shop S: 40, 55, 70. Which prices satisfy price > ALL (prices in S)?

- (A) Those above 40
- (B) None, because ALL needs equality
- (C) Those above 55
- (D) Only those above 70

<details><summary>Show answer</summary>

**(D)** Only those above 70

Larger than all means larger than the largest. > ANY would mean above 40.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q97.** *SQL families.* Match each command with its family.

| | List I | | List II |
|---|---|---|---|
| **A** | CREATE | **I** | DML |
| **B** | INSERT | **II** | DCL |
| **C** | GRANT | **III** | DDL |
| **D** | COMMIT | **IV** | TCL |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

DDL shapes tables, DML handles rows, DCL gives rights, TCL handles transactions.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q98.** *Removing things.* Match each command with its effect.

| | List I | | List II |
|---|---|---|---|
| **A** | DELETE | **I** | Removes one column |
| **B** | TRUNCATE | **II** | Removes chosen rows |
| **C** | DROP | **III** | Removes the table itself |
| **D** | ALTER … DROP COLUMN | **IV** | Removes all rows, keeps the table |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-IV, B-I, C-III, D-II
- (C) A-IV, B-II, C-III, D-I
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-IV, C-III, D-I

Only DELETE takes a WHERE part.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q99.** *UNION.* Which statements are true?

- **A.** UNION removes repeated rows
- **B.** UNION ALL keeps repeated rows
- **C.** The two queries may have different numbers of columns
- **D.** INTERSECT keeps rows found in both results

Options:

- (A) A only
- (B) A, B and D only
- (C) B, C and D only
- (D) All of them

<details><summary>Show answer</summary>

**(B)** A, B and D only

Both queries must have the same number of columns with matching types.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q100.** *NULL.* Read the assertion and the reason, then choose.

- **Assertion A:** WHERE phone = NULL finds the rows without a phone number.
- **Reason R:** Comparing anything with NULL gives "unknown", not true.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Use IS NULL. Because of the rule in R, "= NULL" never finds a row.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>
