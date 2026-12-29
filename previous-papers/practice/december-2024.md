# December 2024: practice paper

[2024 past papers](../2024.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2024 paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Models by key phrase.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | RAD | **I** | Several teams, very short cycle, ready parts |
| **B** | Incremental | **II** | Every design step has a matching test step |
| **C** | V-model | **III** | The core product is delivered first |
| **D** | Extreme programming | **IV** | Two people at one computer, tests first |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-II, B-III, C-IV, D-I
- (C) A-I, B-III, C-II, D-IV
- (D) A-III, B-IV, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-III, C-II, D-IV

Pair programming and test-first work are practices of extreme programming.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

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

**Q3.** *Hamming distance.* A code has smallest distance 7. How many wrong bits can it always correct?

- (A) 3
- (B) 6
- (C) 7
- (D) 4

<details><summary>Show answer</summary>

**(A)** 3

Correcting t errors needs distance 2t + 1. 2 × 3 + 1 = 7.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q4.** *Cellular topology.* A cellular system has 480 channels and uses a cluster with i = 2 and j = 2. The number of channels per cell is

- (A) 40
- (B) 120
- (C) 80
- (D) 60

<details><summary>Show answer</summary>

**(A)** N = i² + ij + j² = 4 + 4 + 4 = 12, and 480/12 = 40.

Topic: [Mobile technology](../../paper-2/unit-09/07-mobile-technology.md)

</details>

**Q5.** *sizeof.* On a machine where int has 4 bytes, what does this program print?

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

**Q6.** *Finding needs.* Match each technique with its strength.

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

**Q7.** *Methods.* Match each problem with its usual method.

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

**Q8.** *Risk exposure.* A project planned to reuse 40 components, but only 75% may be usable. Each missing one needs 100 LOC at ₹15 per LOC. If the probability of this risk is 0.6, the risk exposure is

- (A) ₹27,000
- (B) ₹15,000
- (C) ₹36,000
- (D) ₹9,000

<details><summary>Show answer</summary>

**(D)** 10 components must be written: 10 × 100 × 15 = ₹15,000. Exposure = 0.6 × 15,000 = ₹9,000.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q9.** *Array processor.* An SIMD array processor has

- (A) Many control units and one processing element
- (B) One control unit and many processing elements
- (C) One control unit and one processing element with a pipeline only
- (D) Many independent processors that run different programs

<details><summary>Show answer</summary>

**(B)** A single instruction is broadcast to all processing elements, and each works on its own data.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q10.** *Design phases.* Put the phases of database design in order.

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

**Q11.** *Attributes.* Match each kind of attribute with an example.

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

**Q12.** *Mapping.* Match each way of placing blocks with its fact.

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

**Q13.** *Brooks's law.* Adding people to a late project makes it later, because

- **A.** new people must be trained
- **B.** more people need more talking to each other
- **C.** new people always work more slowly for ever
- **D.** work cannot always be split

Options:

- (A) B, C and D only
- (B) A, B and D only
- (C) A and B only
- (D) A only

<details><summary>Show answer</summary>

**(B)** A, B and D only

With n people there are n(n − 1)/2 possible links.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q14.** *Models.* How many of the 16 rows make (p ∨ q) ∧ (r ∨ s) true?

- (A) 7
- (B) 9
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(B)** 9

Each bracket is true in 3 of 4 cases: 3 × 3 = 9.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q15.** *Kinds of learning.* Match.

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

**Q16.** *Changing the signal.* Match each word with its change.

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

**Q17.** *CDMA.* Chip codes are A (1, 1, 1, 1), B (1, −1, 1, −1) and C (1, 1, −1, −1). The channel carries (1, 3, −1, 1). A 0 bit is sent as −1. Station B sent

- (A) 1
- (B) Nothing
- (C) 0
- (D) It cannot be decided

<details><summary>Show answer</summary>

**(C)** Multiply by B's code: 1 − 3 − 1 − 1 = −4, and −4/4 = −1, which is a 0 bit.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q18.** *Speed.* Order these from quickest to slowest.

- **A.** Magnetic disk
- **B.** L1 cache
- **C.** Main memory
- **D.** Register

Options:

- (A) D, B, C, A
- (B) C, D, B, A
- (C) A, B, C, D
- (D) C, B, D, A

<details><summary>Show answer</summary>

**(A)** D, B, C, A

The quicker a memory is, the smaller and dearer it is.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q19.** *Machines.* Match each idea with its fact.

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

**Q20.** *Decoder size.* How many 3-to-8 decoders are needed to build a 6-to-64 decoder out of 3-to-8 decoders only?

- (A) 16
- (B) 9
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(B)** 9

8 for the outputs and 1 to choose among them.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

</details>

**Q21.** *Order matters.* The point (1, 0) is first moved by (2, 0) and then turned by 90° anticlockwise about the origin. Where is it?

- (A) (3, 0)
- (B) (−3, 0)
- (C) (2, 1)
- (D) (0, 3)

<details><summary>Show answer</summary>

**(D)** (0, 3)

After the move it is at (3, 0). The turn gives (0, 3). In the other order it would be (2, 1).

Topic: [2-D geometry and viewing](../../paper-2/unit-03/08-2-d-geometry-and-viewing.md)

</details>

**Q22.** *Events.* Which statements are true?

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

**Q23.** *Reverse DNS.* Which DNS record maps an IP address to a name?

- (A) PTR
- (B) CNAME
- (C) A
- (D) MX

<details><summary>Show answer</summary>

**(A)** A maps a name to an IPv4 address, MX gives the mail server and CNAME gives an alias.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q24.** *Hazards.* Match each hazard with its cause.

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

**Q25.** *Problems.* Match each problem with its picture.

| | List I | | List II |
|---|---|---|---|
| **A** | Dirty read | **I** | The same row changes between two reads |
| **B** | Lost update | **II** | Two writers, and one result vanishes |
| **C** | Unrepeatable read | **III** | Reading a value that is later taken back |
| **D** | Phantom | **IV** | New rows appear between two reads |

Options:

- (A) A-III, B-II, C-I, D-IV
- (B) A-III, B-I, C-IV, D-II
- (C) A-II, B-I, C-III, D-IV
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(A)** A-III, B-II, C-I, D-IV

Higher isolation levels remove these problems one by one.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q26.** *Vertex cover.* A graph has 12 vertices and its largest independent set has 7. How large is its smallest vertex cover?

- (A) 6
- (B) 5
- (C) 7
- (D) 12

<details><summary>Show answer</summary>

**(B)** 5

The rest of an independent set is a vertex cover: 12 − 7.

Topic: [Complexity theory](../../paper-2/unit-07/08-complexity-theory.md)

</details>

**Q27.** *Disk scheduling.* Which statements are true?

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

**Q28.** *Regression and others.* Which statements are true?

- **A.** Regression testing repeats old tests after a change
- **B.** Beta testing is done at the developer's place
- **C.** A stub stands in for a module that is called
- **D.** A driver calls the module under test

Options:

- (A) C and D only
- (B) A, C and D only
- (C) A, B and D only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(B)** A, C and D only

Alpha testing is at the developer's place; beta testing is at the user's place.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q29.** *Multiple access.* Match each method with its idea.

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

**Q30.** *Nodes from height.* The height of a tree with only a root is 0. What is the largest number of nodes in a binary tree of height 4?

- (A) 16
- (B) 15
- (C) 32
- (D) 31

<details><summary>Show answer</summary>

**(D)** 31

1 + 2 + 4 + 8 + 16 = 2⁵ − 1 = 31.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q31.** *Peephole.* Which can a peephole optimiser do?

- **A.** Remove a load directly after a store of the same value
- **B.** Remove a jump to the next line
- **C.** Move code between far-away functions
- **D.** Drop x = x + 0

Options:

- (A) A, C and D only
- (B) B and D only
- (C) A, B and D only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(C)** A, B and D only

It looks only at a small window of neighbouring instructions.

Topic: [Code generation and optimization](../../paper-2/unit-08/09-code-generation-and-optimization.md)

</details>

**Q32.** *Selective repeat window.* Sequence numbers have 4 bits. What is the largest sender window in selective repeat?

- (A) 16
- (B) 15
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(C)** 8

Selective repeat allows half of the numbers: 2⁴/2 = 8. Go-back-N would allow 15.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q33.** *Row-major address.* int A[20][30] starts at address 500 and an int has 4 bytes. Where is A[3][5] in row-major order?

- (A) 952
- (B) 760
- (C) 880
- (D) 595

<details><summary>Show answer</summary>

**(C)** 880

500 + 4 × (3 × 30 + 5) = 500 + 380.

Topic: [Arrays, stacks, queues, linked lists](../../paper-2/unit-07/01-arrays-stacks-queues-linked-lists.md)

</details>

**Q34.** *Steps of normalising.* Put the normal forms in order, from weakest to strongest.

- **A.** BCNF
- **B.** 1NF
- **C.** 3NF
- **D.** 2NF

Options:

- (A) B, D, C, A
- (B) D, A, C, B
- (C) B, A, D, C
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(A)** B, D, C, A

BCNF is a stricter 3NF. Then come 4NF and 5NF.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q35.** *Languages.* Match each language with its job.

| | List I | | List II |
|---|---|---|---|
| **A** | DDL | **I** | Describes the storage |
| **B** | DML | **II** | Defines tables |
| **C** | DCL | **III** | Gives and takes rights |
| **D** | SDL | **IV** | Changes and reads rows |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-II, B-IV, C-III, D-I
- (C) A-II, B-III, C-I, D-IV
- (D) A-II, B-III, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-II, B-IV, C-III, D-I

SQL covers most of these jobs in one language.

Topic: [Database concepts and architecture](../../paper-2/unit-04/01-database-concepts-and-architecture.md)

</details>

**Q36.** *Activation tree.* At any moment, the activation records on the run-time stack correspond to

- (A) A path from the root of the activation tree
- (B) All the leaves of the activation tree
- (C) All the children of the root
- (D) The whole activation tree

<details><summary>Show answer</summary>

**(A)** They are the calls that have begun and not finished: the current call and its ancestors.

Topic: [Run-time system and intermediate code](../../paper-2/unit-08/08-run-time-system-and-intermediate-code.md)

</details>

**Q37.** *One move.* Put one step of a Turing machine in order.

- **A.** Write the new symbol
- **B.** Move the head and take the new state
- **C.** Read the symbol under the head
- **D.** Look up the rule for state and symbol

Options:

- (A) C, D, A, B
- (B) D, A, C, B
- (C) B, C, A, D
- (D) D, B, A, C

<details><summary>Show answer</summary>

**(A)** C, D, A, B

The rule δ(q, a) = (p, b, R) holds all of this in one line.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q38.** *Fetch and execute.* Put the steps in order.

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

**Q39.** *Choosing a model.* Needs are clear and will not change, and the customer wants strict stages with documents. Which model fits best?

- (A) Extreme programming
- (B) Prototype
- (C) Spiral
- (D) Waterfall

<details><summary>Show answer</summary>

**(D)** Waterfall

Waterfall works when needs are fixed at the start.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q40.** *Automorphism.* How many automorphisms does a cyclic group of order 12 have?

- (A) 2
- (B) 4
- (C) 12
- (D) 6

<details><summary>Show answer</summary>

**(B)** An automorphism sends a generator to a generator, so the number is φ(12) = 4 (generators 1, 5, 7, 11).

Topic: [Group theory](../../paper-2/unit-01/05-group-theory.md)

</details>

**Q41.** *RAID 5 space.* Five disks of 2 TB form RAID 5. How much data can be stored?

- (A) 6 TB
- (B) 10 TB
- (C) 5 TB
- (D) 8 TB

<details><summary>Show answer</summary>

**(D)** 8 TB

One disk's worth of space goes to parity: 4 × 2 = 8 TB.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q42.** *Counting weights.* Layers have 5, 4 and 2 neurons, all fully connected, and each non-input neuron has a bias. How many values are learned?

- (A) 11
- (B) 28
- (C) 40
- (D) 34

<details><summary>Show answer</summary>

**(D)** 34

5 × 4 + 4 × 2 = 28 weights and 4 + 2 = 6 biases.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q43.** *Quadruple.* Which quadruples belong to a = b + c × d?

- (A) (×, c, d, t1), (+, b, t1, t2), (=, t2, –, a)
- (B) (=, a, b, t1), (+, t1, c, t2), (×, t2, d, a)
- (C) (×, c, d, a), (+, a, b, a), (=, a, –, a)
- (D) (+, b, c, t1), (×, t1, d, t2), (=, t2, –, a)

<details><summary>Show answer</summary>

**(A)** (×, c, d, t1), (+, b, t1, t2), (=, t2, –, a)

Multiplication comes first. Its result gets the name t1.

Topic: [Run-time system and intermediate code](../../paper-2/unit-08/08-run-time-system-and-intermediate-code.md)

</details>

**Q44.** *Joint table.* P(cold and cough) = 0.06, P(cold, no cough) = 0.02, P(no cold, cough) = 0.09. What is P(cold given cough)?

- (A) 0.75
- (B) 0.06
- (C) 0.40
- (D) 0.15

<details><summary>Show answer</summary>

**(C)** 0.40

P(cough) = 0.06 + 0.09 = 0.15 and 0.06/0.15 = 0.4.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q45.** *Reasoning.* Match each kind with its direction.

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

**Q46.** *Structures.* Match each method with its helper.

| | List I | | List II |
|---|---|---|---|
| **A** | Breadth-first search | **I** | Queue |
| **B** | Depth-first search | **II** | Disjoint sets (union-find) |
| **C** | Kruskal | **III** | Priority queue |
| **D** | Dijkstra | **IV** | Stack |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-I, C-II, D-III
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(D)** A-I, B-IV, C-II, D-III

The helper decides which node or edge comes next.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q47.** *Address translation.* Pages have 1000 bytes. Page 3 is in frame 7. Where is logical address 3250?

- (A) 10250
- (B) 3725
- (C) 7250
- (D) 7325

<details><summary>Show answer</summary>

**(C)** 7250

3250 is page 3, offset 250. Frame 7 starts at 7000.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q48.** *SRS.* "The system shall be fast." What is wrong with this requirement?

- (A) It is functional
- (B) It cannot be tested
- (C) It is too long
- (D) It names a user

<details><summary>Show answer</summary>

**(B)** It cannot be tested

"95% of answers within one second" could be tested.

Topic: [Requirements](../../paper-2/unit-06/02-requirements.md)

</details>

**Q49.** *Clauses.* Which of these are Horn clauses?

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

**Q50.** *Macro.* What does this program print?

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

**Q51.** *Display words.* Match each word with its meaning.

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

**Q52.** *Firewall.* By which of these can a packet-filtering firewall decide?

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

**Q53.** *Declarations.* Match each declaration with its meaning.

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

**Q54.** *k-nearest neighbour.* The neighbours of a new point, from nearest to farthest, have classes A, B, B, A, A. The classes given by k = 3 and k = 5 are

- (A) A and B
- (B) B and A
- (C) A and A
- (D) B and B

<details><summary>Show answer</summary>

**(B)** For k = 3 the votes are A, B, B. For k = 5 there are three A and two B.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q55.** *Not equal to all.* Prices in shop S: 40, 55, 70. Which prices satisfy price > ALL (prices in S)?

- (A) Those above 40
- (B) None, because ALL needs equality
- (C) Those above 55
- (D) Only those above 70

<details><summary>Show answer</summary>

**(D)** Only those above 70

Larger than all means larger than the largest. > ANY would mean above 40.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q56.** *Grammar types.* Match each type with the shape of its rules.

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

**Q57.** *Use cases.* The use case "Apply coupon" is used only sometimes during "Pay bill". The relation is

- (A) Pay bill includes Apply coupon
- (B) Apply coupon generalises Pay bill
- (C) Apply coupon extends Pay bill
- (D) Pay bill extends Apply coupon

<details><summary>Show answer</summary>

**(C)** `extend` is for optional behaviour, and the arrow goes from the optional case to the base case. `include` is for a part that is always used.

Topic: [Requirements](../../paper-2/unit-06/02-requirements.md)

</details>

**Q58.** *Handshaking.* A simple graph has the degrees 4, 3, 3, 2, 2, 2. How many edges has it?

- (A) 6
- (B) 8
- (C) 16
- (D) 9

<details><summary>Show answer</summary>

**(B)** 8

The sum 16 counts each edge twice.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q59.** *De Morgan.* (A + B′)′ is equal to

- (A) A′ + B
- (B) A′B
- (C) A′B′
- (D) AB′

<details><summary>Show answer</summary>

**(B)** A′B

Break the bar, change + into ·, and each letter changes: A′ · B.

Topic: [Logic gates and Boolean algebra](../../paper-2/unit-02/01-logic-gates-and-boolean-algebra.md)

</details>

**Q60.** *Registers.* Match each register with its content.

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

**Q61.** *Vs of big data.* Match each V with its meaning.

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

**Q62.** *Graph method.* Maximise 5x + 4y with x + y ≤ 6, 2x + y ≤ 8 and x, y ≥ 0. What is the largest value?

- (A) 20
- (B) 30
- (C) 24
- (D) 26

<details><summary>Show answer</summary>

**(D)** 26

Corners: (0, 6) 24, (4, 0) 20, (2, 4) 26.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q63.** *Dynamic programming.* When does dynamic programming fit?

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

**Q64.** *Reference.* What does this program print?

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

**Q65.** *Outer join.* Table X has keys 1, 2, 3, 4. Table Y has keys 3, 4, 5. How many rows has the full outer join on the key?

- (A) 2
- (B) 12
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

Two keys match (3, 4). Add the lonely rows 1, 2 from X and 5 from Y: 2 + 2 + 1 = 5.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q66.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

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

**Q67.** *Rebuild from two orders.* Inorder is D B E A C F and preorder is A B D E C F. What is postorder?

- (A) D E B C F A
- (B) E D B F C A
- (C) D E B F C A
- (D) D B E F C A

<details><summary>Show answer</summary>

**(C)** D E B F C A

A is the root. Left part D B E has root B. Right part C F has root C with F on its right. Postorder: D E B, F C, A.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q68.** *Service level agreement.* An SLA promises 99.95% uptime. The downtime allowed in a 30-day month is

- (A) 21.6 minutes
- (B) 4.32 minutes
- (C) 216 minutes
- (D) 43.2 minutes

<details><summary>Show answer</summary>

**(A)** 30 days = 43,200 minutes, and 0.05% of this is 21.6 minutes.

Topic: [Cloud and Internet of Things](../../paper-2/unit-09/08-cloud-and-internet-of-things.md)

</details>

**Q69.** *Planar limit.* What is the largest number of edges of a simple planar graph with 7 vertices?

- (A) 12
- (B) 21
- (C) 14
- (D) 15

<details><summary>Show answer</summary>

**(D)** 15

3V − 6 = 15.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q70.** *Switching.* Which statements are true?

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

**Q71.** *Running times.* Match each method with its time for V nodes and E edges.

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

**Q72.** *Master theorem.* T(n) = 8T(n/2) + n². The solution is

- (A) Θ(n² log n)
- (B) Θ(n⁸)
- (C) Θ(n²)
- (D) Θ(n³)

<details><summary>Show answer</summary>

**(D)** Θ(n³)

n to the power log₂ 8 is n³, which is larger than n².

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q73.** *Partial-order planning.* An action threatens a causal link. The planner removes the threat by

- (A) Placing the action before or after the link
- (B) Making every action run at the same time
- (C) Deleting the goal
- (D) Adding a second goal state

<details><summary>Show answer</summary>

**(A)** Placing it before is demotion and placing it after is promotion.

Topic: [Planning](../../paper-2/unit-10/04-planning.md)

</details>

**Q74.** *Lexer.* Read the assertion and the reason, then choose.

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

**Q75.** *Agents.* Match each kind of agent with its way of deciding.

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

**Q76.** *Priority interrupt.* In a daisy-chain priority interrupt, the highest priority belongs to the device

- (A) Nearest to the CPU on the acknowledge line
- (B) That asked for service first
- (C) With the fastest data rate
- (D) Farthest from the CPU on the acknowledge line

<details><summary>Show answer</summary>

**(A)** The acknowledge signal passes from device to device. The first one with a pending request stops it.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q77.** *Real-time scheduling.* Two periodic tasks have (computation, period) = (25, 50) and (35, 80), with deadlines at the end of each period. On one preemptive processor

- (A) Rate monotonic meets all deadlines but EDF does not
- (B) EDF meets all deadlines but rate monotonic does not
- (C) Neither meets all deadlines
- (D) Both meet all deadlines

<details><summary>Show answer</summary>

**(B)** U = 0.5 + 0.4375 = 0.9375, which is at most 1, so EDF works. Under rate monotonic, task 2 gets only 25 + 5 = 30 of its 35 units before time 80.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q78.** *Highest normal form.* R(A, B, C) with key AB and also C → B. In which normal form is R at most?

- (A) BCNF
- (B) 3NF
- (C) 1NF
- (D) 2NF

<details><summary>Show answer</summary>

**(B)** 3NF

C is not a superkey, so BCNF fails. But B is part of a key (prime), so 3NF holds.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q79.** *Dual.* What is the dual of x · (y + 1)?

- (A) x + (y · 0)
- (B) x′ + (y′ · 0)
- (C) x + (y + 1)
- (D) x · (y · 0)

<details><summary>Show answer</summary>

**(A)** x + (y · 0)

Change · and +, and change 0 and 1. The letters stay as they are.

Topic: [Boolean algebra](../../paper-2/unit-01/07-boolean-algebra.md)

</details>

**Q80.** *Frame buffer.* How much memory does a screen of 1024 × 1024 pixels with 256 colours need?

- (A) 8 MB
- (B) 1 MB
- (C) 3 MB
- (D) 256 KB

<details><summary>Show answer</summary>

**(B)** 1 MB

256 colours need 8 bits = 1 byte. 1024 × 1024 bytes = 1 MB.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q81.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 14
- (B) 5
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(A)** 14

C(8, 4)/5 = 70/5 = 14.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q82.** *Division algorithm.* In non-restoring division, when the partial remainder becomes negative, the next step

- (A) Shifts and subtracts the divisor
- (B) Adds the divisor back, then shifts and subtracts
- (C) Shifts and adds the divisor
- (D) Stops with an overflow

<details><summary>Show answer</summary>

**(C)** Restoring and then shifting and subtracting gives 2(R + D) − D = 2R + D. So a shift followed by one addition has the same effect.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q83.** *Flags.* Match each status flag with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Z | **I** | The result does not fit in two's complement |
| **B** | S | **II** | The result is negative |
| **C** | C | **III** | A carry left the highest bit |
| **D** | V | **IV** | The result is 0 |

Options:

- (A) A-III, B-IV, C-II, D-I
- (B) A-IV, B-II, C-III, D-I
- (C) A-IV, B-I, C-II, D-III
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

Conditional jumps test these flags.

Topic: [Central processing unit](../../paper-2/unit-02/08-central-processing-unit.md)

</details>

**Q84.** *Stored program.* Read the assertion and the reason, then choose.

- **Assertion A:** Instructions and data can lie in the same memory.
- **Reason R:** Both are stored as binary words.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

This is the idea of the stored-program (von Neumann) computer.

Topic: [Basic computer organization](../../paper-2/unit-02/06-basic-computer-organization.md)

</details>

**Q85.** *XOR.* Why can one perceptron not learn XOR?

- (A) The learning rate is too small
- (B) XOR needs negative inputs
- (C) No single straight line separates the two classes
- (D) XOR has too many inputs

<details><summary>Show answer</summary>

**(C)** No single straight line separates the two classes

(0,1) and (1,0) are on one side, (0,0) and (1,1) on the other. One hidden layer solves it.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q86.** *Partition.* Quick sort takes the **last** item as pivot. Which list is a bad case?

- (A) A list whose last item is the middle value
- (B) A list of two items
- (C) An already sorted list
- (D) A list in random order

<details><summary>Show answer</summary>

**(C)** An already sorted list

Each step then splits off only one item.

Topic: [Searching and sorting](../../paper-2/unit-07/05-searching-and-sorting.md)

</details>

**Q87.** *CMM levels.* Match each level with its key phrase.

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

**Q88.** *Protocol and transport.* Match each protocol with its usual transport and port.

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

**Q89.** *Divisor order.* In the set {2, 3, 4, 6, 12} ordered by "divides", which items are minimal?

- (A) 12
- (B) 2 and 3
- (C) 1
- (D) 2 only

<details><summary>Show answer</summary>

**(B)** 2 and 3

Nothing else in the set divides 2 or 3. There are two minimal items, so there is no least item. 12 is the greatest.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q90.** *MVC.* Read the assertion and the reason, then choose.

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

**Q91.** *Expression to small DFA.* Put the usual steps from a regular expression to a smallest DFA in order.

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

**Q92.** *Linear grammars.* The grammar S → aA, A → Sb \| b generates

- (A) a⁺b⁺, which is regular
- (B) {aⁿbⁿ : n ≥ 1}, which is not regular
- (C) {aⁿbⁿ : n ≥ 0}, which is not regular
- (D) {aⁿbⁿ : n ≥ 1}, which is regular

<details><summary>Show answer</summary>

**(B)** S gives aSb or ab. Mixing right-linear and left-linear rules can leave the class of regular languages.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q93.** *Third from the end.* The smallest DFA for words over {a, b} whose third letter from the end is a has how many states?

- (A) 8
- (B) 3
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(A)** 8

The DFA must remember the last 3 letters: 2³ = 8 cases. An NFA needs only 4 states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q94.** *Counting states.* What is the smallest number of states of a complete DFA over {0, 1} for binary words whose number of 1s divides by 5?

- (A) 32
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 5

Only the remainder of the count of 1s matters: 0, 1, 2, 3 or 4. That is five states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q95.** *Finite languages.* Read the assertion and the reason, then choose.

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

**Q96.** *Priority inversion.* A low-priority task holds a lock needed by a high-priority task and is kept from running by medium-priority tasks. The usual remedy is

- (A) A larger time quantum
- (B) Load balancing
- (C) Aging of the medium-priority tasks
- (D) Priority inheritance

<details><summary>Show answer</summary>

**(D)** The lock holder temporarily takes the priority of the waiting task, finishes its critical section and releases the lock.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q97.** *Goals.* What should a scheduler make **small**?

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

**Q98.** *Processor affinity.* A scheduler tries to keep a process on the same CPU mainly to

- (A) Prevent deadlock
- (B) Balance the load among CPUs
- (C) Reuse data already in that CPU's cache
- (D) Reduce the size of the page table

<details><summary>Show answer</summary>

**(C)** Moving a process makes its old cache contents useless. Load balancing is the opposite pressure.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q99.** *Methods.* Match each method with its typical problem.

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

**Q100.** *Next burst.* The last guess was 10 ms and the last burst 6 ms. With α = 0.5, what is the next guess?

- (A) 16 ms
- (B) 10 ms
- (C) 8 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 8 ms

0.5 × 6 + 0.5 × 10 = 8.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>
