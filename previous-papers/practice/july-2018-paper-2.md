# July 2018, Paper 2: practice paper

[2018 past papers](../2018.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real July 2018, Paper 2 paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *XML.* Which rules must a well-formed XML document obey?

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

**Q2.** *Event handling.* A button lies inside a div, and both have ordinary click listeners added with `addEventListener`. When the button is clicked, which runs first?

- (A) Only the div's listener
- (B) The one that was added first
- (C) The div's listener, then the button's
- (D) The button's listener, then the div's

<details><summary>Show answer</summary>

**(D)** By default the event bubbles from the inner element to the outer one.

Topic: [Web programming](../../paper-2/unit-03/06-web-programming.md)

</details>

**Q3.** *Ideas.* Match each idea with its example.

| | List I | | List II |
|---|---|---|---|
| **A** | Class | **I** | Opening the door |
| **B** | Object | **II** | One finished house |
| **C** | Method | **III** | A plan too general to build from |
| **D** | Abstract class | **IV** | The plan of a house |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-IV, B-II, C-I, D-III
- (C) A-I, B-II, C-IV, D-III
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-I, D-III

Making an object from a class is called instantiation.

Topic: [Object-oriented programming](../../paper-2/unit-03/04-object-oriented-programming.md)

</details>

**Q4.** *sizeof.* On a machine where int has 4 bytes, what does this program print?

```c
#include <stdio.h>
int main(void) {
    char s[] = "exam";
    int b[3][5];
    printf("%zu %zu", sizeof(s), sizeof(b) / sizeof(b[0]));
    return 0;
}
```

- (A) 4 3
- (B) 4 15
- (C) 5 3
- (D) 5 15

<details><summary>Show answer</summary>

**(C)** 5 3

The string has 4 letters and the hidden \0. b has 3 rows, and dividing by the size of one row gives 3.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q5.** *Exceptions.* What happens if an exception is thrown and no catch fits?

- (A) The compiler reports an error
- (B) The exception is ignored
- (C) The program is ended by terminate()
- (D) The function is started again

<details><summary>Show answer</summary>

**(C)** The program is ended by terminate()

catch(…) at the end would accept every exception.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q6.** *Inheritance.* Which are true?

- **A.** Multilevel: C inherits from B, and B from A
- **B.** Multiple: one class has two parents
- **C.** Java classes can have several parent **classes**
- **D.** A Java class can implement several interfaces

Options:

- (A) All of them
- (B) D only
- (C) A only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

Java avoids the diamond problem in this way.

Topic: [Object-oriented programming](../../paper-2/unit-03/04-object-oriented-programming.md)

</details>

**Q7.** *Typing.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Static typing | **I** | The programmer asks for the change |
| **B** | Dynamic typing | **II** | Types are checked while running |
| **C** | Coercion | **III** | The language changes a type by itself |
| **D** | Cast | **IV** | Types are checked before running |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-IV, B-II, C-III, D-I
- (C) A-IV, B-I, C-II, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

Java is static, Python is dynamic.

Topic: [Data types and control](../../paper-2/unit-03/02-data-types-and-control.md)

</details>

**Q8.** *Display words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Raster scan | **I** | The beam draws only the lines of the picture |
| **B** | Random scan | **II** | The beam goes over all rows |
| **C** | Resolution | **III** | Number of pixels |
| **D** | Refresh rate | **IV** | Pictures drawn in a second |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-II, B-III, C-I, D-IV
- (C) A-II, B-IV, C-III, D-I
- (D) A-IV, B-I, C-III, D-II

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Random scan is also called vector scan.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q9.** *Shading quality.* Order these from the simplest to the best looking.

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

**Q10.** *Homogeneous coordinates.* Read the assertion and the reason, then choose.

- **Assertion A:** In graphics, points are often written with three numbers (x, y, 1).
- **Reason R:** Then translation, too, can be written as a matrix product.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

So a whole chain of changes becomes one single matrix.

Topic: [2-D geometry and viewing](../../paper-2/unit-03/08-2-d-geometry-and-viewing.md)

</details>

**Q11.** *LOC estimation.* The optimistic, most likely and pessimistic sizes of a module are 3000, 5000 and 13,000 LOC. The expected size is

- (A) 5000 LOC
- (B) 6000 LOC
- (C) 8000 LOC
- (D) 7000 LOC

<details><summary>Show answer</summary>

**(B)** (3000 + 4 × 5000 + 13,000)/6 = 36,000/6 = 6000.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q12.** *Coupling.* Match each kind with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Data | **I** | A whole student record is passed, but only the name is used |
| **B** | Stamp | **II** | print(flag) does different jobs for different flags |
| **C** | Control | **III** | area(length, width) gets two numbers |
| **D** | Common | **IV** | Two modules use the same global variable |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-III, B-I, C-II, D-IV
- (C) A-III, B-IV, C-I, D-II
- (D) A-IV, B-I, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-I, C-II, D-IV

Pass only the data that is needed: that is data coupling.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q13.** *Reverse engineering.* Which belong to reverse engineering?

- **A.** Recovering a class diagram from code
- **B.** Finding out how a data file is built
- **C.** Writing new requirements for a new product
- **D.** Understanding a program without documents

Options:

- (A) All of them
- (B) B only
- (C) A, B and D only
- (D) B, C and D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Changing the system afterwards is part of **re-engineering**.

Topic: [Configuration management](../../paper-2/unit-06/07-configuration-management.md)

</details>

**Q14.** *Availability.* A system runs 190 hours on average between failures and needs 10 hours for repair. What is its availability?

- (A) 95%
- (B) 90%
- (C) 99%
- (D) 5.3%

<details><summary>Show answer</summary>

**(A)** 95%

190/200 = 0.95.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q15.** *CMM levels.* Match each level with its key phrase.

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

**Q16.** *Worst coupling.* Module A changes a variable **inside** module B directly. Which coupling is this?

- (A) Control
- (B) Stamp
- (C) Common
- (D) Content

<details><summary>Show answer</summary>

**(D)** Content

Content coupling is the strongest and the worst.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q17.** *Design patterns.* Match each pattern with its idea.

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

**Q18.** *Change control.* Put the steps of a change in order.

- **A.** Request for a change
- **B.** New version is released
- **C.** Change and test
- **D.** Study of the effects
- **E.** Decision by the change board

Options:

- (A) A, D, E, C, B
- (B) A, C, E, B, D
- (C) B, D, A, C, E
- (D) A, B, C, D, E

<details><summary>Show answer</summary>

**(A)** A, D, E, C, B

The change board (CCB) prevents uncontrolled changes.

Topic: [Configuration management](../../paper-2/unit-06/07-configuration-management.md)

</details>

**Q19.** *Choosing a model.* Needs are clear and will not change, and the customer wants strict stages with documents. Which model fits best?

- (A) Extreme programming
- (B) Prototype
- (C) Spiral
- (D) Waterfall

<details><summary>Show answer</summary>

**(D)** Waterfall

Waterfall works when needs are fixed at the start.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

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

**Q21.** *Master theorem.* T(n) = 8T(n/2) + n². The solution is

- (A) Θ(n² log n)
- (B) Θ(n⁸)
- (C) Θ(n²)
- (D) Θ(n³)

<details><summary>Show answer</summary>

**(D)** Θ(n³)

n to the power log₂ 8 is n³, which is larger than n².

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q22.** *Heap array.* A max-heap is stored as [50, 30, 40, 10, 20, 35]. After the largest item is removed, what is the array?

- (A) [40, 30, 20, 10, 35]
- (B) [40, 35, 30, 10, 20]
- (C) [40, 30, 35, 10, 20]
- (D) [35, 30, 40, 10, 20]

<details><summary>Show answer</summary>

**(C)** [40, 30, 35, 10, 20]

Put the last item, 35, at the top. Its larger child is 40, so they swap. 35 has no larger child now.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q23.** *Quadratic probing.* A table has 10 places, h(k) = k mod 10, and quadratic probing adds 1, 4, 9 … Keys 23, 43, 13 are inserted. Where does 13 go?

- (A) 5
- (B) 7
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 7

3 is taken by 23, 4 by 43. Then 3 + 4 = 7 is free.

Topic: [Graphs and hashing](../../paper-2/unit-07/03-graphs-and-hashing.md)

</details>

**Q24.** *Which method.* A graph has some **negative** edges but no negative loop. Which method finds the shortest paths from one start?

- (A) Breadth-first search
- (B) Dijkstra
- (C) Bellman-Ford
- (D) Prim

<details><summary>Show answer</summary>

**(C)** Bellman-Ford

Dijkstra fixes a distance too early when a later edge can be negative.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q25.** *Dynamic programming.* When does dynamic programming fit?

- **A.** The best answer is built from best smaller answers
- **B.** The same smaller problems come up again and again
- **C.** Each smaller problem occurs only once
- **D.** Answers can be kept in a table

Options:

- (A) D only
- (B) A, C and D only
- (C) All of them
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

If the smaller problems are all different, plain divide and conquer is enough.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q26.** *Nodes from height.* The height of a tree with only a root is 0. What is the largest number of nodes in a binary tree of height 4?

- (A) 16
- (B) 15
- (C) 32
- (D) 31

<details><summary>Show answer</summary>

**(D)** 31

1 + 2 + 4 + 8 + 16 = 2⁵ − 1 = 31.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q27.** *Fractional knapsack.* The capacity is 10 kg. Items (value, weight): (60, 5), (40, 4), (30, 6). What is the best value if parts are allowed?

- (A) 130
- (B) 100
- (C) 90
- (D) 105

<details><summary>Show answer</summary>

**(D)** 105

Values for 1 kg: 12, 10, 5. Take 5 kg + 4 kg + 1 kg: 60 + 40 + 5.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q28.** *Binary search.* How many comparisons with items does binary search need at most in a sorted list of 1000 items?

- (A) 500
- (B) 10
- (C) 100
- (D) 9

<details><summary>Show answer</summary>

**(B)** 10

2⁹ = 512 is too small, and 2¹⁰ = 1024 is enough.

Topic: [Searching and sorting](../../paper-2/unit-07/05-searching-and-sorting.md)

</details>

**Q29.** *B-star tree.* Apart from the root, the nodes of a B\* tree are kept at least about

- (A) Completely full
- (B) Three quarters full
- (C) Half full
- (D) Two thirds full

<details><summary>Show answer</summary>

**(D)** A full node first shares keys with a sibling. Two full nodes are then split into three.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q30.** *Reductions.* A can be reduced to B in polynomial time. Which follow?

- **A.** If B is in P, then A is in P
- **B.** If A is in P, then B is in P
- **C.** If A is NP-hard, then B is NP-hard
- **D.** B can always be reduced to A

Options:

- (A) C only
- (B) A and B only
- (C) A and C only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(C)** A and C only

The reduction shows that B is **at least as hard** as A.

Topic: [Complexity theory](../../paper-2/unit-07/08-complexity-theory.md)

</details>

**Q31.** *Machines.* Match each idea with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Moore machine | **I** | May have several arrows for one letter |
| **B** | Mealy machine | **II** | Output belongs to the state |
| **C** | NFA | **III** | Output belongs to the arrow |
| **D** | ε-NFA | **IV** | Can move without reading a letter |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-I, B-III, C-II, D-IV
- (C) A-IV, B-III, C-II, D-I
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(A)** A-II, B-III, C-I, D-IV

All of these can be turned into an ordinary DFA or into each other, as far as accepted words or outputs go.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q32.** *Finite languages.* Read the assertion and the reason, then choose.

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

**Q33.** *Same power.* Which changes give a Turing machine **more** power than the standard one?

- **A.** Several tapes
- **B.** A tape without end on both sides
- **C.** Non-deterministic moves
- **D.** Several heads on one tape

Options:

- (A) None of them
- (B) D only
- (C) B only
- (D) A and D only

<details><summary>Show answer</summary>

**(A)** None of them

None of them. They can make a machine quicker or easier to build, but it accepts the same languages.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q34.** *Closure.* The family of context-free languages is closed under

- **A.** Union
- **B.** Intersection
- **C.** Joining (concatenation)
- **D.** Complement

Options:

- (A) A and C only
- (B) C only
- (C) C and D only
- (D) A and D only

<details><summary>Show answer</summary>

**(A)** A and C only

The intersection of two CFLs can be {aⁿbⁿcⁿ}, which is not context-free. Because union is closed, complement cannot be.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q35.** *CNF steps.* A grammar is in Chomsky normal form. How many rule steps make a word of length 6?

- (A) 5
- (B) 12
- (C) 11
- (D) 6

<details><summary>Show answer</summary>

**(C)** 11

n − 1 = 5 steps make the variables and n = 6 steps make the letters: 2n − 1 = 11.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q36.** *Language of a grammar.* S → aSbb ∣ ε generates

- (A) {aⁿbⁿ ∣ n ≥ 0}
- (B) (abb)\*
- (C) {a²ⁿbⁿ ∣ n ≥ 0}
- (D) {aⁿb²ⁿ ∣ n ≥ 0}

<details><summary>Show answer</summary>

**(D)** {aⁿb²ⁿ ∣ n ≥ 0}

Every step puts one a on the left and two b's on the right.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q37.** *Chomsky's families.* Order from smallest to largest.

- **A.** Context-sensitive
- **B.** Context-free
- **C.** Recursively enumerable
- **D.** Regular

Options:

- (A) C, B, A, D
- (B) D, B, A, C
- (C) B, D, A, C
- (D) D, A, B, C

<details><summary>Show answer</summary>

**(B)** D, B, A, C

Each family contains the one before it. (For context-free inside context-sensitive, the empty word is treated separately.)

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q38.** *Deterministic PDA.* Read the assertion and the reason, then choose.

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

**Q39.** *Lexer.* Read the assertion and the reason, then choose.

- **Assertion A:** A finite automaton is enough to find names and numbers.
- **Reason R:** The patterns of names and numbers are regular.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Nested brackets are not regular, so they are left to the parser.

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q40.** *Decidable.* Which are decidable?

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

**Q41.** *CSMA/CD frame.* The speed is 100 Mbps and the largest one-way delay is 4 µs. What is the smallest frame?

- (A) 1600 bits
- (B) 400 bits
- (C) 200 bits
- (D) 800 bits

<details><summary>Show answer</summary>

**(D)** 800 bits

The sender must still be sending when a clash comes back: 2 × 4 µs × 100 Mbps = 800 bits.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q42.** *Decibel.* A signal goes from 10 mW to 0.1 mW. What is the loss?

- (A) 2 dB
- (B) 20 dB
- (C) 10 dB
- (D) 100 dB

<details><summary>Show answer</summary>

**(B)** 20 dB

10 × log₁₀(100) = 20.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q43.** *Reverse DNS.* Which DNS record maps an IP address to a name?

- (A) PTR
- (B) CNAME
- (C) A
- (D) MX

<details><summary>Show answer</summary>

**(A)** A maps a name to an IPv4 address, MX gives the mail server and CNAME gives an alias.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q44.** *Satellites.* Which are true?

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

**Q45.** *Diffie-Hellman.* p = 13, g = 2. Asha's secret is 3 and Bala's secret is 5. What is their common key?

- (A) 2
- (B) 6
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(C)** 8

Asha sends 2³ mod 13 = 8. Bala works out 8⁵ mod 13 = 8. The other way: 2⁵ mod 13 = 6 and 6³ mod 13 = 8.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q46.** *Switching.* Which statements are true?

- **A.** Circuit switching reserves the path before data is sent
- **B.** Packets of a datagram network may arrive in a different order
- **C.** A virtual circuit network chooses a new route for every packet
- **D.** Packet switching shares the line better when traffic comes in bursts

Options:

- (A) A, B and C only
- (B) All of them
- (C) A, B and D only
- (D) D only

<details><summary>Show answer</summary>

**(C)** A, B and D only

In a virtual circuit all packets follow the path that was set up at the start.

Topic: [Network models](../../paper-2/unit-09/03-network-models.md)

</details>

**Q47.** *Goals of security.* Match each goal with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Confidentiality | **I** | Only the right people can read it |
| **B** | Integrity | **II** | The sender cannot deny it later |
| **C** | Authentication | **III** | Nobody has changed it on the way |
| **D** | Non-repudiation | **IV** | The sender is really who he says |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-III, C-II, D-I
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-IV, D-II

A digital signature gives the last three, but it does not hide the message.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q48.** *Number of keys.* 12 people want to talk secretly, each pair with its own secret key. How many keys are needed?

- (A) 132
- (B) 66
- (C) 24
- (D) 12

<details><summary>Show answer</summary>

**(B)** 66

12 × 11/2 = 66. With public-key methods 12 pairs of keys would be enough.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q49.** *IEEE 754.* What does the 32-bit pattern with sign 1, exponent 10000001 and fraction 0100… mean?

- (A) 5.0
- (B) −2.5
- (C) −5.0
- (D) −1.25

<details><summary>Show answer</summary>

**(C)** −5.0

The exponent is 129 − 127 = 2 and the number 1.01₂ = 1.25. So −1.25 × 4 = −5.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q50.** *RSA coding.* With n = 55 and e = 3, the message 4 is coded as

- (A) 64
- (B) 12
- (C) 9
- (D) 14

<details><summary>Show answer</summary>

**(C)** 9

4³ = 64 and 64 mod 55 = 9.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q51.** *Counting semaphore.* A semaphore starts at 6. Then 14 wait and 11 signal operations are done. What is its value?

- (A) 3
- (B) 5
- (C) 31
- (D) 1

<details><summary>Show answer</summary>

**(A)** 3

6 − 14 + 11 = 3.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q52.** *Average time.* A cache answers in 4 ns with a hit rate of 95%. A miss costs 60 ns more. What is the average time?

- (A) 5 ns
- (B) 7 ns
- (C) 6.8 ns
- (D) 64 ns

<details><summary>Show answer</summary>

**(B)** 7 ns

4 + 0.05 × 60 = 7 ns.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q53.** *Sample space.* Two dice are thrown. What is the chance that the sum is 9?

- (A) 5/36
- (B) 1/6
- (C) 1/9
- (D) 1/12

<details><summary>Show answer</summary>

**(C)** 1/9

(3,6), (4,5), (5,4), (6,3): 4 of 36.

Topic: [Probability](../../paper-2/unit-01/04-probability.md)

</details>

**Q54.** *System call.* Put the steps in order.

- **A.** A trap switches to kernel mode
- **B.** The mode bit goes back to user mode
- **C.** The program calls a library function
- **D.** The kernel does the work

Options:

- (A) A, C, D, B
- (B) C, D, B, A
- (C) D, A, B, C
- (D) C, A, D, B

<details><summary>Show answer</summary>

**(D)** C, A, D, B

The switch protects the hardware from faulty programs.

Topic: [Operating system basics](../../paper-2/unit-05/02-operating-system-basics.md)

</details>

**Q55.** *chmod.* What does chmod 640 file allow?

- (A) Owner reads, group writes, others run
- (B) Owner reads and writes, group reads, others nothing
- (C) Everyone reads and writes
- (D) Owner does all, group nothing

<details><summary>Show answer</summary>

**(B)** Owner reads and writes, group reads, others nothing

6 = rw, 4 = r, 0 = nothing.

Topic: [Linux and Windows](../../paper-2/unit-05/10-linux-and-windows.md)

</details>

**Q56.** *Paging and segmentation.* Which statements are true?

- **A.** Paging has no external gaps
- **B.** Paging has no internal gaps
- **C.** Segments can have different sizes
- **D.** Segmentation can have external gaps

Options:

- (A) A, C and D only
- (B) B, C and D only
- (C) A only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(A)** A, C and D only

The last page of a process is usually not full, so paging wastes a little space inside.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q57.** *TLB time.* TLB search takes 10 ns, memory 100 ns, hit rate 90%, one-level page table. What is the average access time?

- (A) 111 ns
- (B) 110 ns
- (C) 210 ns
- (D) 120 ns

<details><summary>Show answer</summary>

**(D)** 120 ns

Hit: 10 + 100 = 110. Miss: 10 + 200 = 210. 0.9 × 110 + 0.1 × 210 = 120.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q58.** *FIFO faults.* References 2, 5, 1, 2, 4, 5, 2 with 3 empty frames and FIFO. How many page faults?

- (A) 4
- (B) 5
- (C) 7
- (D) 6

<details><summary>Show answer</summary>

**(B)** 5

2, 5, 1 fault. 2 hits. 4 replaces 2. 5 hits. 2 faults again: 5 faults.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q59.** *SJF.* Four processes arrive at 0 and need 7, 3, 9 and 5 ms. What is the average waiting time with shortest job first?

- (A) 6.5 ms
- (B) 8 ms
- (C) 6 ms
- (D) 12.5 ms

<details><summary>Show answer</summary>

**(A)** 6.5 ms

Order 3, 5, 7, 9. Waits 0, 3, 8, 15: 26/4 = 6.5.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q60.** *Context switch.* Read the assertion and the reason, then choose.

- **Assertion A:** Very frequent context switches make a system slower.
- **Reason R:** The PCB stores the program counter of a process.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is that no user work is done during a switch, and the caches have to be filled again.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q61.** *UNION.* Which statements are true?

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

**Q62.** *WHERE or HAVING.* Which query lists departments with more than 10 workers?

- (A) `SELECT dept FROM emp HAVING dept > 10`
- (B) `SELECT dept FROM emp GROUP BY dept WHERE COUNT(*) > 10`
- (C) `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`
- (D) `SELECT dept FROM emp WHERE COUNT(*) > 10 GROUP BY dept`

<details><summary>Show answer</summary>

**(C)** `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`

WHERE tests single rows before grouping. HAVING tests groups.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q63.** *Schema and instance.* The present content of a database at one moment is its

- (A) model
- (B) view
- (C) instance
- (D) schema

<details><summary>Show answer</summary>

**(C)** instance

The schema changes rarely, the instance all the time.

Topic: [Database concepts and architecture](../../paper-2/unit-04/01-database-concepts-and-architecture.md)

</details>

**Q64.** *Highest normal form.* R(A, B, C) with key AB and also C → B. In which normal form is R at most?

- (A) BCNF
- (B) 3NF
- (C) 1NF
- (D) 2NF

<details><summary>Show answer</summary>

**(B)** 3NF

C is not a superkey, so BCNF fails. But B is part of a key (prime), so 3NF holds.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q65.** *Serialisable?.* The schedule is r1(X), w2(X), w1(X). What is it?

- (A) Conflict serialisable as T2, T1
- (B) Not conflict serialisable
- (C) Serial
- (D) Conflict serialisable as T1, T2

<details><summary>Show answer</summary>

**(B)** Not conflict serialisable

r1 before w2 gives T1 → T2, and w2 before w1 gives T2 → T1: a loop.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q66.** *Second normal form.* Marks(roll, subject, teacher, marks) has key (roll, subject), and subject → teacher. What is the problem?

- (A) A partial dependency, so it is not in 2NF
- (B) A transitive dependency, so it is not in 3NF only
- (C) There is no problem
- (D) A multivalued dependency

<details><summary>Show answer</summary>

**(A)** A partial dependency, so it is not in 2NF

teacher depends on only a part of the key.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q67.** *Outer join.* Table X has keys 1, 2, 3, 4. Table Y has keys 3, 4, 5. How many rows has the full outer join on the key?

- (A) 2
- (B) 12
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

Two keys match (3, 4). Add the lonely rows 1, 2 from X and 5 from Y: 2 + 2 + 1 = 5.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q68.** *ACID.* Match each property with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Atomicity | **I** | All or nothing |
| **B** | Consistency | **II** | Transactions do not disturb each other |
| **C** | Isolation | **III** | Results survive a crash |
| **D** | Durability | **IV** | From one correct state to another |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-II, B-I, C-IV, D-III
- (C) A-I, B-IV, C-II, D-III
- (D) A-II, B-IV, C-I, D-III

<details><summary>Show answer</summary>

**(C)** A-I, B-IV, C-II, D-III

The recovery part looks after the first and the last.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q69.** *Foreign key.* Read the assertion and the reason, then choose.

- **Assertion A:** A foreign key can never hold a null value.
- **Reason R:** A foreign key value that is not null must exist in the table it refers to.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

A foreign key may be null unless NOT NULL is added. R states the rule correctly.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q70.** *Adjacency matrix.* An undirected graph has 100 vertices and 200 edges. How many entries has its adjacency matrix, and how many nodes have its adjacency lists?

- (A) 400 and 10,000
- (B) 10,000 and 400
- (C) 10,000 and 200
- (D) 200 and 400

<details><summary>Show answer</summary>

**(B)** 10,000 and 400

100 × 100, and each edge appears in two lists. Lists are better for thin graphs.

Topic: [Graphs and hashing](../../paper-2/unit-07/03-graphs-and-hashing.md)

</details>

**Q71.** *Environment of chess.* Chess (without a clock) is

- **A.** Deterministic
- **B.** Fully observable
- **C.** Continuous
- **D.** Static while a player thinks

Options:

- (A) A, B and D only
- (B) A, B and C only
- (C) D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

It is discrete, because there is a countable number of positions.

Topic: [Approaches to AI](../../paper-2/unit-10/01-approaches-to-ai.md)

</details>

**Q72.** *Agents.* Match each kind of agent with its way of deciding.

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

**Q73.** *A-star facts.* Which statements are true?

- **A.** An admissible h never guesses too much
- **B.** Every consistent h is admissible
- **C.** A\* never needs much memory
- **D.** With h = 0, A\* works like uniform cost search

Options:

- (A) A and D only
- (B) A, B and D only
- (C) A only
- (D) A and B only

<details><summary>Show answer</summary>

**(B)** A, B and D only

A\* keeps all opened nodes, so memory is often its weak point. (Consistent h has h(goal) = 0.)

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q74.** *Minimax.* MAX moves first. Three MIN nodes have leaves (4, 9), (6, 7) and (2, 12). What is the value of the root?

- (A) 6
- (B) 9
- (C) 12
- (D) 4

<details><summary>Show answer</summary>

**(A)** 6

MIN gives 4, 6 and 2. MAX takes the largest: 6.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q75.** *Two rules agree.* Two rules support the same conclusion with certainty factors 0.6 and 0.5. What is the combined factor?

- (A) 1.10
- (B) 0.30
- (C) 0.80
- (D) 0.55

<details><summary>Show answer</summary>

**(C)** 0.80

For two positive factors: a + b(1 − a) = 0.6 + 0.5 × 0.4 = 0.8. It never goes above 1.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q76.** *Semantic networks.* Read the assertion and the reason, then choose.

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

**Q77.** *Semantic Web.* An RDF statement consists of

- (A) Entity, table, key
- (B) Header, body, footer
- (C) Class, method, message
- (D) Subject, predicate, object

<details><summary>Show answer</summary>

**(D)** Each triple states one relation, for example (Delhi, isCapitalOf, India).

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q78.** *Hierarchical planning.* Order these from the most general to the most exact.

- **A.** Travel to the hotel
- **B.** Take the train at nine
- **C.** Go on holiday
- **D.** Buy a ticket at the machine

Options:

- (A) B, A, D, C
- (B) C, A, B, D
- (C) A, B, C, D
- (D) C, B, D, A

<details><summary>Show answer</summary>

**(B)** C, A, B, D

Big steps are planned first and then split up.

Topic: [Planning](../../paper-2/unit-10/04-planning.md)

</details>

**Q79.** *Everyday sentences.* B(x) means "x is a bird" and F(x) means "x can fly". Match.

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

**Q80.** *Inclusion-exclusion.* How many numbers from 1 to 300 divide by 4 or by 6?

- (A) 75
- (B) 125
- (C) 112
- (D) 100

<details><summary>Show answer</summary>

**(D)** 100

75 + 50 − 25 (those that divide by 12) = 100.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q81.** *Running times.* Match each method with its time for V nodes and E edges.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first search | **I** | O(E log E) |
| **B** | Bellman-Ford | **II** | O(VE) |
| **C** | Floyd-Warshall | **III** | O(V + E) |
| **D** | Kruskal | **IV** | O(V³) |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-IV, C-III, D-I
- (D) A-IV, B-II, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-III, B-II, C-IV, D-I

In Kruskal's method the sorting of the edges takes most of the time.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q82.** *PERT time.* The optimistic, likely and pessimistic times are 4, 7 and 16 days. What is the expected time?

- (A) 9 days
- (B) 10 days
- (C) 8 days
- (D) 7 days

<details><summary>Show answer</summary>

**(C)** 8 days

(4 + 4 × 7 + 16)/6 = 48/6 = 8.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q83.** *Sensitivity analysis.* At the optimum of a linear program, a resource constraint has slack 7. Its shadow price is

- (A) 1/7
- (B) 1
- (C) 0
- (D) 7

<details><summary>Show answer</summary>

**(C)** One more unit of a resource that is not fully used adds nothing to the objective. This is complementary slackness.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q84.** *Events.* Which statements are true?

- **A.** If A and B exclude each other, P(A ∪ B) = P(A) + P(B)
- **B.** Events that exclude each other are always independent
- **C.** P(not A) = 1 − P(A)
- **D.** If A and B are independent, P(A ∩ B) = P(A) × P(B)

Options:

- (A) A and C only
- (B) C and D only
- (C) A only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(D)** A, C and D only

If one excludes the other, knowing A tells you a lot about B: they are dependent.

Topic: [Probability](../../paper-2/unit-01/04-probability.md)

</details>

**Q85.** *Simplify.* ¬(p → q) ∨ (p ∧ q) is equivalent to

- (A) p
- (B) p ∨ q
- (C) q
- (D) p → q

<details><summary>Show answer</summary>

**(A)** p

¬(p → q) is p ∧ ¬q. Together with p ∧ q this gives p ∧ (¬q ∨ q) = p.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q86.** *Reflexive and symmetric.* How many relations on 4 items are both reflexive and symmetric?

- (A) 64
- (B) 16
- (C) 1024
- (D) 4096

<details><summary>Show answer</summary>

**(A)** 64

The 4 pairs (x, x) must be there. The other 6 unordered pairs are free: 2⁶ = 64.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q87.** *Relations on people.* Match each relation with its property.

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

**Q88.** *Equivalence relations.* How many equivalence relations are there on a set of 4 items?

- (A) 12
- (B) 15
- (C) 24
- (D) 16

<details><summary>Show answer</summary>

**(B)** 15

Each one is a way to cut the set into groups. The Bell numbers are 1, 2, 5, 15.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q89.** *Relation "divides".* On the positive whole numbers, "a divides b" is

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

**Q90.** *Sets.* A = {1, {2}, 3}. Which are true?

- **A.** {2} ∈ A
- **B.** 2 ∈ A
- **C.** {1, 3} ⊆ A
- **D.** {2} ⊆ A

Options:

- (A) A and C only
- (B) A only
- (C) C and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(A)** A and C only

{2} is one item of A. For {2} ⊆ A, the number 2 itself would have to be an item.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q91.** *Chips.* How many 4K × 4 chips make a 32K × 8 memory?

- (A) 8
- (B) 4
- (C) 32
- (D) 16

<details><summary>Show answer</summary>

**(D)** 16

8 times as many words and 2 times as wide: 8 × 2 = 16.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q92.** *Ripple counter.* A ripple counter has 5 flip-flops, each with a delay of 12 ns. What is the longest delay until the count is right?

- (A) 60 ns
- (B) 24 ns
- (C) 32 ns
- (D) 12 ns

<details><summary>Show answer</summary>

**(A)** 60 ns

The change passes through all five, one after another: 5 × 12.

Topic: [Flip-flops and sequential circuits](../../paper-2/unit-02/03-flip-flops-and-sequential-circuits.md)

</details>

**Q93.** *Circuits.* Match each circuit with its job.

| | List I | | List II |
|---|---|---|---|
| **A** | Multiplexer | **I** | n inputs switch on one of 2ⁿ outputs |
| **B** | Demultiplexer | **II** | Gives the number of the active input |
| **C** | Decoder | **III** | One of many inputs goes to one output |
| **D** | Encoder | **IV** | One input goes to one of many outputs |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-II, B-IV, C-I, D-III
- (C) A-II, B-IV, C-III, D-I
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

A priority encoder decides when several inputs are active.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

</details>

**Q94.** *Latch and flip-flop.* Which are true?

- **A.** A latch follows its input while it is enabled
- **B.** An edge-triggered flip-flop changes only at the clock edge
- **C.** In an SR flip-flop, S = R = 1 is a normal way to toggle
- **D.** One flip-flop stores one bit

Options:

- (A) A, B and D only
- (B) B, C and D only
- (C) D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

S = R = 1 is forbidden in an SR flip-flop. JK turns this case into toggling.

Topic: [Flip-flops and sequential circuits](../../paper-2/unit-02/03-flip-flops-and-sequential-circuits.md)

</details>

**Q95.** *Codes.* Match each code for the digit 7.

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

**Q96.** *Booth's algorithm.* In Booth's multiplication, the current multiplier bit is 1 and the bit to its right is 0. The action before the shift is

- (A) Complement the multiplier
- (B) Add the multiplicand
- (C) Subtract the multiplicand
- (D) No addition or subtraction

<details><summary>Show answer</summary>

**(C)** The pair 10 marks the start of a run of 1s, where the multiplicand is subtracted. The pair 01 marks the end, where it is added.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q97.** *Modes of transfer.* Match each mode with its behaviour.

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

**Q98.** *Mapping.* Match each way of placing blocks with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Direct | **I** | Any line inside one set |
| **B** | Fully associative | **II** | Memory is updated when the line leaves |
| **C** | Set-associative | **III** | Any line, needs many comparators |
| **D** | Write-back | **IV** | Exactly one possible line |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-IV, B-II, C-I, D-III
- (C) A-IV, B-III, C-I, D-II
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-IV, B-III, C-I, D-II

The last one is a way of writing, not of placing.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q99.** *Group size.* In a K-map with 4 variables, a group of 8 ones gives a term with

- (A) 3 letters
- (B) 2 letters
- (C) 1 letter
- (D) 4 letters

<details><summary>Show answer</summary>

**(C)** 1 letter

Each doubling of the group removes one letter: 4 − 3 = 1.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

</details>

**Q100.** *Programming the basic computer.* In Mano's basic computer, a loop that runs a fixed number of times usually stores a negative count and tests it with

- (A) BSA
- (B) CLA
- (C) STA
- (D) ISZ

<details><summary>Show answer</summary>

**(D)** ISZ (increment and skip if zero) adds 1 to the count and skips the branch back when it reaches 0. BSA calls a subroutine.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

</details>
