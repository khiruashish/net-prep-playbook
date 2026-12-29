# September 2022: practice paper

[2022 past papers](../2022.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real September 2022 paper, so you can practise the same mix.

**Questions:** 98 | **Marks:** 196 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Conceptual dependency.* In conceptual dependency theory, "Ravi gave Meera a book" is represented mainly by the primitive act

- (A) ATRANS
- (B) PTRANS
- (C) MTRANS
- (D) INGEST

<details><summary>Show answer</summary>

**(A)** ATRANS is transfer of possession. PTRANS is change of place, MTRANS is transfer of information and INGEST is taking into the body.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q2.** *Bayes.* 30% of e-mails are spam. A word occurs in 40% of the spam and in 10% of the other mails. A mail has this word. What is the chance that it is spam?

- (A) 12/19
- (B) 2/5
- (C) 4/5
- (D) 3/10

<details><summary>Show answer</summary>

**(A)** 12/19

0.12/(0.12 + 0.07) = 12/19 ≈ 0.63.

Topic: [Probability](../../paper-2/unit-01/04-probability.md)

</details>

**Q3.** *Speed.* Order these from quickest to slowest.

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

**Q4.** *Connections.* Match each network with its property.

| | List I | | List II |
|---|---|---|---|
| **A** | Shared bus | **I** | Small switches in several steps |
| **B** | Crossbar | **II** | Any free pair can talk, but it is costly |
| **C** | Hypercube | **III** | 2ⁿ nodes with n neighbours each |
| **D** | Multistage network | **IV** | Cheap, but only one transfer at a time |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-IV, B-II, C-III, D-I
- (C) A-IV, B-II, C-I, D-III
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(B)** A-IV, B-II, C-III, D-I

The Omega network is a multistage network.

Topic: [Multiprocessors](../../paper-2/unit-02/12-multiprocessors.md)

</details>

**Q5.** *Codes.* Match each code for the digit 7.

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

**Q6.** *Gates.* Match each gate with its rule.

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

**Q7.** *Circuits.* Match each circuit with its job.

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

**Q8.** *RAID 5 space.* Five disks of 2 TB form RAID 5. How much data can be stored?

- (A) 6 TB
- (B) 10 TB
- (C) 5 TB
- (D) 8 TB

<details><summary>Show answer</summary>

**(D)** 8 TB

One disk's worth of space goes to parity: 4 × 2 = 8 TB.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q9.** *Set-associative.* A 4-way cache has 256 blocks of 16 bytes. Addresses have 24 bits. How many tag bits are there?

- (A) 16
- (B) 14
- (C) 12
- (D) 10

<details><summary>Show answer</summary>

**(B)** 14

256/4 = 64 sets: 6 bits. Offset: 4 bits. 24 − 6 − 4 = 14.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q10.** *Dual simplex.* In the dual simplex method, which choice is made first at each step?

- (A) The entering variable, from the largest right side
- (B) An artificial variable to be removed
- (C) The leaving variable, from the most negative right side
- (D) The entering variable, from the smallest ratio of right sides

<details><summary>Show answer</summary>

**(C)** Dual simplex starts from an infeasible table that already meets the optimality test. The leaving row is chosen first and the entering column by a ratio test.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q11.** *Contrapositive.* What is the contrapositive of "If it rains, the match stops"?

- (A) If the match stops, it rains
- (B) It rains and the match does not stop
- (C) If it does not rain, the match does not stop
- (D) If the match does not stop, it does not rain

<details><summary>Show answer</summary>

**(D)** If the match does not stop, it does not rain

Turn p → q round and put "not" on both sides: ¬q → ¬p. It always has the same truth value as the sentence itself.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q12.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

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

**Q13.** *CNF steps.* A grammar is in Chomsky normal form. How many rule steps make a word of length 6?

- (A) 5
- (B) 12
- (C) 11
- (D) 6

<details><summary>Show answer</summary>

**(C)** 11

n − 1 = 5 steps make the variables and n = 6 steps make the letters: 2n − 1 = 11.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q14.** *Regular expression.* Which expression describes all words over {a, b} that contain **no** two a's side by side?

- (A) (a + b)\*bb(a + b)\*
- (B) (ab + ba)\*
- (C) (b + ab)\*
- (D) (b + ab)\*(a + ε)

<details><summary>Show answer</summary>

**(D)** (b + ab)\*(a + ε)

Every a must be followed by b, except perhaps the last one. (b + ab)\* alone misses words that end in a, such as "a".

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q15.** *Third from the end.* The smallest DFA for words over {a, b} whose third letter from the end is a has how many states?

- (A) 8
- (B) 3
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(A)** 8

The DFA must remember the last 3 letters: 2³ = 8 cases. An NFA needs only 4 states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q16.** *Automata and languages.* Match each machine with its language family.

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

**Q17.** *Bezier surface.* A Bezier surface patch uses a 4 × 5 grid of control points. Its degrees in the two directions are

- (A) 4 and 5
- (B) 2 and 3
- (C) 3 and 4
- (D) 5 and 6

<details><summary>Show answer</summary>

**(C)** A direction with n + 1 control points gives degree n.

Topic: [3-D graphics](../../paper-2/unit-03/09-3-d-graphics.md)

</details>

**Q18.** *Diffie-Hellman.* p = 13, g = 2. Asha's secret is 3 and Bala's secret is 5. What is their common key?

- (A) 2
- (B) 6
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(C)** 8

Asha sends 2³ mod 13 = 8. Bala works out 8⁵ mod 13 = 8. The other way: 2⁵ mod 13 = 6 and 6³ mod 13 = 8.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q19.** *sizeof.* On a machine where int has 4 bytes, what does this program print?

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

**Q20.** *Pointers.* Which operations are allowed on two pointers p and q into the same int array?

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

**Q21.** *XML.* Which rules must a well-formed XML document obey?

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

**Q22.** *Busy waiting.* Which statements are true?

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

**Q23.** *Linux.* Which are true?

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

**Q24.** *Matrices.* Match each change with its effect on (x, y).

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

**Q25.** *Models by key phrase.* Match.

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

**Q26.** *Finding needs.* Match each technique with its strength.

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

**Q27.** *Testing order.* Put these in the usual order.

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

**Q28.** *Levels.* Match each test with its aim.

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

**Q29.** *Functional?.* Which is a **functional** requirement?

- (A) The code follows a house style
- (B) The page opens within 2 seconds
- (C) The system is available 99.9% of the time
- (D) The user can cancel an order

<details><summary>Show answer</summary>

**(D)** The user can cancel an order

It says what the system does. The others say how well.

Topic: [Requirements](../../paper-2/unit-06/02-requirements.md)

</details>

**Q30.** *Availability.* A system runs 190 hours on average between failures and needs 10 hours for repair. What is its availability?

- (A) 95%
- (B) 90%
- (C) 99%
- (D) 5.3%

<details><summary>Show answer</summary>

**(A)** 95%

190/200 = 0.95.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q31.** *Algebra signs.* Match each operation with its result.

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

**Q32.** *Attributes.* Match each kind of attribute with an example.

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

**Q33.** *Division.* Took = {(s1, c1), (s1, c2), (s2, c1), (s3, c1), (s3, c2), (s3, c3)}. Need = {c1, c2}. What is Took ÷ Need?

- (A) {s1}
- (B) {s3}
- (C) {s1, s2, s3}
- (D) {s1, s3}

<details><summary>Show answer</summary>

**(D)** {s1, s3}

s1 has both c1 and c2. s3 has both and one more, which is fine. s2 misses c2.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q34.** *Foreign key.* Read the assertion and the reason, then choose.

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

**Q35.** *Outer join.* Table X has keys 1, 2, 3, 4. Table Y has keys 3, 4, 5. How many rows has the full outer join on the key?

- (A) 2
- (B) 12
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

Two keys match (3, 4). Add the lonely rows 1, 2 from X and 5 from Y: 2 + 2 + 1 = 5.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q36.** *Selective repeat window.* Sequence numbers have 4 bits. What is the largest sender window in selective repeat?

- (A) 16
- (B) 15
- (C) 8
- (D) 7

<details><summary>Show answer</summary>

**(C)** 8

Selective repeat allows half of the numbers: 2⁴/2 = 8. Go-back-N would allow 15.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q37.** *CDMA.* Chip codes are A (1, 1, 1, 1), B (1, −1, 1, −1) and C (1, 1, −1, −1). The channel carries (1, 3, −1, 1). A 0 bit is sent as −1. Station B sent

- (A) 1
- (B) Nothing
- (C) 0
- (D) It cannot be decided

<details><summary>Show answer</summary>

**(C)** Multiply by B's code: 1 − 3 − 1 − 1 = −4, and −4/4 = −1, which is a 0 bit.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q38.** *Utilisation.* A frame takes 2 ms to send and the one-way delay is 9 ms. ACK time is ignored. What is the efficiency of stop-and-wait?

- (A) 22%
- (B) 20%
- (C) 18%
- (D) 10%

<details><summary>Show answer</summary>

**(D)** 10%

One round lasts 2 + 2 × 9 = 20 ms and only 2 ms of it are used: 2/20 = 10%.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q39.** *CRC.* Data 1011, generator 1001. Which word is sent?

- (A) 1011001
- (B) 1011010
- (C) 1011011
- (D) 1011100

<details><summary>Show answer</summary>

**(B)** 1011010

Add 3 zeros: 1011000. Dividing by 1001 with XOR leaves 010, which replaces the zeros.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q40.** *CSMA/CD.* Put the actions of a station in order when a clash happens.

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

**Q41.** *LOC estimation.* The optimistic, most likely and pessimistic sizes of a module are 3000, 5000 and 13,000 LOC. The expected size is

- (A) 5000 LOC
- (B) 6000 LOC
- (C) 8000 LOC
- (D) 7000 LOC

<details><summary>Show answer</summary>

**(B)** (3000 + 4 × 5000 + 13,000)/6 = 36,000/6 = 6000.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q42.** *Activities.* Which framework activity comes first in the generic process model?

- (A) Planning
- (B) Communication
- (C) Construction
- (D) Modelling

<details><summary>Show answer</summary>

**(B)** Communication

The order is communication, planning, modelling, construction, deployment.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q43.** *ISO 9126.* Which is NOT one of the six main quality characteristics of ISO 9126?

- (A) Efficiency
- (B) Usability
- (C) Portability
- (D) Testability

<details><summary>Show answer</summary>

**(D)** The six are functionality, reliability, usability, efficiency, maintainability and portability. Testability is a sub-characteristic of maintainability.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q44.** *Best cohesion.* Which kind of cohesion is the best?

- (A) Temporal
- (B) Coincidental
- (C) Logical
- (D) Functional

<details><summary>Show answer</summary>

**(D)** Functional

All parts of the module work together on exactly one task.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q45.** *RSA coding.* With n = 55 and e = 3, the message 4 is coded as

- (A) 64
- (B) 12
- (C) 9
- (D) 14

<details><summary>Show answer</summary>

**(C)** 9

4³ = 64 and 64 mod 55 = 9.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q46.** *Protocol and transport.* Match each protocol with its usual transport and port.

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

**Q47.** *Multiple access.* Match each method with its idea.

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

**Q48.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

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

**Q49.** *From the user to the cable.* Order the OSI layers from top to bottom.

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

**Q50.** *Array processor.* An SIMD array processor has

- (A) Many control units and one processing element
- (B) One control unit and many processing elements
- (C) One control unit and one processing element with a pipeline only
- (D) Many independent processors that run different programs

<details><summary>Show answer</summary>

**(B)** A single instruction is broadcast to all processing elements, and each works on its own data.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q51.** *Reverse DNS.* Which DNS record maps an IP address to a name?

- (A) PTR
- (B) CNAME
- (C) A
- (D) MX

<details><summary>Show answer</summary>

**(A)** A maps a name to an IPv4 address, MX gives the mail server and CNAME gives an alias.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q52.** *Loops.* for (i = 1; i &lt;= n; i = i \* 2) for (j = 0; j &lt; n; j++) work(); How often does work() run?

- (A) About log n times
- (B) About 2n times
- (C) About n² times
- (D) About n log n times

<details><summary>Show answer</summary>

**(D)** About n log n times

The outer loop doubles i, so it runs log n times. The inner loop always runs n times.

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q53.** *Master theorem.* T(n) = 8T(n/2) + n². The solution is

- (A) Θ(n² log n)
- (B) Θ(n⁸)
- (C) Θ(n²)
- (D) Θ(n³)

<details><summary>Show answer</summary>

**(D)** Θ(n³)

n to the power log₂ 8 is n³, which is larger than n².

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q54.** *B-trees.* Which statements are true for a B-tree of order m (at most m children)?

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

**Q55.** *B-star tree.* Apart from the root, the nodes of a B\* tree are kept at least about

- (A) Completely full
- (B) Three quarters full
- (C) Half full
- (D) Two thirds full

<details><summary>Show answer</summary>

**(D)** A full node first shares keys with a sibling. Two full nodes are then split into three.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q56.** *Dynamic programming.* When does dynamic programming fit?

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

**Q57.** *Union-find.* Which are true?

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

**Q58.** *Rebuild from two orders.* Inorder is D B E A C F and preorder is A B D E C F. What is postorder?

- (A) D E B C F A
- (B) E D B F C A
- (C) D E B F C A
- (D) D B E F C A

<details><summary>Show answer</summary>

**(C)** D E B F C A

A is the root. Left part D B E has root B. Right part C F has root C with F on its right. Postorder: D E B, F C, A.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q59.** *Rotations.* A new key makes an AVL node unbalanced. Match the place of the new key with the repair.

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

**Q60.** *Stored program.* Read the assertion and the reason, then choose.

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

**Q61.** *Normal forms.* Match each normal form with what it removes.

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

**Q62.** *SQL injection.* Which is the most direct defence against SQL injection?

- (A) Adding an index to the login column
- (B) Parameterised queries
- (C) Hiding database error messages only
- (D) Encrypting the tables on disk

<details><summary>Show answer</summary>

**(B)** Parameters are treated as data and cannot become part of the command. The other steps do not stop the injected text from being run.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q63.** *Page replacement.* Match each method with its rule for the page to remove.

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

**Q64.** *File sharing.* In session semantics, the writes made to an open file become visible to other users

- (A) Only after the system restarts
- (B) Immediately
- (C) Never, because shared files cannot be changed
- (D) In sessions opened after the file is closed

<details><summary>Show answer</summary>

**(D)** Under UNIX semantics, in contrast, writes are visible at once.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q65.** *Post correspondence problem.* Pairs (top, bottom) are 1: (a, ab) and 2: (ba, a). Which sequence is a solution?

- (A) 2, 2
- (B) 1, 2
- (C) 1, 1
- (D) 2, 1

<details><summary>Show answer</summary>

**(B)** For 1, 2 the top is a·ba = aba and the bottom is ab·a = aba. The existence of a solution is undecidable in general, but a given sequence is easy to check.

Topic: [Unsolvable problems](../../paper-2/unit-08/05-unsolvable-problems.md)

</details>

**Q66.** *Decidable.* Which are decidable?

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

**Q67.** *Activation tree.* At any moment, the activation records on the run-time stack correspond to

- (A) A path from the root of the activation tree
- (B) All the leaves of the activation tree
- (C) All the children of the root
- (D) The whole activation tree

<details><summary>Show answer</summary>

**(A)** They are the calls that have begun and not finished: the current call and its ancestors.

Topic: [Run-time system and intermediate code](../../paper-2/unit-08/08-run-time-system-and-intermediate-code.md)

</details>

**Q68.** *Feature Driven Development.* What is the first activity in Feature Driven Development?

- (A) Build a feature list
- (B) Develop an overall model
- (C) Build by feature
- (D) Plan by feature

<details><summary>Show answer</summary>

**(B)** The order is: overall model, feature list, plan by feature, design by feature, build by feature.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q69.** *Language of a grammar.* S → aSbb ∣ ε generates

- (A) {aⁿbⁿ ∣ n ≥ 0}
- (B) (abb)\*
- (C) {a²ⁿbⁿ ∣ n ≥ 0}
- (D) {aⁿb²ⁿ ∣ n ≥ 0}

<details><summary>Show answer</summary>

**(D)** {aⁿb²ⁿ ∣ n ≥ 0}

Every step puts one a on the left and two b's on the right.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q70.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q71.** *Models.* How many of the 16 rows make (p ∨ q) ∧ (r ∨ s) true?

- (A) 7
- (B) 9
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(B)** 9

Each bracket is true in 3 of 4 cases: 3 × 3 = 9.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q72.** *Structures.* Match each structure with what it adds to the one before.

| | List I | | List II |
|---|---|---|---|
| **A** | Semigroup | **I** | The order of two elements does not matter |
| **B** | Monoid | **II** | Has an identity |
| **C** | Group | **III** | Associative |
| **D** | Abelian group | **IV** | Every element has an inverse |

Options:

- (A) A-IV, B-II, C-III, D-I
- (B) A-II, B-IV, C-III, D-I
- (C) A-III, B-II, C-IV, D-I
- (D) A-IV, B-III, C-II, D-I

<details><summary>Show answer</summary>

**(C)** A-III, B-II, C-IV, D-I

Each line keeps all the properties of the lines above it.

Topic: [Group theory](../../paper-2/unit-01/05-group-theory.md)

</details>

**Q73.** *Topological order.* Which statements are true?

- **A.** Only a directed graph without loops has a topological order
- **B.** It can be found with depth-first search
- **C.** It is always unique
- **D.** It takes O(V + E) time

Options:

- (A) A and B only
- (B) A, B and D only
- (C) A and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

If two nodes do not depend on each other, either may come first.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q74.** *Transitive closure.* Read the assertion and the reason, then choose.

- **Assertion A:** The transitive closure of {(1, 2), (2, 3)} contains (1, 3).
- **Reason R:** It is the smallest transitive relation that contains the given one.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

(1, 2) and (2, 3) force (1, 3), and nothing else is added.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q75.** *Vs of big data.* Match each V with its meaning.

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

**Q76.** *Design patterns.* Match each pattern with its idea.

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

**Q77.** *Chomsky's families.* Order from smallest to largest.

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

**Q78.** *Semantic Web.* Which language is used to query RDF data?

- (A) SPARQL
- (B) OWL
- (C) KQML
- (D) XSLT

<details><summary>Show answer</summary>

**(A)** OWL describes ontologies, XSLT transforms XML and KQML is an agent communication language.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q79.** *Memory of multiprocessors.* Which are true?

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

**Q80.** *Two kinds of keys.* Read the assertion and the reason, then choose.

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

**Q81.** *UDP.* Read the assertion and the reason, then choose.

- **Assertion A:** UDP is suitable for live voice calls.
- **Reason R:** A late packet is of no use in a live call, so waiting for a repeat brings no gain.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

UDP never waits for lost data. For live sound a small gap is better than a delay, so R explains A.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q82.** *Layers.* Read the assertion and the reason, then choose.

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

**Q83.** *Which method.* A graph has some **negative** edges but no negative loop. Which method finds the shortest paths from one start?

- (A) Breadth-first search
- (B) Dijkstra
- (C) Bellman-Ford
- (D) Prim

<details><summary>Show answer</summary>

**(C)** Bellman-Ford

Dijkstra fixes a distance too early when a later edge can be negative.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q84.** *Approximation algorithm.* The usual algorithm for vertex cover picks an uncovered edge and adds both ends. If the smallest cover has 12 vertices, the guaranteed limit on the size of its result is

- (A) 144 vertices
- (B) 24 vertices
- (C) 12 vertices
- (D) 18 vertices

<details><summary>Show answer</summary>

**(B)** The picked edges share no vertex, and any cover needs one end of each. So the result is at most twice the optimum.

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

</details>

**Q85.** *Parallel algorithms.* An algorithm has work W = 1000 and depth D = 20. The bound that Brent's theorem gives for its time on 50 processors is

- (A) 1000
- (B) 50
- (C) 20
- (D) 40

<details><summary>Show answer</summary>

**(D)** T ≤ W/p + D = 1000/50 + 20 = 40.

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

</details>

**Q86.** *Problems.* Match each problem with its picture.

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

**Q87.** *Natural join size.* R(A, B) has 40 rows and S(B, C) has 12 rows. B is the primary key of S, and a non-null foreign key in R. How many rows does the natural join have?

- (A) 52
- (B) 40
- (C) 480
- (D) 12

<details><summary>Show answer</summary>

**(B)** 40

Each row of R finds exactly one partner in S, so the join has as many rows as R.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q88.** *Good design.* Which are signs of a good design?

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

**Q89.** *Lexer.* Read the assertion and the reason, then choose.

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

**Q90.** *Closure.* The family of context-free languages is closed under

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

**Q91.** *Number of functions.* How many Boolean functions of 2 variables are there?

- (A) 256
- (B) 16
- (C) 4
- (D) 8

<details><summary>Show answer</summary>

**(B)** 16

There are 4 rows, each with 0 or 1: 2⁴.

Topic: [Boolean algebra](../../paper-2/unit-01/07-boolean-algebra.md)

</details>

**Q92.** *SRS.* "The system shall be fast." What is wrong with this requirement?

- (A) It is functional
- (B) It cannot be tested
- (C) It is too long
- (D) It names a user

<details><summary>Show answer</summary>

**(B)** It cannot be tested

"95% of answers within one second" could be tested.

Topic: [Requirements](../../paper-2/unit-06/02-requirements.md)

</details>

**Q93.** *Rules of inference.* Match each name with its pattern.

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

**Q94.** *Array and pointer.* What does this program print?

```c
#include <stdio.h>
int main(void) {
    int a[] = {5, 10, 15, 20, 25};
    int *p = a + 1;
    printf("%d %d", *(p + 2), p[-1]);
    return 0;
}
```

- (A) 15 5
- (B) 20 10
- (C) 20 5
- (D) 25 5

<details><summary>Show answer</summary>

**(C)** 20 5

p points at 10. Two places further is 20. p[−1] means one place before p, which is 5.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q95.** *Programs.* Match each program with its result.

| | List I | | List II |
|---|---|---|---|
| **A** | Assembler | **I** | Machine code from assembly language |
| **B** | Compiler | **II** | Translates and runs line by line |
| **C** | Interpreter | **III** | Translates a whole high-level program |
| **D** | Linker | **IV** | One program from several object files |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-II, B-III, C-IV, D-I
- (C) A-IV, B-III, C-II, D-I
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-II, D-IV

The loader then brings the program into memory.

Topic: [System software](../../paper-2/unit-05/01-system-software.md)

</details>

**Q96.** *Declarations.* Match each declaration with its meaning.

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

**Q97.** *English to logic.* Which formula says "Every student likes some subject"?

- (A) ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))
- (B) ∃y (Subject(y) ∧ ∀x (Student(x) → Likes(x, y)))
- (C) ∀x (Student(x) ∧ ∃y (Subject(y) → Likes(x, y)))
- (D) ∃x (Student(x) → ∀y (Subject(y) ∧ Likes(x, y)))

<details><summary>Show answer</summary>

**(A)** ∀x (Student(x) → ∃y (Subject(y) ∧ Likes(x, y)))

With ∃y in front, **one** subject would have to be liked by all. With ∧ after ∀x, everything in the world would be a student.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q98.** *Two kinds of microcode.* Match each with its property.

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
