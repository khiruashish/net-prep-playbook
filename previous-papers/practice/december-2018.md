# December 2018: practice paper

[2018 past papers](../2018.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2018 paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Tautologies.* Which formulas are always true?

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

**Q2.** *Wrong converse.* Read the assertion and the reason, then choose.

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

**Q3.** *Bayes.* 30% of e-mails are spam. A word occurs in 40% of the spam and in 10% of the other mails. A mail has this word. What is the chance that it is spam?

- (A) 12/19
- (B) 2/5
- (C) 4/5
- (D) 3/10

<details><summary>Show answer</summary>

**(A)** 12/19

0.12/(0.12 + 0.07) = 12/19 ≈ 0.63.

Topic: [Probability](../../paper-2/unit-01/04-probability.md)

</details>

**Q4.** *Inclusion-exclusion.* How many numbers from 1 to 300 divide by 4 or by 6?

- (A) 75
- (B) 125
- (C) 112
- (D) 100

<details><summary>Show answer</summary>

**(D)** 100

75 + 50 − 25 (those that divide by 12) = 100.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q5.** *Number of functions.* How many Boolean functions of 2 variables are there?

- (A) 256
- (B) 16
- (C) 4
- (D) 8

<details><summary>Show answer</summary>

**(B)** 16

There are 4 rows, each with 0 or 1: 2⁴.

Topic: [Boolean algebra](../../paper-2/unit-01/07-boolean-algebra.md)

</details>

**Q6.** *Dual.* What is the dual of x · (y + 1)?

- (A) x + (y · 0)
- (B) x′ + (y′ · 0)
- (C) x + (y + 1)
- (D) x · (y · 0)

<details><summary>Show answer</summary>

**(A)** x + (y · 0)

Change · and +, and change 0 and 1. The letters stay as they are.

Topic: [Boolean algebra](../../paper-2/unit-01/07-boolean-algebra.md)

</details>

**Q7.** *De Morgan.* (A + B′)′ is equal to

- (A) A′ + B
- (B) A′B
- (C) A′B′
- (D) AB′

<details><summary>Show answer</summary>

**(B)** A′B

Break the bar, change + into ·, and each letter changes: A′ · B.

Topic: [Logic gates and Boolean algebra](../../paper-2/unit-02/01-logic-gates-and-boolean-algebra.md)

</details>

**Q8.** *Methods.* Match each problem with its usual method.

| | List I | | List II |
|---|---|---|---|
| **A** | Assignment | **I** | Simplex method |
| **B** | First solution of a transportation problem | **II** | Vogel's method |
| **C** | Whole-number solution | **III** | Hungarian method |
| **D** | Linear problem with many variables | **IV** | Branch and bound |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-IV, B-II, C-I, D-III
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(D)** A-III, B-II, C-IV, D-I

The MODI method then improves the first transportation solution.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q9.** *Dual simplex.* In the dual simplex method, which choice is made first at each step?

- (A) The entering variable, from the largest right side
- (B) An artificial variable to be removed
- (C) The leaving variable, from the most negative right side
- (D) The entering variable, from the smallest ratio of right sides

<details><summary>Show answer</summary>

**(C)** Dual simplex starts from an infeasible table that already meets the optimality test. The leaving row is chosen first and the entering column by a ratio test.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q10.** *Booth's algorithm.* In Booth's multiplication, the current multiplier bit is 1 and the bit to its right is 0. The action before the shift is

- (A) Complement the multiplier
- (B) Add the multiplicand
- (C) Subtract the multiplicand
- (D) No addition or subtraction

<details><summary>Show answer</summary>

**(C)** The pair 10 marks the start of a run of 1s, where the multiplicand is subtracted. The pair 01 marks the end, where it is added.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q11.** *XOR facts.* Which are true?

- **A.** A ⊕ 0 = A
- **B.** A ⊕ A = 0
- **C.** A ⊕ 1 = A′
- **D.** A ⊕ B = A + B

Options:

- (A) B, C and D only
- (B) A, B and D only
- (C) All of them
- (D) A, B and C only

<details><summary>Show answer</summary>

**(D)** A, B and C only

When both are 1, XOR gives 0 and OR gives 1.

Topic: [Logic gates and Boolean algebra](../../paper-2/unit-02/01-logic-gates-and-boolean-algebra.md)

</details>

**Q12.** *Unique tree.* Read the assertion and the reason, then choose.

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

**Q13.** *RISC.* Which fit a RISC processor?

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

**Q14.** *Stack machine.* How does a zero-address machine work out (A + B) × C?

- (A) PUSH A, PUSH B, ADD, PUSH C, MUL
- (B) PUSH A, PUSH B, PUSH C, ADD, MUL
- (C) PUSH A, ADD, PUSH B, MUL, PUSH C
- (D) ADD A, B, MUL C

<details><summary>Show answer</summary>

**(A)** PUSH A, PUSH B, ADD, PUSH C, MUL

It is the postfix form A B + C ×.

Topic: [Central processing unit](../../paper-2/unit-02/08-central-processing-unit.md)

</details>

**Q15.** *Subroutines.* Which are true?

- **A.** The return address must be saved at the call
- **B.** A stack allows a subroutine to call itself
- **C.** Each call copies the subroutine into the main program
- **D.** Parameters can be passed in registers

Options:

- (A) B, C and D only
- (B) A, B and C only
- (C) A, B and D only
- (D) B only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Copying the text at each use is what a **macro** does.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

</details>

**Q16.** *IEEE 754.* What does the 32-bit pattern with sign 1, exponent 10000001 and fraction 0100… mean?

- (A) 5.0
- (B) −2.5
- (C) −5.0
- (D) −1.25

<details><summary>Show answer</summary>

**(C)** −5.0

The exponent is 129 − 127 = 2 and the number 1.01₂ = 1.25. So −1.25 × 4 = −5.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q17.** *Gates.* Match each gate with its rule.

| | List I | | List II |
|---|---|---|---|
| **A** | AND | **I** | 1 if the two inputs differ |
| **B** | OR | **II** | 1 if the two inputs are equal |
| **C** | XOR | **III** | 1 only if all inputs are 1 |
| **D** | XNOR | **IV** | 0 only if all inputs are 0 |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(B)** A-III, B-IV, C-I, D-II

NAND and NOR are the opposites of AND and OR.

Topic: [Logic gates and Boolean algebra](../../paper-2/unit-02/01-logic-gates-and-boolean-algebra.md)

</details>

**Q18.** *Rotation.* A disk turns 6000 times a minute. What is the average rotational delay?

- (A) 2.5 ms
- (B) 10 ms
- (C) 5 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 5 ms

100 turns a second: 10 ms for one turn. On average, half a turn: 5 ms.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q19.** *Mapping.* Match each way of placing blocks with its fact.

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

**Q20.** *Euler and Hamilton.* Which statements are true for connected graphs?

- **A.** All degrees even: there is an Euler circuit
- **B.** Exactly two odd degrees: there is an Euler path
- **C.** A Hamilton circuit uses every edge once
- **D.** K₅ has both an Euler and a Hamilton circuit

Options:

- (A) B only
- (B) A, B and D only
- (C) A, C and D only
- (D) A only

<details><summary>Show answer</summary>

**(B)** A, B and D only

Hamilton visits every **vertex** once. Euler uses every **edge** once.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q21.** *Notation.* Which are true?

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

**Q23.** *Dynamic programming.* When does dynamic programming fit?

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

**Q24.** *Uses.* Match each structure with a use.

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

**Q25.** *Sorted input.* Read the assertion and the reason, then choose.

- **Assertion A:** Searching an ordinary binary search tree can take O(n) time.
- **Reason R:** Keys inserted in rising order give a tree that is a single long chain.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

The chain has height n − 1, and that is why the search can be slow.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q26.** *B-tree.* What is the largest number of keys in a B-tree of order 4 (at most 4 children) and height 2, with the root at height 0?

- (A) 255
- (B) 21
- (C) 64
- (D) 63

<details><summary>Show answer</summary>

**(D)** There are 1 + 4 + 16 = 21 nodes with 3 keys each. That is also 4³ − 1.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q27.** *Kruskal.* Put the steps in order.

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

**Q28.** *Planar limit.* What is the largest number of edges of a simple planar graph with 7 vertices?

- (A) 12
- (B) 21
- (C) 14
- (D) 15

<details><summary>Show answer</summary>

**(D)** 15

3V − 6 = 15.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q29.** *Linked lists.* Which take constant time?

- **A.** Inserting at the head of a list
- **B.** Finding the k-th item
- **C.** Deleting the item after a given node
- **D.** Finding the largest item in an unordered list

Options:

- (A) B and C only
- (B) A and C only
- (C) A and D only
- (D) All of them

<details><summary>Show answer</summary>

**(B)** A and C only

The other two must walk along the list.

Topic: [Arrays, stacks, queues, linked lists](../../paper-2/unit-07/01-arrays-stacks-queues-linked-lists.md)

</details>

**Q30.** *Bubble sort.* How many swaps does bubble sort make for 5, 1, 4, 2?

- (A) 4
- (B) 3
- (C) 5
- (D) 6

<details><summary>Show answer</summary>

**(A)** 4

It equals the number of pairs in the wrong order: (5,1), (5,4), (5,2), (4,2).

Topic: [Searching and sorting](../../paper-2/unit-07/05-searching-and-sorting.md)

</details>

**Q31.** *Regular expression.* Which expression describes all words over {a, b} that contain **no** two a's side by side?

- (A) (a + b)\*bb(a + b)\*
- (B) (ab + ba)\*
- (C) (b + ab)\*
- (D) (b + ab)\*(a + ε)

<details><summary>Show answer</summary>

**(D)** (b + ab)\*(a + ε)

Every a must be followed by b, except perhaps the last one. (b + ab)\* alone misses words that end in a, such as "a".

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q32.** *Third from the end.* The smallest DFA for words over {a, b} whose third letter from the end is a has how many states?

- (A) 8
- (B) 3
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(A)** 8

The DFA must remember the last 3 letters: 2³ = 8 cases. An NFA needs only 4 states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q33.** *Expression to small DFA.* Put the usual steps from a regular expression to a smallest DFA in order.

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

**Q34.** *Linear grammars.* The grammar S → aA, A → Sb \| b generates

- (A) a⁺b⁺, which is regular
- (B) {aⁿbⁿ : n ≥ 1}, which is not regular
- (C) {aⁿbⁿ : n ≥ 0}, which is not regular
- (D) {aⁿbⁿ : n ≥ 1}, which is regular

<details><summary>Show answer</summary>

**(B)** S gives aSb or ab. Mixing right-linear and left-linear rules can leave the class of regular languages.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q35.** *Which are context-free?.* Which languages are context-free?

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

**Q36.** *Closure.* The family of context-free languages is closed under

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

**Q37.** *Halting.* Read the assertion and the reason, then choose.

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

**Q38.** *Post.* The pairs are (upper, lower): 1 = (a, ab), 2 = (ba, a). Which order of pairs gives the same word above and below?

- (A) 2, 2
- (B) 1, 1
- (C) 1, 2
- (D) 2, 1

<details><summary>Show answer</summary>

**(C)** 1, 2

Above: a·ba = aba. Below: ab·a = aba.

Topic: [Unsolvable problems](../../paper-2/unit-08/05-unsolvable-problems.md)

</details>

**Q39.** *FIRST.* S → AB, A → a ∣ ε, B → b ∣ c. What is FIRST(S)?

- (A) {a, b, c, ε}
- (B) {a, ε}
- (C) {a, b, c}
- (D) {b, c}

<details><summary>Show answer</summary>

**(C)** {a, b, c}

A can vanish, so B's first letters count too. B cannot vanish, so ε is not in FIRST(S).

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q40.** *Left recursion.* Which grammar replaces E → E + T ∣ T without left recursion?

- (A) E → E T X, X → + ∣ ε
- (B) E → T + E ∣ E
- (C) E → X T, X → T + ∣ ε
- (D) E → T X, X → + T X ∣ ε

<details><summary>Show answer</summary>

**(D)** E → T X, X → + T X ∣ ε

A → Aα ∣ β becomes A → βX, X → αX ∣ ε. Here α is "+ T" and β is "T".

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q41.** *Frame buffer.* How much memory does a screen of 1024 × 1024 pixels with 256 colours need?

- (A) 8 MB
- (B) 1 MB
- (C) 3 MB
- (D) 256 KB

<details><summary>Show answer</summary>

**(B)** 1 MB

256 colours need 8 bits = 1 byte. 1024 × 1024 bytes = 1 MB.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q42.** *Matrices.* Match each change with its effect on (x, y).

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

**Q43.** *Bresenham start.* A line goes from (1, 1) to (8, 5). What is the first decision value 2Δy − Δx?

- (A) −1
- (B) 8
- (C) 3
- (D) 1

<details><summary>Show answer</summary>

**(D)** 1

Δx = 7 and Δy = 4: 8 − 7 = 1.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q44.** *Projections.* Match each kind with its rule.

| | List I | | List II |
|---|---|---|---|
| **A** | Orthographic | **I** | Parallel rays that meet the plane at a slant |
| **B** | Oblique | **II** | Rays meet the plane at a right angle |
| **C** | Perspective | **III** | All rays meet in one point |
| **D** | Isometric | **IV** | All three axes are shortened equally |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-II, B-III, C-I, D-IV
- (C) A-III, B-I, C-IV, D-II
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-I, C-III, D-IV

The first two and the isometric view are parallel projections.

Topic: [3-D graphics](../../paper-2/unit-03/09-3-d-graphics.md)

</details>

**Q45.** *Bézier curves.* Which are true?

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

**Q46.** *Call by value.* Read the assertion and the reason, then choose.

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

**Q47.** *Reference.* What does this program print?

```cpp
#include <iostream>
using namespace std;
void change(int &x, int y) {
    x = x + y;
    y = 0;
}
int main() {
    int a = 4, b = 3;
    change(a, b);
    cout << a << b;
}
```

- (A) 40
- (B) 43
- (C) 73
- (D) 70

<details><summary>Show answer</summary>

**(C)** 73

a is passed by reference and becomes 7. b is copied and stays 3.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q48.** *Static.* What does this program print?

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

**Q49.** *Declarations.* Match each declaration with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | `int *p[4];` | **I** | Function that returns a pointer to int |
| **B** | `int (*p)[4];` | **II** | Pointer to a function that returns int |
| **C** | `int *p(int);` | **III** | Array of 4 pointers to int |
| **D** | `int (*p)(int);` | **IV** | Pointer to an array of 4 ints |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-I, B-III, C-IV, D-II
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-IV, C-I, D-II

<details><summary>Show answer</summary>

**(D)** A-III, B-IV, C-I, D-II

Brackets bind first. Without them, [ ] and ( ) are stronger than the star.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q50.** *HTML.* Match each tag with its use.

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

**Q51.** *Pointers.* Which operations are allowed on two pointers p and q into the same int array?

- **A.** p − q
- **B.** p + q
- **C.** p &lt; q
- **D.** p + 3

Options:

- (A) A, C and D only
- (B) A and C only
- (C) C and D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, C and D only

Subtracting gives the number of items between them, and comparing is allowed. Adding two pointers has no meaning.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q52.** *Finding needs.* Match each technique with its strength.

| | List I | | List II |
|---|---|---|---|
| **A** | Interview | **I** | Deep answers from a few people |
| **B** | Questionnaire | **II** | Shows what people really do |
| **C** | Observation | **III** | Users see and try an early version |
| **D** | Prototype | **IV** | Answers from very many people |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(A)** A-I, B-IV, C-II, D-III

Good projects mix several techniques.

Topic: [Requirements](../../paper-2/unit-06/02-requirements.md)

</details>

**Q53.** *Lehman.* One of Lehman's laws says that a program in use

- (A) becomes simpler by itself
- (B) never needs a change
- (C) loses its bugs with time
- (D) must be changed again and again to stay useful

<details><summary>Show answer</summary>

**(D)** must be changed again and again to stay useful

Another law says that it grows more complex unless work is done against it.

Topic: [Configuration management](../../paper-2/unit-06/07-configuration-management.md)

</details>

**Q54.** *UML.* Match each diagram with its question.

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

**Q55.** *Adaptive Software Development.* What are the three phases of Adaptive Software Development?

- (A) Inception, construction, transition
- (B) Predict, measure, control
- (C) Plan, build, test
- (D) Speculate, collaborate, learn

<details><summary>Show answer</summary>

**(D)** Speculation replaces rigid planning because the result is uncertain. Inception, construction and transition belong to the Unified Process.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q56.** *Testing order.* Put these in the usual order.

- **A.** Acceptance testing
- **B.** System testing
- **C.** Integration testing
- **D.** Unit testing

Options:

- (A) D, A, C, B
- (B) A, C, B, D
- (C) D, C, B, A
- (D) D, A, B, C

<details><summary>Show answer</summary>

**(C)** D, C, B, A

Small parts first, the customer last.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q57.** *Change control.* Put the steps of a change in order.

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

**Q58.** *Reverse engineering.* Which belong to reverse engineering?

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

**Q59.** *Agile ideas.* Which are ideas of the Agile Manifesto?

- **A.** Working software matters more than thick documents
- **B.** Answering change matters more than following a plan
- **C.** Contracts matter more than working with the customer
- **D.** People and talking matter more than tools

Options:

- (A) A, B and C only
- (B) D only
- (C) A, B and D only
- (D) B only

<details><summary>Show answer</summary>

**(C)** A, B and D only

Agile values working with the customer more than contracts.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q60.** *Best cohesion.* Which kind of cohesion is the best?

- (A) Temporal
- (B) Coincidental
- (C) Logical
- (D) Functional

<details><summary>Show answer</summary>

**(D)** Functional

All parts of the module work together on exactly one task.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q61.** *Two kinds of keys.* Read the assertion and the reason, then choose.

- **Assertion A:** Real systems use public-key methods only to agree on a secret key.
- **Reason R:** Public-key methods are much slower than secret-key methods.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

After the start, a quick secret-key method such as AES codes the data.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q62.** *Subnet mask.* A class B network must be cut into at least 50 subnets, each as large as possible. Which mask fits?

- (A) 255.255.254.0
- (B) 255.255.248.0
- (C) 255.255.240.0
- (D) 255.255.252.0

<details><summary>Show answer</summary>

**(D)** 255.255.252.0

50 subnets need 6 bits, because 2⁵ = 32 is too few and 2⁶ = 64 is enough. 16 + 6 = 22 one-bits, and the third byte is 11111100 = 252.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q63.** *From the user to the cable.* Order the OSI layers from top to bottom.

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

**Q64.** *Who does what?.* Match each service with what the **customer** looks after.

| | List I | | List II |
|---|---|---|---|
| **A** | IaaS | **I** | Own programs and data |
| **B** | PaaS | **II** | Operating system, programs and data |
| **C** | SaaS | **III** | Everything, including the hardware |
| **D** | Own data centre | **IV** | Only settings and own data |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-I, B-IV, C-II, D-III
- (C) A-II, B-I, C-IV, D-III
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

The customer has less work, but also less control, further up.

Topic: [Cloud and Internet of Things](../../paper-2/unit-09/08-cloud-and-internet-of-things.md)

</details>

**Q65.** *Mobile IP.* Put the phases of mobile IP in order.

- **A.** The home agent sends packets through a tunnel
- **B.** The mobile finds an agent
- **C.** It registers its new address

Options:

- (A) B, C, A
- (B) A, B, C
- (C) A, C, B
- (D) C, B, A

<details><summary>Show answer</summary>

**(A)** B, C, A

The care-of address tells where the mobile is now.

Topic: [Mobile technology](../../paper-2/unit-09/07-mobile-technology.md)

</details>

**Q66.** *Firewall.* By which of these can a packet-filtering firewall decide?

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

**Q67.** *Commands.* Match each UNIX command with its use.

| | List I | | List II |
|---|---|---|---|
| **A** | ls | **I** | Find lines with a pattern |
| **B** | grep | **II** | Show processes |
| **C** | ps | **III** | Change permissions |
| **D** | chmod | **IV** | List files |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-III, B-IV, C-II, D-I
- (C) A-III, B-I, C-II, D-IV
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(A)** A-IV, B-I, C-II, D-III

cat shows a file and cp copies one.

Topic: [Linux and Windows](../../paper-2/unit-05/10-linux-and-windows.md)

</details>

**Q68.** *Linux.* Which are true?

- **A.** The kernel can load modules while running
- **B.** Devices appear as files in /dev
- **C.** fork() starts a new program file by itself
- **D.** An inode does not hold the file name

Options:

- (A) A, B and D only
- (B) All of them
- (C) A and B only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

fork copies the process. exec loads a new program.

Topic: [Linux and Windows](../../paper-2/unit-05/10-linux-and-windows.md)

</details>

**Q69.** *Waiting processes.* A semaphore has the value −4. What does this mean, if negative values are allowed?

- (A) 4 places are free
- (B) 4 processes are inside
- (C) An error has happened
- (D) 4 processes are waiting

<details><summary>Show answer</summary>

**(D)** 4 processes are waiting

The size of a negative value is the number of processes in the queue.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q70.** *Recovery.* Which is a way to **recover** from a deadlock?

- (A) End one of the processes
- (B) Number the resources
- (C) Use the Banker's algorithm
- (D) Ask for all resources at the start

<details><summary>Show answer</summary>

**(A)** End one of the processes

The Banker's algorithm avoids and the other two prevent a deadlock.

Topic: [Deadlocks](../../paper-2/unit-05/06-deadlocks.md)

</details>

**Q71.** *Set-associative.* A 4-way cache has 256 blocks of 16 bytes. Addresses have 24 bits. How many tag bits are there?

- (A) 16
- (B) 14
- (C) 12
- (D) 10

<details><summary>Show answer</summary>

**(B)** 14

256/4 = 64 sets: 6 bits. Offset: 4 bits. 24 − 6 − 4 = 14.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q72.** *Page replacement.* Match each method with its rule for the page to remove.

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

**Q73.** *Methods.* Match each method with its typical problem.

| | List I | | List II |
|---|---|---|---|
| **A** | FCFS | **I** | Short jobs wait behind a long one |
| **B** | SJF | **II** | The length of the next burst is not known |
| **C** | Priority | **III** | Too many context switches |
| **D** | Round robin with a tiny slice | **IV** | Low priorities may starve |

Options:

- (A) A-III, B-II, C-IV, D-I
- (B) A-I, B-II, C-IV, D-III
- (C) A-IV, B-II, C-III, D-I
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

The first problem is called the convoy effect.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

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

**Q75.** *Life of a process.* Put the states in the order of a process that waits once for the disk.

- **A.** New
- **B.** Waiting
- **C.** Running
- **D.** Ready

Options:

- (A) B, D, A, C
- (B) C, A, D, B
- (C) A, D, C, B
- (D) D, C, A, B

<details><summary>Show answer</summary>

**(C)** A, D, C, B

After waiting it goes back to ready, not directly to running.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q76.** *Ways to talk.* Match each way of communication with its fact.

| | List I | | List II |
|---|---|---|---|
| **A** | Shared memory | **I** | Quickest, but needs synchronisation |
| **B** | Pipe | **II** | A short notice, such as "stop" |
| **C** | Message queue | **III** | One-way stream between related processes |
| **D** | Signal | **IV** | Messages wait until they are read |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-III, C-I, D-II
- (C) A-IV, B-III, C-II, D-I
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-IV, D-II

Shared memory is quick because the kernel helps only at the start.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q77.** *Not equal to all.* Prices in shop S: 40, 55, 70. Which prices satisfy price > ALL (prices in S)?

- (A) Those above 40
- (B) None, because ALL needs equality
- (C) Those above 55
- (D) Only those above 70

<details><summary>Show answer</summary>

**(D)** Only those above 70

Larger than all means larger than the largest. > ANY would mean above 40.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q78.** *Warehouse words.* Match each word with its meaning.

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

**Q79.** *NULL.* Read the assertion and the reason, then choose.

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

**Q80.** *Vs of big data.* Match each V with its meaning.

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

**Q81.** *Support.* Of 500 baskets, 60 hold bread and jam. What is the support of {bread, jam}?

- (A) 8.3%
- (B) 12%
- (C) 60%
- (D) 30%

<details><summary>Show answer</summary>

**(B)** 12%

60/500 = 0.12.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q82.** *BCNF.* Read the assertion and the reason, then choose.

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

**Q83.** *ACID.* Match each property with its meaning.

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

**Q84.** *SQL injection.* Which is the most direct defence against SQL injection?

- (A) Adding an index to the login column
- (B) Parameterised queries
- (C) Hiding database error messages only
- (D) Encrypting the tables on disk

<details><summary>Show answer</summary>

**(B)** Parameters are treated as data and cannot become part of the command. The other steps do not stop the injected text from being run.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q85.** *Nested loops.* Table R has 40 blocks and S has 300 blocks. Block nested loops use one block for each. How many block reads are needed at least?

- (A) 12,300
- (B) 12,040
- (C) 12,000
- (D) 340

<details><summary>Show answer</summary>

**(B)** 12,040

Smaller table outside: 40 + 40 × 300 = 12,040.

Topic: [Query processing and optimization](../../paper-2/unit-04/06-query-processing-and-optimization.md)

</details>

**Q86.** *Layers.* Read the assertion and the reason, then choose.

- **Assertion A:** A new kind of cable can be used without changing web browsers.
- **Reason R:** Every layer must know the inner details of all the layers below it.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

Each layer uses only the **service** of the layer below. That is the main gain of building networks in layers.

Topic: [Network models](../../paper-2/unit-09/03-network-models.md)

</details>

**Q87.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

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

**Q88.** *Opening and closing TCP.* Put the first messages of a TCP connection and its use in order.

- **A.** Client sends ACK
- **B.** Data is sent
- **C.** Server sends SYN + ACK
- **D.** Client sends SYN

Options:

- (A) D, C, A, B
- (B) C, D, A, B
- (C) C, A, D, B
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(A)** D, C, A, B

Three messages set up the connection. Only then does normal data flow.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q89.** *Protocol and transport.* Match each protocol with its usual transport and port.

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

**Q90.** *Harmful programs.* Match each kind with its behaviour.

| | List I | | List II |
|---|---|---|---|
| **A** | Virus | **I** | Hides in another file and spreads when it is run |
| **B** | Worm | **II** | Looks useful but does harm |
| **C** | Trojan horse | **III** | Spreads by itself through the network |
| **D** | Ransomware | **IV** | Locks files and asks for money |

Options:

- (A) A-I, B-IV, C-III, D-II
- (B) A-III, B-I, C-II, D-IV
- (C) A-I, B-II, C-IV, D-III
- (D) A-I, B-III, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-I, B-III, C-II, D-IV

A worm needs no host file and no click.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q91.** *Agents.* Match each kind of agent with its way of deciding.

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

**Q92.** *Environment of chess.* Chess (without a clock) is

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

**Q93.** *Space of DFS.* Branching factor 3, largest depth 10. How does the memory of depth-first **tree** search grow?

- (A) With 3 + 10¹⁰
- (B) With 3¹⁰
- (C) With 10³
- (D) With 3 × 10

<details><summary>Show answer</summary>

**(D)** With 3 × 10

DFS stores one path and the brothers along it: O(bm). BFS would need O(bᵈ).

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q94.** *Hill climbing trouble.* Match each problem with its picture.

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

**Q95.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q96.** *Iterative deepening.* Read the assertion and the reason, then choose.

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

**Q97.** *Minimax.* MAX moves first. Three MIN nodes have leaves (4, 9), (6, 7) and (2, 12). What is the value of the root?

- (A) 6
- (B) 9
- (C) 12
- (D) 4

<details><summary>Show answer</summary>

**(A)** 6

MIN gives 4, 6 and 2. MAX takes the largest: 6.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q98.** *Models.* How many of the 16 rows make (p ∨ q) ∧ (r ∨ s) true?

- (A) 7
- (B) 9
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(B)** 9

Each bracket is true in 3 of 4 cases: 3 × 3 = 9.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q99.** *English to logic.* Which formula says "Every student likes some subject"?

- (A) ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))
- (B) ∃y (Subject(y) ∧ ∀x (Student(x) → Likes(x, y)))
- (C) ∀x (Student(x) ∧ ∃y (Subject(y) → Likes(x, y)))
- (D) ∃x (Student(x) → ∀y (Subject(y) ∧ Likes(x, y)))

<details><summary>Show answer</summary>

**(A)** ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))

With ∃y in front, **one** subject would have to be liked by all. With ∧ after ∀x, everything in the world would be a student.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q100.** *Joint table.* P(cold and cough) = 0.06, P(cold, no cough) = 0.02, P(no cold, cough) = 0.09. What is P(cold given cough)?

- (A) 0.75
- (B) 0.06
- (C) 0.40
- (D) 0.15

<details><summary>Show answer</summary>

**(C)** 0.40

P(cough) = 0.06 + 0.09 = 0.15 and 0.06/0.15 = 0.4.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>
