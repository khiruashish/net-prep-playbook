# December 2022, Shift I: practice paper

[2022 past papers](../2022.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2022, Shift I paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. 97 match the topic of the real question. The other 3 come from the same unit, because the site has no more questions on that topic.

## Questions

**Q1.** *Everyday sentences.* B(x) means "x is a bird" and F(x) means "x can fly". Match.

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

**Q3.** *Stars and bars.* In how many ways can 9 equal pens go to 4 children?

- (A) 495
- (B) 220
- (C) 126
- (D) 84

<details><summary>Show answer</summary>

**(B)** 220

C(9 + 3, 3) = C(12, 3) = 220.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q4.** *Pigeonhole.* How many people must be in a room so that at least 4 were born in the same month?

- (A) 13
- (B) 48
- (C) 37
- (D) 36

<details><summary>Show answer</summary>

**(C)** 37

With 36 people every month could have exactly 3. One more gives a fourth: 12 × 3 + 1 = 37.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q5.** *Booth's algorithm.* In Booth's multiplication, the current multiplier bit is 1 and the bit to its right is 0. The action before the shift is

- (A) Complement the multiplier
- (B) Add the multiplicand
- (C) Subtract the multiplicand
- (D) No addition or subtraction

<details><summary>Show answer</summary>

**(C)** The pair 10 marks the start of a run of 1s, where the multiplicand is subtracted. The pair 01 marks the end, where it is added.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q6.** *Group size.* In a K-map with 4 variables, a group of 8 ones gives a term with

- (A) 3 letters
- (B) 2 letters
- (C) 1 letter
- (D) 4 letters

<details><summary>Show answer</summary>

**(C)** 1 letter

Each doubling of the group removes one letter: 4 − 3 = 1.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

</details>

**Q7.** *Ring and Johnson.* With 6 flip-flops, a ring counter and a Johnson counter have how many states?

- (A) 6 and 64
- (B) 6 and 12
- (C) 64 and 12
- (D) 12 and 6

<details><summary>Show answer</summary>

**(B)** 6 and 12

Ring: n. Johnson (twisted ring): 2n.

Topic: [Flip-flops and sequential circuits](../../paper-2/unit-02/03-flip-flops-and-sequential-circuits.md)

</details>

**Q8.** *Booth's algorithm.* How many additions and subtractions together does Booth's algorithm need for the 8-bit multiplier 01111100?

- (A) 8
- (B) 6
- (C) 5
- (D) 2

<details><summary>Show answer</summary>

**(D)** There is one run of 1s: one subtraction at its start and one addition at its end. Simple shift-and-add would need 5 additions.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q9.** *Binding times.* Order these from early to late binding.

- **A.** Value of a variable while running
- **B.** Type of a C variable at compile time
- **C.** Meaning of + is fixed when the language is designed
- **D.** Address of a library function at link time

Options:

- (A) C, B, D, A
- (B) A, C, D, B
- (C) A, B, D, C
- (D) C, D, A, B

<details><summary>Show answer</summary>

**(A)** C, B, D, A

Early binding is quick. Late binding is flexible.

Topic: [Language design and translation](../../paper-2/unit-03/01-language-design-and-translation.md)

</details>

**Q10.** *Pointers.* Which operations are allowed on two pointers p and q into the same int array?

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

**Q11.** *Exceptions.* What happens if an exception is thrown and no catch fits?

- (A) The compiler reports an error
- (B) The exception is ignored
- (C) The program is ended by terminate()
- (D) The function is started again

<details><summary>Show answer</summary>

**(C)** The program is ended by terminate()

catch(…) at the end would accept every exception.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q12.** *Bézier curves.* Which are true?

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

**Q13.** *Attributes.* Match each kind of attribute with an example.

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

**Q14.** *Candidate keys.* R(P, Q, R, S) with P → Q, Q → P, P → R, R → S. How many candidate keys are there?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

P gives Q, R, S. Q gives P and then everything. R and S cannot give P, so the keys are P and Q.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q15.** *Disk scheduling.* Which statements are true?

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

**Q16.** *k-nearest neighbour.* The neighbours of a new point, from nearest to farthest, have classes A, B, B, A, A. The classes given by k = 3 and k = 5 are

- (A) A and B
- (B) B and A
- (C) A and A
- (D) B and B

<details><summary>Show answer</summary>

**(B)** For k = 3 the votes are A, B, B. For k = 5 there are three A and two B.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q17.** *Access list.* In an access matrix the rows are users and the columns are files. Storing it by **rows** gives

- (A) capability lists
- (B) log files
- (C) access control lists
- (D) page tables

<details><summary>Show answer</summary>

**(A)** capability lists

By columns, each file has its access control list.

Topic: [Security and virtual machines](../../paper-2/unit-05/09-security-and-virtual-machines.md)

</details>

**Q18.** *Busy waiting.* Which statements are true?

- **A.** A spinlock keeps testing in a loop
- **B.** A spinlock is useful when the wait is very short
- **C.** A spinlock is a good choice on a machine with one CPU
- **D.** A blocked process uses no CPU time

Options:

- (A) B and D only
- (B) A, B and D only
- (C) B only
- (D) B, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

With one CPU the waiting loop only keeps the owner of the lock from running.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q19.** *Page replacement.* Match each method with its rule for the page to remove.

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

**Q20.** *Models.* Match each model with its weak or strong point.

| | List I | | List II |
|---|---|---|---|
| **A** | Many-to-one | **I** | Each user thread needs a kernel thread |
| **B** | One-to-one | **II** | One blocking call stops all threads |
| **C** | Many-to-many | **III** | Threads are made beforehand and used again |
| **D** | Thread pool | **IV** | Flexible, but hard to build |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-II, B-IV, C-III, D-I
- (C) A-II, B-I, C-IV, D-III
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(C)** A-II, B-I, C-IV, D-III

Linux and Windows use one-to-one.

Topic: [Threads](../../paper-2/unit-05/04-threads.md)

</details>

**Q21.** *MVC.* Read the assertion and the reason, then choose.

- **Assertion A:** In MVC the look of a page can be changed without touching the business rules.
- **Reason R:** The controller receives the actions of the user.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is that the view and the model are separate parts.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q22.** *Risk exposure.* A risk has the chance 0.3 and would cost ₹2,00,000. What is the exposure?

- (A) ₹2,00,000
- (B) ₹60,000
- (C) ₹1,40,000
- (D) ₹6,667

<details><summary>Show answer</summary>

**(B)** ₹60,000

0.3 × 2,00,000 = 60,000.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q23.** *Design patterns.* Match each pattern with its idea.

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

**Q24.** *Which box?.* Match each method with its kind.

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

**Q25.** *Rotations.* A new key makes an AVL node unbalanced. Match the place of the new key with the repair.

| | List I | | List II |
|---|---|---|---|
| **A** | Left of the left child | **I** | Left, then right rotation |
| **B** | Right of the right child | **II** | One right rotation |
| **C** | Right of the left child | **III** | Right, then left rotation |
| **D** | Left of the right child | **IV** | One left rotation |

Options:

- (A) A-II, B-IV, C-I, D-III
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-II, C-I, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-I, D-III

Straight cases need one rotation. Zig-zag cases need two.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q26.** *Fast Fourier transform.* Two polynomials of degree n in coefficient form can be multiplied through the FFT in

- (A) Θ(n²)
- (B) Θ(n)
- (C) Θ(n log n)
- (D) Θ(n² log n)

<details><summary>Show answer</summary>

**(C)** Two transforms, a pointwise product in Θ(n) and one inverse transform. The simple method takes Θ(n²).

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

</details>

**Q27.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 14
- (B) 5
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(A)** 14

C(8, 4)/5 = 70/5 = 14.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q28.** *Adjacency matrix.* An undirected graph has 100 vertices and 200 edges. How many entries has its adjacency matrix, and how many nodes have its adjacency lists?

- (A) 400 and 10,000
- (B) 10,000 and 400
- (C) 10,000 and 200
- (D) 200 and 400

<details><summary>Show answer</summary>

**(B)** 10,000 and 400

100 × 100, and each edge appears in two lists. Lists are better for thin graphs.

Topic: [Graphs and hashing](../../paper-2/unit-07/03-graphs-and-hashing.md)

</details>

**Q29.** *Ambiguous grammar.* Which grammar is ambiguous?

- (A) S → S + S ∣ a
- (B) S → aSa ∣ bSb ∣ c
- (C) S → aSb ∣ ε
- (D) S → aS ∣ b

<details><summary>Show answer</summary>

**(A)** S → S + S ∣ a

a + a + a has two parse trees. In the other grammars each word has only one.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q30.** *Grammar types.* Match each type with the shape of its rules.

| | List I | | List II |
|---|---|---|---|
| **A** | Type 3 | **I** | The right side is never shorter than the left |
| **B** | Type 2 | **II** | A → aB or A → a |
| **C** | Type 1 | **III** | One variable on the left, anything on the right |
| **D** | Type 0 | **IV** | No limits, except a variable on the left |

Options:

- (A) A-IV, B-III, C-II, D-I
- (B) A-II, B-IV, C-III, D-I
- (C) A-I, B-II, C-III, D-IV
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-I, D-IV

Every step to a lower number allows more.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q31.** *Lexer.* Read the assertion and the reason, then choose.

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

**Q32.** *Not regular.* Which language is **not** regular?

- (A) Words that begin and end with the same letter
- (B) Words with equal numbers of a's and b's
- (C) Words whose length divides by 7
- (D) {aⁿbᵐ ∣ n, m ≥ 0}

<details><summary>Show answer</summary>

**(B)** Words with equal numbers of a's and b's

Comparing two counts without a limit needs unlimited memory. The other three need only a fixed number of states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q33.** *Direct and indirect delivery.* Host H sends a packet through router R to host K on another network, without NAT. In the frame leaving H, the destination addresses are

- (A) MAC of R and IP of R
- (B) MAC of R and IP of K
- (C) MAC of K and IP of R
- (D) MAC of K and IP of K

<details><summary>Show answer</summary>

**(B)** In indirect delivery the frame goes to the next hop, while the IP packet stays addressed to the final host.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q34.** *CRC.* Data 1011, generator 1001. Which word is sent?

- (A) 1011001
- (B) 1011010
- (C) 1011011
- (D) 1011100

<details><summary>Show answer</summary>

**(B)** 1011010

Add 3 zeros: 1011000. Dividing by 1001 with XOR leaves 010, which replaces the zeros.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q35.** *Selective repeat window.* Sequence numbers have 4 bits. What is the largest sender window in selective repeat?

- (A) 16
- (B) 15
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(C)** 8

Selective repeat allows half of the numbers: 2⁴/2 = 8. Go-back-N would allow 15.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q36.** *Hamming distance.* A code has smallest distance 7. How many wrong bits can it always correct?

- (A) 3
- (B) 6
- (C) 7
- (D) 4

<details><summary>Show answer</summary>

**(A)** 3

Correcting t errors needs distance 2t + 1. 2 × 3 + 1 = 7.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q37.** *Hill climbing trouble.* Match each problem with its picture.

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

**Q38.** *Certainty factors.* A rule has the certainty 0.8. Its condition is known with the certainty 0.5. How certain is the conclusion?

- (A) 0.80
- (B) 0.50
- (C) 0.90
- (D) 0.40

<details><summary>Show answer</summary>

**(D)** 0.40

The factor of the condition is multiplied by the factor of the rule: 0.5 × 0.8.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q39.** *Membership function.* A triangular fuzzy set is given by (20, 30, 50). The membership of 44 is

- (A) 0.8
- (B) 0.7
- (C) 0.6
- (D) 0.3

<details><summary>Show answer</summary>

**(D)** 44 is on the falling side: (50 − 44)/(50 − 30) = 6/20 = 0.3.

Topic: [Fuzzy sets](../../paper-2/unit-10/07-fuzzy-sets.md)

</details>

**Q40.** *Agents.* Match each kind of agent with its way of deciding.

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

**Q41.** *Order of an element.* What is the order of 3 in the group of the numbers 1 to 6 under multiplication mod 7?

- (A) 2
- (B) 7
- (C) 3
- (D) 6

<details><summary>Show answer</summary>

**(D)** 6

The powers are 3, 2, 6, 4, 5, 1. It takes six steps to reach 1, so 3 generates the group.

Topic: [Group theory](../../paper-2/unit-01/05-group-theory.md)

</details>

**Q42.** *B-trees.* Which statements are true for a B-tree of order m (at most m children)?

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

**Q43.** *Relations on people.* Match each relation with its property.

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

**Q44.** *De Morgan.* (A + B′)′ is equal to

- (A) A′ + B
- (B) A′B
- (C) A′B′
- (D) AB′

<details><summary>Show answer</summary>

**(B)** A′B

Break the bar, change + into ·, and each letter changes: A′ · B.

Topic: [Logic gates and Boolean algebra](../../paper-2/unit-02/01-logic-gates-and-boolean-algebra.md)

</details>

**Q45.** *RAM and ROM.* Which statements are true?

- **A.** DRAM must be refreshed
- **B.** SRAM is quicker than DRAM
- **C.** DRAM needs more transistors for each bit than SRAM
- **D.** EEPROM keeps its data without power

Options:

- (A) A only
- (B) All of them
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

A DRAM bit needs one transistor and a capacitor. An SRAM bit needs about six transistors.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q46.** *Has-a or is-a.* Which pair should use composition and not inheritance?

- (A) Car and Engine
- (B) Dog and Animal
- (C) Circle and Shape
- (D) Car and Vehicle

<details><summary>Show answer</summary>

**(A)** Car and Engine

A car **has** an engine. It is not a kind of engine.

Topic: [Object-oriented programming](../../paper-2/unit-03/04-object-oriented-programming.md)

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

**Q48.** *GET and POST.* Which is true?

- (A) GET shows the form data in the address, POST sends them in the body
- (B) Both hide the data in the same way
- (C) POST shows the form data in the address
- (D) GET can be used only for pictures

<details><summary>Show answer</summary>

**(A)** GET shows the form data in the address, POST sends them in the body

So a password should never be sent with GET.

Topic: [Web programming](../../paper-2/unit-03/06-web-programming.md)

</details>

**Q49.** *ACID.* Match each property with its meaning.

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

**Q50.** *Second normal form.* Marks(roll, subject, teacher, marks) has key (roll, subject), and subject → teacher. What is the problem?

- (A) A partial dependency, so it is not in 2NF
- (B) A transitive dependency, so it is not in 3NF only
- (C) There is no problem
- (D) A multivalued dependency

<details><summary>Show answer</summary>

**(A)** A partial dependency, so it is not in 2NF

teacher depends on only a part of the key.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q51.** *Goals.* What should a scheduler make **small**?

- **A.** Waiting time
- **B.** Response time
- **C.** CPU use
- **D.** Turnaround time

Options:

- (A) A and D only
- (B) A only
- (C) B, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

CPU use and throughput should be large.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q52.** *SJF.* Four processes arrive at 0 and need 7, 3, 9 and 5 ms. What is the average waiting time with shortest job first?

- (A) 6.5 ms
- (B) 8 ms
- (C) 6 ms
- (D) 12.5 ms

<details><summary>Show answer</summary>

**(A)** 6.5 ms

Order 3, 5, 7, 9. Waits 0, 3, 8, 15: 26/4 = 6.5.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q53.** *Paging and segmentation.* Which statements are true?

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

**Q54.** *Cyclomatic complexity.* A flow graph has 11 edges and 8 nodes, in one piece. What is its cyclomatic complexity?

- (A) 19
- (B) 4
- (C) 3
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

E − N + 2 = 11 − 8 + 2 = 5.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q55.** *Levels.* Match each test with its aim.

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

**Q56.** *Smallest AVL tree.* The height of one node is 0. What is the smallest number of nodes in an AVL tree of height 4?

- (A) 31
- (B) 12
- (C) 7
- (D) 20

<details><summary>Show answer</summary>

**(B)** 12

N(h) = N(h − 1) + N(h − 2) + 1: 1, 2, 4, 7, 12.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q57.** *Classes.* Match each class with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | P | **I** | A given answer is checked in polynomial time |
| **B** | NP | **II** | Solved in polynomial time |
| **C** | NP-hard | **III** | In NP and NP-hard |
| **D** | NP-complete | **IV** | At least as hard as every problem in NP |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-III, B-II, C-IV, D-I
- (D) A-I, B-III, C-IV, D-II

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-IV, D-III

The halting problem is NP-hard but not in NP.

Topic: [Complexity theory](../../paper-2/unit-07/08-complexity-theory.md)

</details>

**Q58.** *Dynamic programming.* When does dynamic programming fit?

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

**Q59.** *Machines.* Match each idea with its fact.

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

**Q60.** *Attributes.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Synthesised attribute | **I** | Comes from the parent or from brothers |
| **B** | Inherited attribute | **II** | Comes from the children |
| **C** | S-attributed | **III** | Only synthesised attributes |
| **D** | L-attributed | **IV** | Can be worked out from left to right |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-I, B-III, C-II, D-IV
- (C) A-II, B-I, C-IV, D-III
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Every S-attributed definition is also L-attributed.

Topic: [Semantic analysis](../../paper-2/unit-08/07-semantic-analysis.md)

</details>

**Q61.** *Bit stuffing.* Read the assertion and the reason, then choose.

- **Assertion A:** In HDLC the sender adds a 0 after five 1s in the data.
- **Reason R:** HDLC works on the data link layer.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for the added 0 is different: the flag 01111110 must never appear inside the data.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q62.** *Longest prefix.* A router has the lines 192.168.0.0/16 → P, 192.168.32.0/19 → Q, 192.168.48.0/20 → R and default → S. Where does a packet for 192.168.50.7 go?

- (A) Q
- (B) P
- (C) S
- (D) R

<details><summary>Show answer</summary>

**(D)** R

P, Q and R all match. The router takes the longest mask, /20, which covers 192.168.48.0 to 192.168.63.255.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q63.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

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

**Q64.** *Kinds of learning.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | Supervised | **I** | Examples with the right answers |
| **B** | Unsupervised | **II** | Rewards and penalties for actions |
| **C** | Reinforcement | **III** | Finds groups without answers |
| **D** | Hebbian | **IV** | Units active together get a stronger link |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-I, B-II, C-IV, D-III
- (C) A-I, B-III, C-II, D-IV
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(C)** A-I, B-III, C-II, D-IV

Hebb's idea is often said as "what fires together, wires together".

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q65.** *Rational agent.* Read the assertion and the reason, then choose.

- **Assertion A:** A rational agent always reaches the best result.
- **Reason R:** A rational agent does what is expected to be best with its present knowledge.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Bad luck or hidden facts can still spoil the result.

Topic: [Approaches to AI](../../paper-2/unit-10/01-approaches-to-ai.md)

</details>

**Q66.** *Methods.* Match each problem with its usual method.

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

**Q67.** *Subroutines.* Which are true?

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

**Q68.** *Logical input devices.* Which logical input device is used to select an existing part of a picture?

- (A) Valuator
- (B) Stroke
- (C) Pick
- (D) Locator

<details><summary>Show answer</summary>

**(C)** A locator gives one position, a stroke gives a series of positions and a valuator gives a number.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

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

**Q70.** *Best fit.* Free holes in order: 300, 120, 500, 200 KB. Which hole does best fit give to a 180 KB process?

- (A) 200 KB
- (B) 120 KB
- (C) 300 KB
- (D) 500 KB

<details><summary>Show answer</summary>

**(A)** 200 KB

Best fit takes the smallest hole that is large enough. First fit would take 300 and worst fit 500.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q71.** *Exhaustive testing.* Read the assertion and the reason, then choose.

- **Assertion A:** Enough testing proves that a normal program has no mistakes.
- **Reason R:** Trying every possible input would take far too long.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

Testing can show that mistakes exist, not that there are none.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q72.** *Fractional knapsack.* The capacity is 10 kg. Items (value, weight): (60, 5), (40, 4), (30, 6). What is the best value if parts are allowed?

- (A) 130
- (B) 100
- (C) 90
- (D) 105

<details><summary>Show answer</summary>

**(D)** 105

Values for 1 kg: 12, 10, 5. Take 5 kg + 4 kg + 1 kg: 60 + 40 + 5.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q73.** *Parser power.* Order these parsers from weakest to strongest.

- **A.** LR(0)
- **B.** LALR(1)
- **C.** LR(1)
- **D.** SLR(1)

Options:

- (A) D, B, A, C
- (B) A, B, D, C
- (C) B, D, C, A
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(D)** A, D, B, C

SLR and LALR have equally many states. LR(1) can have many more.

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q74.** *From the user to the cable.* Order the OSI layers from top to bottom.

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

**Q75.** *XOR.* Why can one perceptron not learn XOR?

- (A) The learning rate is too small
- (B) XOR needs negative inputs
- (C) No single straight line separates the two classes
- (D) XOR has too many inputs

<details><summary>Show answer</summary>

**(C)** No single straight line separates the two classes

(0,1) and (1,0) are on one side, (0,0) and (1,1) on the other. One hidden layer solves it.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q76.** *Euler and Hamilton.* Which statements are true for connected graphs?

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

**Q77.** *Registers.* Match each register with its content.

| | List I | | List II |
|---|---|---|---|
| **A** | PC | **I** | The instruction being done |
| **B** | IR | **II** | Address for the memory |
| **C** | AR | **III** | Address of the next instruction |
| **D** | AC | **IV** | Result of the calculation |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-I, B-IV, C-II, D-III
- (C) A-I, B-III, C-II, D-IV
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

The data register DR holds the operand from memory.

Topic: [Basic computer organization](../../paper-2/unit-02/06-basic-computer-organization.md)

</details>

**Q78.** *Costs.* Match each method with its worst case.

| | List I | | List II |
|---|---|---|---|
| **A** | Merge sort | **I** | O(n log n), extra memory |
| **B** | Heap sort | **II** | O(n log n), in place |
| **C** | Quick sort | **III** | O(n + k), only for small whole numbers |
| **D** | Counting sort | **IV** | O(n²), but quick on average |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-I, B-II, C-IV, D-III
- (C) A-IV, B-II, C-I, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

k is the size of the range of numbers.

Topic: [Searching and sorting](../../paper-2/unit-07/05-searching-and-sorting.md)

</details>

**Q79.** *Serialisable?.* The schedule is r1(X), w2(X), w1(X). What is it?

- (A) Conflict serialisable as T2, T1
- (B) Not conflict serialisable
- (C) Serial
- (D) Conflict serialisable as T1, T2

<details><summary>Show answer</summary>

**(B)** Not conflict serialisable

r1 before w2 gives T1 → T2, and w2 before w1 gives T2 → T1: a loop.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q80.** *RAID 5 space.* Five disks of 2 TB form RAID 5. How much data can be stored?

- (A) 6 TB
- (B) 10 TB
- (C) 5 TB
- (D) 8 TB

<details><summary>Show answer</summary>

**(D)** 8 TB

One disk's worth of space goes to parity: 4 × 2 = 8 TB.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q81.** *Prototype model.* Put the steps in order.

- **A.** Make a quick design
- **B.** Collect the first needs
- **C.** Customer tries it and comments
- **D.** Build the prototype

Options:

- (A) B, A, D, C
- (B) B, D, A, C
- (C) D, B, A, C
- (D) C, A, D, B

<details><summary>Show answer</summary>

**(A)** B, A, D, C

The loop repeats until the customer is satisfied. Then the real system is built.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q82.** *Minimax.* MAX moves first. Three MIN nodes have leaves (4, 9), (6, 7) and (2, 12). What is the value of the root?

- (A) 6
- (B) 9
- (C) 12
- (D) 4

<details><summary>Show answer</summary>

**(A)** 6

MIN gives 4, 6 and 2. MAX takes the largest: 6.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q83.** *Expression to small DFA.* Put the usual steps from a regular expression to a smallest DFA in order.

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

**Q84.** *Diffie-Hellman.* p = 13, g = 2. Asha's secret is 3 and Bala's secret is 5. What is their common key?

- (A) 2
- (B) 6
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(C)** 8

Asha sends 2³ mod 13 = 8. Bala works out 8⁵ mod 13 = 8. The other way: 2⁵ mod 13 = 6 and 6³ mod 13 = 8.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q85.** *Perceptron update.* Weight 0.3, learning rate 0.1, input 2, wanted output 1, given output 0. What is the new weight?

- (A) 0.5
- (B) 0.1
- (C) 0.4
- (D) 0.32

<details><summary>Show answer</summary>

**(A)** 0.5

New = old + rate × (wanted − given) × input = 0.3 + 0.1 × 1 × 2 = 0.5.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q86.** *Thrashing.* Read the assertion and the reason, then choose.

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

**Q87.** *Keys.* Which statements are true?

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

**Q88.** *Functional?.* Which is a **functional** requirement?

- (A) The code follows a house style
- (B) The page opens within 2 seconds
- (C) The system is available 99.9% of the time
- (D) The user can cancel an order

<details><summary>Show answer</summary>

**(D)** The user can cancel an order

It says what the system does. The others say how well.

Topic: [Requirements](../../paper-2/unit-06/02-requirements.md)

</details>

**Q89.** *Complement.* L and its complement are both recursively enumerable. Then L is

- (A) Not recursive
- (B) Regular
- (C) Recursive
- (D) Context-free

<details><summary>Show answer</summary>

**(C)** Recursive

Run both machines side by side. One of them must say yes, so there is always an answer.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q90.** *One training round.* Put the steps of backpropagation in order.

- **A.** Change the weights
- **B.** Send the input forward
- **C.** Send the error backward
- **D.** Compare the output with the target

Options:

- (A) B, A, D, C
- (B) B, D, C, A
- (C) D, B, C, A
- (D) A, D, C, B

<details><summary>Show answer</summary>

**(B)** B, D, C, A

The four steps repeat for all examples, many times.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q91.** *0/1 knapsack.* The capacity is 7 kg. Items (value, weight): (10, 3), (13, 4), (18, 6). What is the best value if items cannot be cut?

- (A) 28
- (B) 23
- (C) 18
- (D) 31

<details><summary>Show answer</summary>

**(B)** 23

3 kg + 4 kg fit exactly: 10 + 13 = 23.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q92.** *Longest common subsequence.* How long is the longest common subsequence of STONE and LONGEST?

- (A) 4
- (B) 5
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

ONE occurs in both, with gaps in LONGEST.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q93.** The solution of T(n) = 2T(n/2) + n log n is

- (A) Θ(n log² n)
- (B) Θ(n log n)
- (C) Θ(n²)
- (D) Θ(n)

<details><summary>Show answer</summary>

**(A)** f(n) = n^(log₂2) × log n, so one extra log factor appears.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q94.** Which function grows fastest?

- (A) n¹⁰⁰
- (B) 2ⁿ
- (C) (log n)¹⁰⁰
- (D) n!

<details><summary>Show answer</summary>

**(D)** Factorial grows faster than any exponential with a fixed base, and exponentials beat polynomials.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q95.** Match the algorithm with the design technique.<br>
I. Floyd-Warshall, II. Kruskal, III. Strassen, IV. N-queens<br>
a. Greedy, b. Backtracking, c. Dynamic programming, d. Divide and conquer

- (A) I-a, II-c, III-d, IV-b
- (B) I-c, II-a, III-d, IV-b
- (C) I-c, II-a, III-b, IV-d
- (D) I-d, II-a, III-c, IV-b

<details><summary>Show answer</summary>

**(B)** These are the standard classifications.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q96.** *SQL families.* Match each command with its family.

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

**Q97.** *Removing things.* Match each command with its effect.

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

**Q98.** *Count.* Column bonus holds 100, NULL, 300, NULL, 200. What do COUNT(\*) and AVG(bonus) give?

- (A) 3 and 120
- (B) 5 and 200
- (C) 3 and 200
- (D) 5 and 120

<details><summary>Show answer</summary>

**(B)** 5 and 200

COUNT(\*) counts rows. AVG leaves out NULLs: 600/3 = 200.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q99.** *WHERE or HAVING.* Which query lists departments with more than 10 workers?

- (A) `SELECT dept FROM emp HAVING dept > 10`
- (B) `SELECT dept FROM emp GROUP BY dept WHERE COUNT(*) > 10`
- (C) `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`
- (D) `SELECT dept FROM emp WHERE COUNT(*) > 10 GROUP BY dept`

<details><summary>Show answer</summary>

**(C)** `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`

WHERE tests single rows before grouping. HAVING tests groups.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q100.** *UNION.* Which statements are true?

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
