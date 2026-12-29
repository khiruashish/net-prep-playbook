# December 2016, Paper 3: practice paper

[2016 past papers](../2016.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2016, Paper 3 paper, so you can practise the same mix.

**Questions:** 75 | **Marks:** 150 (2 each, no negative marking) | **Suggested time:** 90 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Interrupts.* Which are true?

- **A.** In daisy chaining the device nearest to the CPU has the highest priority
- **B.** A non-maskable interrupt cannot be switched off
- **C.** In polling, special hardware finds the device
- **D.** A vectored interrupt brings the address of its routine

Options:

- (A) A, B and D only
- (B) A and B only
- (C) A, C and D only
- (D) A only

<details><summary>Show answer</summary>

**(A)** A, B and D only

In **polling**, software asks the devices one after another.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q2.** *Address bits.* How many address and data lines has a 64K × 8 memory?

- (A) 6 and 8
- (B) 16 and 3
- (C) 16 and 8
- (D) 64 and 8

<details><summary>Show answer</summary>

**(C)** 16 and 8

64K = 2¹⁶ places, each with 8 bits.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q3.** *Microinstruction.* A control memory has 512 words. How many bits has the address of the next microinstruction?

- (A) 10
- (B) 8
- (C) 9
- (D) 512

<details><summary>Show answer</summary>

**(C)** 9

2⁹ = 512.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

</details>

**Q4.** *RISC.* Which fit a RISC processor?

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

**Q5.** *Subroutines.* Which are true?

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

**Q6.** *Two kinds of microcode.* Match each with its property.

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

**Q7.** *Conflict.* Which pair of operations is **in conflict**?

- (A) T1 writes X, T2 writes Y
- (B) T1 reads X, T1 writes X
- (C) T1 reads X, T2 reads X
- (D) T1 reads X, T2 writes X

<details><summary>Show answer</summary>

**(D)** T1 reads X, T2 writes X

There must be different transactions, the same item and at least one write.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q8.** *Outer join.* Table X has keys 1, 2, 3, 4. Table Y has keys 3, 4, 5. How many rows has the full outer join on the key?

- (A) 2
- (B) 12
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

Two keys match (3, 4). Add the lonely rows 1, 2 from X and 5 from Y: 2 + 2 + 1 = 5.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q9.** *Natural join size.* R(A, B) has 40 rows and S(B, C) has 12 rows. B is the primary key of S, and a non-null foreign key in R. How many rows does the natural join have?

- (A) 52
- (B) 40
- (C) 480
- (D) 12

<details><summary>Show answer</summary>

**(B)** 40

Each row of R finds exactly one partner in S, so the join has as many rows as R.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q10.** *Closure.* R(A, B, C, D, E) with A → B, B → C, CD → E. What is {A, D}⁺?

- (A) {A, B, C, D, E}
- (B) {A, B, C, D}
- (C) {A, B, D, E}
- (D) {A, D}

<details><summary>Show answer</summary>

**(A)** {A, B, C, D, E}

A gives B, B gives C, and C with D gives E. So AD is a key.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q11.** *Logical order.* In which order does SQL work out these parts of a query?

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

**Q12.** *Nodes from height.* The height of a tree with only a root is 0. What is the largest number of nodes in a binary tree of height 4?

- (A) 16
- (B) 15
- (C) 32
- (D) 31

<details><summary>Show answer</summary>

**(D)** 31

1 + 2 + 4 + 8 + 16 = 2⁵ − 1 = 31.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q13.** *Frame buffer.* How much memory does a screen of 1024 × 1024 pixels with 256 colours need?

- (A) 8 MB
- (B) 1 MB
- (C) 3 MB
- (D) 256 KB

<details><summary>Show answer</summary>

**(B)** 1 MB

256 colours need 8 bits = 1 byte. 1024 × 1024 bytes = 1 MB.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q14.** *Bresenham start.* A line goes from (1, 1) to (8, 5). What is the first decision value 2Δy − Δx?

- (A) −1
- (B) 8
- (C) 3
- (D) 1

<details><summary>Show answer</summary>

**(D)** 1

Δx = 7 and Δy = 4: 8 − 7 = 1.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q15.** *Display words.* Match each word with its meaning.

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

**Q16.** *Midpoint ellipse.* For an ellipse with rx = 8 and ry = 6, centred at the origin, the initial decision parameter of region 1 in the midpoint algorithm is

- (A) 52
- (B) −400
- (C) −348
- (D) −332

<details><summary>Show answer</summary>

**(D)** p₀ = ry² − rx²·ry + rx²/4 = 36 − 384 + 16 = −332.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q17.** *Filling.* Which filling method starts from one inside point and paints until it meets a given **border colour**?

- (A) Edge fill
- (B) Boundary fill
- (C) Flood fill
- (D) Scan-line fill

<details><summary>Show answer</summary>

**(B)** Boundary fill

Flood fill instead replaces one **old colour** by a new one.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q18.** *Logical input devices.* Which logical input device is used to select an existing part of a picture?

- (A) Valuator
- (B) Stroke
- (C) Pick
- (D) Locator

<details><summary>Show answer</summary>

**(C)** A locator gives one position, a stroke gives a series of positions and a valuator gives a number.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q19.** *Not regular.* Which language is **not** regular?

- (A) Words that begin and end with the same letter
- (B) Words with equal numbers of a's and b's
- (C) Words whose length divides by 7
- (D) {aⁿbᵐ ∣ n, m ≥ 0}

<details><summary>Show answer</summary>

**(B)** Words with equal numbers of a's and b's

Comparing two counts without a limit needs unlimited memory. The other three need only a fixed number of states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q20.** *Counting states.* What is the smallest number of states of a complete DFA over {0, 1} for binary words whose number of 1s divides by 5?

- (A) 32
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 5

Only the remainder of the count of 1s matters: 0, 1, 2, 3 or 4. That is five states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q21.** *Closure.* L and M are regular. Which languages must be regular too?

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

**Q22.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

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

**Q23.** *Which are context-free?.* Which languages are context-free?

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

**Q24.** *Stars and bars.* In how many ways can 9 equal pens go to 4 children?

- (A) 495
- (B) 220
- (C) 126
- (D) 84

<details><summary>Show answer</summary>

**(B)** 220

C(9 + 3, 3) = C(12, 3) = 220.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q25.** *CSMA/CD.* Put the actions of a station in order when a clash happens.

- **A.** Listen until the cable is free
- **B.** Start to send
- **C.** Wait a random time and try again
- **D.** Notice the clash and send a jam signal

Options:

- (A) A, B, D, C
- (B) A, D, C, B
- (C) B, D, A, C
- (D) B, C, D, A

<details><summary>Show answer</summary>

**(A)** A, B, D, C

The random wait makes a second clash of the same two stations less likely.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q26.** *Selective repeat window.* Sequence numbers have 4 bits. What is the largest sender window in selective repeat?

- (A) 16
- (B) 15
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(C)** 8

Selective repeat allows half of the numbers: 2⁴/2 = 8. Go-back-N would allow 15.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q27.** *CRC.* Data 1011, generator 1001. Which word is sent?

- (A) 1011001
- (B) 1011010
- (C) 1011011
- (D) 1011100

<details><summary>Show answer</summary>

**(B)** 1011010

Add 3 zeros: 1011000. Dividing by 1001 with XOR leaves 010, which replaces the zeros.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q28.** *Overhead.* Each of 4 layers adds a 25-byte header to a 900-byte message. What share of the sent bytes is header?

- (A) 11%
- (B) 10%
- (C) 9%
- (D) 25%

<details><summary>Show answer</summary>

**(B)** 10%

100 bytes of header, 1000 bytes in all: 10%.

Topic: [Network models](../../paper-2/unit-09/03-network-models.md)

</details>

**Q29.** *RSA keys.* p = 5, q = 11 and e = 3. What is the private exponent d?

- (A) 37
- (B) 7
- (C) 13
- (D) 27

<details><summary>Show answer</summary>

**(D)** 27

φ(n) = 4 × 10 = 40. 3 × 27 = 81 = 2 × 40 + 1, so 3 × 27 leaves the remainder 1.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q30.** *CSMA/CD frame.* The speed is 100 Mbps and the largest one-way delay is 4 µs. What is the smallest frame?

- (A) 1600 bits
- (B) 400 bits
- (C) 200 bits
- (D) 800 bits

<details><summary>Show answer</summary>

**(D)** 800 bits

The sender must still be sending when a clash comes back: 2 × 4 µs × 100 Mbps = 800 bits.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q31.** *Loops.* for (i = 1; i &lt;= n; i = i \* 2) for (j = 0; j &lt; n; j++) work(); How often does work() run?

- (A) About log n times
- (B) About 2n times
- (C) About n² times
- (D) About n log n times

<details><summary>Show answer</summary>

**(D)** About n log n times

The outer loop doubles i, so it runs log n times. The inner loop always runs n times.

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q32.** *Which is easy?.* Which problem has a known polynomial method?

- (A) Longest simple path
- (B) Travelling salesman (decision)
- (C) 3-colouring of a graph
- (D) Shortest path between two towns

<details><summary>Show answer</summary>

**(D)** Shortest path between two towns

The other three are NP-complete.

Topic: [Complexity theory](../../paper-2/unit-07/08-complexity-theory.md)

</details>

**Q33.** *Smallest AVL tree.* The height of one node is 0. What is the smallest number of nodes in an AVL tree of height 4?

- (A) 31
- (B) 12
- (C) 7
- (D) 20

<details><summary>Show answer</summary>

**(B)** 12

N(h) = N(h − 1) + N(h − 2) + 1: 1, 2, 4, 7, 12.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q34.** *Fractional knapsack.* The capacity is 10 kg. Items (value, weight): (60, 5), (40, 4), (30, 6). What is the best value if parts are allowed?

- (A) 130
- (B) 100
- (C) 90
- (D) 105

<details><summary>Show answer</summary>

**(D)** 105

Values for 1 kg: 12, 10, 5. Take 5 kg + 4 kg + 1 kg: 60 + 40 + 5.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q35.** *0/1 knapsack.* The capacity is 7 kg. Items (value, weight): (10, 3), (13, 4), (18, 6). What is the best value if items cannot be cut?

- (A) 28
- (B) 23
- (C) 18
- (D) 31

<details><summary>Show answer</summary>

**(B)** 23

3 kg + 4 kg fit exactly: 10 + 13 = 23.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q36.** *Longest common subsequence.* How long is the longest common subsequence of STONE and LONGEST?

- (A) 4
- (B) 5
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

ONE occurs in both, with gaps in LONGEST.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q37.** *Ideas.* Match each idea with its example.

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

**Q38.** *Inheritance.* Which are true?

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

**Q39.** *Data hiding.* Read the assertion and the reason, then choose.

- **Assertion A:** Data members are usually private.
- **Reason R:** Other code can then change them only through checked methods.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

A method can refuse a wrong value, such as a negative age.

Topic: [Object-oriented programming](../../paper-2/unit-03/04-object-oriented-programming.md)

</details>

**Q40.** *Has-a or is-a.* Which pair should use composition and not inheritance?

- (A) Car and Engine
- (B) Dog and Animal
- (C) Circle and Shape
- (D) Car and Vehicle

<details><summary>Show answer</summary>

**(A)** Car and Engine

A car **has** an engine. It is not a kind of engine.

Topic: [Object-oriented programming](../../paper-2/unit-03/04-object-oriented-programming.md)

</details>

**Q41.** *HTML.* Match each tag with its use.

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

**Q42.** *XML.* Which rules must a well-formed XML document obey?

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

**Q43.** *Which box?.* Match each method with its kind.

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

**Q44.** *Boundary values.* A field accepts whole numbers from 18 to 60. Which set tests just inside, on and just outside the limits?

- (A) 17, 18, 19, 59, 60, 61
- (B) 18, 19, 59, 60
- (C) 17, 61
- (D) 18, 39, 60

<details><summary>Show answer</summary>

**(A)** 17, 18, 19, 59, 60, 61

Mistakes often sit at the edges, so test on both sides of each edge.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q45.** *Words.* Match each word with its meaning.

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

**Q46.** *Function points.* A project has 80 function points and the team makes 5 a week. How long does it take?

- (A) 13 weeks
- (B) 20 weeks
- (C) 16 weeks
- (D) 400 weeks

<details><summary>Show answer</summary>

**(C)** 16 weeks

80/5 = 16.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q47.** *Tests for coverage.* How many tests are needed at least for 100% **branch** coverage of: if (a > 0) x = 1; if (b > 0) y = 1; ?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

One test with both conditions true and one with both false covers all four branches. Path coverage needs 4.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q48.** *COCOMO modes.* Match each mode with its project.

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

**Q49.** *Page number bits.* Logical addresses have 20 bits and a page has 2 KB. How many pages can a process have?

- (A) 256
- (B) 512
- (C) 2048
- (D) 1024

<details><summary>Show answer</summary>

**(B)** 512

2 KB = 2¹¹, so 11 bits are the offset. 20 − 11 = 9 bits: 2⁹ = 512 pages.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q50.** *Disk scheduling.* Which statements are true?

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

**Q51.** *Commands.* Match each UNIX command with its use.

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

**Q52.** *Real-time scheduling.* Two periodic tasks have (computation, period) = (25, 50) and (35, 80), with deadlines at the end of each period. On one preemptive processor

- (A) Rate monotonic meets all deadlines but EDF does not
- (B) EDF meets all deadlines but rate monotonic does not
- (C) Neither meets all deadlines
- (D) Both meet all deadlines

<details><summary>Show answer</summary>

**(B)** U = 0.5 + 0.4375 = 0.9375, which is at most 1, so EDF works. Under rate monotonic, task 2 gets only 25 + 5 = 30 of its 35 units before time 80.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q53.** *User threads.* Read the assertion and the reason, then choose.

- **Assertion A:** Switching between user-level threads is very quick.
- **Reason R:** The kernel is not involved in the switch.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

The library in the program does it alone. The price is that the kernel sees only one thread.

Topic: [Threads](../../paper-2/unit-05/04-threads.md)

</details>

**Q54.** *chmod.* What does chmod 640 file allow?

- (A) Owner reads, group writes, others run
- (B) Owner reads and writes, group reads, others nothing
- (C) Everyone reads and writes
- (D) Owner does all, group nothing

<details><summary>Show answer</summary>

**(B)** Owner reads and writes, group reads, others nothing

6 = rw, 4 = r, 0 = nothing.

Topic: [Linux and Windows](../../paper-2/unit-05/10-linux-and-windows.md)

</details>

**Q55.** *Rules of inference.* Match each name with its pattern.

| | List I | | List II |
|---|---|---|---|
| **A** | Modus ponens | **I** | ¬q, p → q, so ¬p |
| **B** | Modus tollens | **II** | p → q, q → r, so p → r |
| **C** | Disjunctive syllogism | **III** | p, p → q, so q |
| **D** | Hypothetical syllogism | **IV** | p ∨ q, ¬p, so q |

Options:

- (A) A-II, B-III, C-IV, D-I
- (B) A-II, B-I, C-IV, D-III
- (C) A-III, B-I, C-IV, D-II
- (D) A-I, B-IV, C-III, D-II

<details><summary>Show answer</summary>

**(C)** A-III, B-I, C-IV, D-II

Modus ponens goes forward through the arrow. Modus tollens goes backwards with "not".

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q56.** *A-star search.* Node P has g = 6, h = 5. Q has g = 9, h = 1. R has g = 4, h = 8. Which node does A\* open next?

- (A) R
- (B) P
- (C) P and Q together
- (D) Q

<details><summary>Show answer</summary>

**(D)** Q

f = g + h: P 11, Q 10, R 12. The smallest is Q.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q57.** *Planning words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Precondition | **I** | Must be true before the action |
| **B** | Add list | **II** | Becomes true by the action |
| **C** | Delete list | **III** | State that we want |
| **D** | Goal | **IV** | Is no longer true afterwards |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-I, B-II, C-IV, D-III
- (C) A-IV, B-II, C-III, D-I
- (D) A-II, B-III, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-I, B-II, C-IV, D-III

These are the parts of a STRIPS description.

Topic: [Planning](../../paper-2/unit-10/04-planning.md)

</details>

**Q58.** *Searches.* Match each search with the node it opens next.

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

**Q59.** *Certainty factors.* A rule has the certainty 0.8. Its condition is known with the certainty 0.5. How certain is the conclusion?

- (A) 0.80
- (B) 0.50
- (C) 0.90
- (D) 0.40

<details><summary>Show answer</summary>

**(D)** 0.40

The factor of the condition is multiplied by the factor of the rule: 0.5 × 0.8.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q60.** *Simplify.* ¬(p → q) ∨ (p ∧ q) is equivalent to

- (A) p
- (B) p ∨ q
- (C) q
- (D) p → q

<details><summary>Show answer</summary>

**(A)** p

¬(p → q) is p ∧ ¬q. Together with p ∧ q this gives p ∧ (¬q ∨ q) = p.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q61.** *Automata and languages.* Match each machine with its language family.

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

**Q62.** *Same power.* Which changes give a Turing machine **more** power than the standard one?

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

**Q63.** *Linear bounded automaton.* Read the assertion and the reason, then choose.

- **Assertion A:** No linear bounded automaton accepts {aⁿbⁿcⁿ ∣ n ≥ 1}.
- **Reason R:** A linear bounded automaton may use only as much tape as the input needs.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

It can cross off one a, one b and one c in each round on the same cells, so it does accept the language.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q64.** *Overflow.* Which 4-bit two's complement sum overflows?

- (A) 0101 + 1100
- (B) 0101 + 0100
- (C) 1111 + 1110
- (D) 0011 + 0010

<details><summary>Show answer</summary>

**(B)** 0101 + 0100

5 + 4 = 9 is larger than 7. The others are 5 − 4 = 1, −1 − 2 = −3 and 3 + 2 = 5.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q65.** *Gray code.* What is the Gray code of binary 1101?

- (A) 0100
- (B) 1011
- (C) 1001
- (D) 1110

<details><summary>Show answer</summary>

**(B)** 1011

Keep the first bit, then XOR neighbours: 1, 1⊕1 = 0, 1⊕0 = 1, 0⊕1 = 1.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q66.** *System call.* Put the steps in order.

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

**Q67.** *Euclid.* What is the greatest common divisor of 252 and 198?

- (A) 36
- (B) 6
- (C) 9
- (D) 18

<details><summary>Show answer</summary>

**(D)** 18

252 = 198 + 54, 198 = 3 × 54 + 36, 54 = 36 + 18, 36 = 2 × 18.

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

</details>

**Q68.** *Methods.* Match each problem with its usual method.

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

**Q69.** *Critical path.* A (3 days) comes first. B (5) and C (2) follow A. D (4) follows B and C. How long does the project take, and what is the slack of C?

- (A) 12 days, 3 days
- (B) 12 days, 2 days
- (C) 9 days, 3 days
- (D) 14 days, 0 days

<details><summary>Show answer</summary>

**(A)** 12 days, 3 days

A–B–D takes 3 + 5 + 4 = 12. C needs 2 days in a gap of 5.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q70.** *Graph method.* Maximise 5x + 4y with x + y ≤ 6, 2x + y ≤ 8 and x, y ≥ 0. What is the largest value?

- (A) 20
- (B) 30
- (C) 24
- (D) 26

<details><summary>Show answer</summary>

**(D)** 26

Corners: (0, 6) 24, (4, 0) 20, (2, 4) 26.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q71.** *Fuzzy implication.* With the Lukasiewicz implication, a = 0.8 and b = 0.5 give a → b equal to

- (A) 0.7
- (B) 0.4
- (C) 0.5
- (D) 1.0

<details><summary>Show answer</summary>

**(A)** min(1, 1 − a + b) = min(1, 0.7) = 0.7. Mamdani's min would give 0.5.

Topic: [Fuzzy sets](../../paper-2/unit-10/07-fuzzy-sets.md)

</details>

**Q72.** *Net input.* Inputs 2, −1, 3; weights 0.5, 1, 0.2; bias 0.4. What is the net input?

- (A) 0.6
- (B) 1.0
- (C) 1.4
- (D) 3.0

<details><summary>Show answer</summary>

**(B)** 1.0

1.0 − 1.0 + 0.6 + 0.4 = 1.0.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q73.** *Networks.* Match each network with its idea.

| | List I | | List II |
|---|---|---|---|
| **A** | Self-organising map | **I** | Learns by backpropagation |
| **B** | Hopfield | **II** | Similar inputs light up neighbouring units |
| **C** | Multi-layer perceptron | **III** | Small filters slide over a picture |
| **D** | Convolutional | **IV** | Fully joined, recalls stored patterns |

Options:

- (A) A-II, B-IV, C-I, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-II, B-I, C-IV, D-III
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(A)** A-II, B-IV, C-I, D-III

The self-organising map learns without labels.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q74.** *Pipe.* What does the command line ls ∣ wc -l give?

- (A) The longest file name
- (B) The size of the folder in bytes
- (C) The number of entries in the folder
- (D) The number of words in all files

<details><summary>Show answer</summary>

**(C)** The number of entries in the folder

ls writes one name on each line, and wc -l counts lines.

Topic: [Linux and Windows](../../paper-2/unit-05/10-linux-and-windows.md)

</details>

**Q75.** *Linux.* Which are true?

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
