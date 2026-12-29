# December 2022, Shift II: practice paper

[2022 past papers](../2022.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2022, Shift II paper, so you can practise the same mix.

**Questions:** 98 | **Marks:** 196 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Quantifiers.* The letters stand for whole numbers (positive, negative or zero). Which are true?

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

**Q2.** *Relation "divides".* On the positive whole numbers, "a divides b" is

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

**Q3.** *Handshaking.* A simple graph has the degrees 4, 3, 3, 2, 2, 2. How many edges has it?

- (A) 6
- (B) 8
- (C) 16
- (D) 9

<details><summary>Show answer</summary>

**(B)** 8

The sum 16 counts each edge twice.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q4.** *Macro.* What does this program print?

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

**Q5.** *Memory interleaving.* A memory has 8 modules with low-order interleaving. Address 45 (decimal) lies in module

- (A) 6
- (B) 5
- (C) 0
- (D) 4

<details><summary>Show answer</summary>

**(B)** Low-order interleaving uses address mod 8, and 45 mod 8 = 5. Neighbouring addresses go to different modules, which suits vector processing.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q6.** *Excitation.* A JK flip-flop shall go from 0 to 1. What must J and K be? (X = any value)

- (A) J = 0, K = X
- (B) J = X, K = 0
- (C) J = 1, K = X
- (D) J = X, K = 1

<details><summary>Show answer</summary>

**(C)** J = 1, K = X

From 0, setting (1, 0) and toggling (1, 1) both give 1.

Topic: [Flip-flops and sequential circuits](../../paper-2/unit-02/03-flip-flops-and-sequential-circuits.md)

</details>

**Q7.** *Group size.* In a K-map with 4 variables, a group of 8 ones gives a term with

- (A) 3 letters
- (B) 2 letters
- (C) 1 letter
- (D) 4 letters

<details><summary>Show answer</summary>

**(C)** 1 letter

Each doubling of the group removes one letter: 4 − 3 = 1.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

</details>

**Q8.** *Arithmetic pipeline.* What is the correct order of stages in a floating-point addition pipeline?

- (A) Normalise, add mantissas, align mantissas, compare exponents
- (B) Add mantissas, compare exponents, align mantissas, normalise
- (C) Align mantissas, normalise, compare exponents, add mantissas
- (D) Compare exponents, align mantissas, add mantissas, normalise

<details><summary>Show answer</summary>

**(D)** Mantissas can be added only after the exponents are made equal. The result may then need normalising.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q9.** *Programs.* Match each program with its result.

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

**Q10.** *Types.* Which are composite (structured) types?

- **A.** Array
- **B.** Record (struct)
- **C.** Character
- **D.** List

Options:

- (A) B and D only
- (B) A, B and C only
- (C) A, B and D only
- (D) A only

<details><summary>Show answer</summary>

**(C)** A, B and D only

A scalar type holds a single value.

Topic: [Data types and control](../../paper-2/unit-03/02-data-types-and-control.md)

</details>

**Q11.** *C++ streams.* A C++ program must keep the old contents of a text file and write new lines only at its end. Which mode of `ofstream` suits this directly?

- (A) `ios::trunc`
- (B) `ios::binary`
- (C) `ios::app`
- (D) `ios::in`

<details><summary>Show answer</summary>

**(C)** With `ios::app` every write goes to the end of the file. `ios::trunc` removes the old contents.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q12.** *HTML.* Match each tag with its use.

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

**Q13.** *Link analysis.* In PageRank, a link from page P gives page Q more rank when P

- (A) Has a low rank and few outgoing links
- (B) Has a high rank and many outgoing links
- (C) Is longer than Q
- (D) Has a high rank and few outgoing links

<details><summary>Show answer</summary>

**(D)** A page divides its rank among its outgoing links, so each link from an important page with few links is worth more.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q14.** *Division.* Took = {(s1, c1), (s1, c2), (s2, c1), (s3, c1), (s3, c2), (s3, c3)}. Need = {c1, c2}. What is Took ÷ Need?

- (A) {s1}
- (B) {s3}
- (C) {s1, s2, s3}
- (D) {s1, s3}

<details><summary>Show answer</summary>

**(D)** {s1, s3}

s1 has both c1 and c2. s3 has both and one more, which is fine. s2 misses c2.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q15.** *Foreign key.* Read the assertion and the reason, then choose.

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

**Q16.** *Normal forms.* Match each normal form with what it removes.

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

**Q17.** *Busy waiting.* Which statements are true?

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

**Q18.** *Kernel structures.* Which are true?

- **A.** A microkernel keeps only the most necessary parts in the kernel
- **B.** A monolithic kernel has all services in one large program
- **C.** In a layered system each layer may use every layer above it
- **D.** Linux loads modules into its kernel while running

Options:

- (A) A, B and C only
- (B) A, B and D only
- (C) B only
- (D) D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

In a layered system each layer uses only the layers **below**.

Topic: [Operating system basics](../../paper-2/unit-05/02-operating-system-basics.md)

</details>

**Q19.** *Disk scheduling.* Which statements are true?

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

**Q20.** *Methods.* Match each method with its typical problem.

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

**Q21.** *Functional?.* Which is a **functional** requirement?

- (A) The code follows a house style
- (B) The page opens within 2 seconds
- (C) The system is available 99.9% of the time
- (D) The user can cancel an order

<details><summary>Show answer</summary>

**(D)** The user can cancel an order

It says what the system does. The others say how well.

Topic: [Requirements](../../paper-2/unit-06/02-requirements.md)

</details>

**Q22.** *Brooks's law.* Adding people to a late project makes it later, because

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

**Q23.** *Lehman.* One of Lehman's laws says that a program in use

- (A) becomes simpler by itself
- (B) never needs a change
- (C) loses its bugs with time
- (D) must be changed again and again to stay useful

<details><summary>Show answer</summary>

**(D)** must be changed again and again to stay useful

Another law says that it grows more complex unless work is done against it.

Topic: [Configuration management](../../paper-2/unit-06/07-configuration-management.md)

</details>

**Q24.** *Loop testing.* A simple loop allows at most 20 passes. Which set best follows the usual simple-loop tests?

- (A) 1 and 20 passes
- (B) 0, 1, 2, 10, 19, 20 and 21 passes
- (C) 5, 10 and 15 passes
- (D) Only 10 passes

<details><summary>Show answer</summary>

**(B)** The tests are 0, 1, 2, a typical value, n − 1, n and n + 1.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q25.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 14
- (B) 5
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(A)** 14

C(8, 4)/5 = 70/5 = 14.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q26.** *Notation.* Which are true?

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

**Q27.** *Fast Fourier transform.* Two polynomials of degree n in coefficient form can be multiplied through the FFT in

- (A) Θ(n²)
- (B) Θ(n)
- (C) Θ(n log n)
- (D) Θ(n² log n)

<details><summary>Show answer</summary>

**(C)** Two transforms, a pointwise product in Θ(n) and one inverse transform. The simple method takes Θ(n²).

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

</details>

**Q28.** *Euler and Hamilton.* Which statements are true for connected graphs?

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

**Q29.** *Same power.* Which changes give a Turing machine **more** power than the standard one?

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

**Q30.** *Closure.* L and M are regular. Which languages must be regular too?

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

**Q32.** *Counting states.* What is the smallest number of states of a complete DFA over {0, 1} for binary words whose number of 1s divides by 5?

- (A) 32
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 5

Only the remainder of the count of 1s matters: 0, 1, 2, 3 or 4. That is five states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q33.** *Reverse DNS.* Which DNS record maps an IP address to a name?

- (A) PTR
- (B) CNAME
- (C) A
- (D) MX

<details><summary>Show answer</summary>

**(A)** A maps a name to an IPv4 address, MX gives the mail server and CNAME gives an alias.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q34.** *CDMA.* Chip codes are A (1, 1, 1, 1), B (1, −1, 1, −1) and C (1, 1, −1, −1). The channel carries (1, 3, −1, 1). A 0 bit is sent as −1. Station B sent

- (A) 1
- (B) Nothing
- (C) 0
- (D) It cannot be decided

<details><summary>Show answer</summary>

**(C)** Multiply by B's code: 1 − 3 − 1 − 1 = −4, and −4/4 = −1, which is a 0 bit.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q35.** *Nyquist.* A noiseless channel has 5 kHz bandwidth and uses 16 levels. What is its largest bit rate?

- (A) 20 kbps
- (B) 160 kbps
- (C) 40 kbps
- (D) 80 kbps

<details><summary>Show answer</summary>

**(C)** 40 kbps

2 × 5000 × log₂ 16 = 10,000 × 4.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q36.** *CRC.* Data 1011, generator 1001. Which word is sent?

- (A) 1011001
- (B) 1011010
- (C) 1011011
- (D) 1011100

<details><summary>Show answer</summary>

**(B)** 1011010

Add 3 zeros: 1011000. Dividing by 1001 with XOR leaves 010, which replaces the zeros.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q37.** *Space of DFS.* Branching factor 3, largest depth 10. How does the memory of depth-first **tree** search grow?

- (A) With 3 + 10¹⁰
- (B) With 3¹⁰
- (C) With 10³
- (D) With 3 × 10

<details><summary>Show answer</summary>

**(D)** With 3 × 10

DFS stores one path and the brothers along it: O(bm). BFS would need O(bᵈ).

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q38.** *Turing test.* In the Turing test, a machine passes if

- (A) it wins a game of chess
- (B) it calculates faster than a human
- (C) a person cannot tell it from a human in conversation
- (D) it knows all facts

<details><summary>Show answer</summary>

**(C)** a person cannot tell it from a human in conversation

It tests behaviour, not consciousness.

Topic: [Approaches to AI](../../paper-2/unit-10/01-approaches-to-ai.md)

</details>

**Q39.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q40.** *Learning rate.* Read the assertion and the reason, then choose.

- **Assertion A:** A very large learning rate can stop a network from settling.
- **Reason R:** The learning rate is chosen before training starts.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true for plain backpropagation. The reason for A is that big steps jump over the lowest point of the error again and again.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q41.** *Cut-set.* In a connected graph, the number of edges common to a cut-set and a circuit is always

- (A) Odd
- (B) At least two
- (C) Exactly one
- (D) Even

<details><summary>Show answer</summary>

**(D)** A circuit that crosses from one side to the other must come back, so it crosses an even number of times. The number may be zero.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q42.** *Number of functions.* How many Boolean functions of 2 variables are there?

- (A) 256
- (B) 16
- (C) 4
- (D) 8

<details><summary>Show answer</summary>

**(B)** 16

There are 4 rows, each with 0 or 1: 2⁴.

Topic: [Boolean algebra](../../paper-2/unit-01/07-boolean-algebra.md)

</details>

**Q43.** *Allocation of frames.* 60 frames are shared in proportion to size by two processes of 30 and 90 pages. They receive

- (A) 30 and 30 frames
- (B) 20 and 40 frames
- (C) 15 and 45 frames
- (D) 30 and 90 frames

<details><summary>Show answer</summary>

**(C)** The total size is 120 pages. 30/120 × 60 = 15 and 90/120 × 60 = 45.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q44.** *Chips.* How many 4K × 4 chips make a 32K × 8 memory?

- (A) 8
- (B) 4
- (C) 32
- (D) 16

<details><summary>Show answer</summary>

**(D)** 16

8 times as many words and 2 times as wide: 8 × 2 = 16.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q45.** *Locality.* Read the assertion and the reason, then choose.

- **Assertion A:** A small cache can answer most memory requests.
- **Reason R:** Cache memory is usually built from SRAM.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(B)** Both A and R are true, but R does not explain A

Both are true. The reason for A is locality: programs use the same and neighbouring addresses again soon.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q46.** *Matrices.* Match each change with its effect on (x, y).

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

**Q47.** *XML.* Which rules must a well-formed XML document obey?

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

**Q48.** *Why a DBMS?.* Which are advantages of a DBMS over simple files?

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

**Q49.** *Algebra signs.* Match each operation with its result.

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

**Q50.** *Priority inversion.* A low-priority task holds a lock needed by a high-priority task and is kept from running by medium-priority tasks. The usual remedy is

- (A) A larger time quantum
- (B) Load balancing
- (C) Aging of the medium-priority tasks
- (D) Priority inheritance

<details><summary>Show answer</summary>

**(D)** The lock holder temporarily takes the priority of the waiting task, finishes its critical section and releases the lock.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q51.** *Life of a process.* Put the states in the order of a process that waits once for the disk.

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

**Q52.** *Agile ideas.* Which are ideas of the Agile Manifesto?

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

**Q53.** *Scrum words.* Match each Scrum word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Sprint | **I** | Show the result to the customer |
| **B** | Product backlog | **II** | A fixed short period of work |
| **C** | Daily scrum | **III** | Ordered list of everything wanted |
| **D** | Sprint review | **IV** | Short daily meeting of the team |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-II, B-III, C-IV, D-I
- (C) A-III, B-IV, C-II, D-I
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(B)** A-II, B-III, C-IV, D-I

The team takes items from the product backlog into each sprint.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q54.** *Words.* Match each word with its meaning.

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

**Q55.** *Lower bound by reduction.* Comparison-based convex hull (points listed in order) needs Ω(n log n) time because

- (A) Every point must be compared with every other
- (B) It can be reduced to sorting in linear time
- (C) It is NP-hard
- (D) Sorting can be reduced to it in linear time

<details><summary>Show answer</summary>

**(D)** Placing each number x at (x, x²) gives a hull whose order sorts the numbers. A reduction in the other direction would give only an upper bound.

Topic: [Complexity theory](../../paper-2/unit-07/08-complexity-theory.md)

</details>

**Q56.** *Uses.* Match each structure with a use.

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

**Q57.** *Which are context-free?.* Which languages are context-free?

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

**Q58.** *Natural loop.* In a flow graph, the edge n → d is a back edge that defines a natural loop when

- (A) n is the entry node
- (B) n dominates d
- (C) d has only one successor
- (D) d dominates n

<details><summary>Show answer</summary>

**(D)** Then every path to n passes through the header d, so the loop has a single entry.

Topic: [Code generation and optimization](../../paper-2/unit-08/09-code-generation-and-optimization.md)

</details>

**Q59.** *Finite languages.* Read the assertion and the reason, then choose.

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

**Q60.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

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

**Q61.** *Opening and closing TCP.* Put the first messages of a TCP connection and its use in order.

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

**Q62.** *Mutation.* Read the assertion and the reason, then choose.

- **Assertion A:** A small amount of mutation is useful.
- **Reason R:** Mutation can bring back genes that the population has lost.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Crossover alone only mixes what is already there. Too much mutation becomes a blind search.

Topic: [Genetic algorithms](../../paper-2/unit-10/08-genetic-algorithms.md)

</details>

**Q63.** *Hidden Markov model.* Which algorithm finds the most likely sequence of hidden states for a given series of observations?

- (A) Viterbi
- (B) Apriori
- (C) Forward
- (D) Baum-Welch

<details><summary>Show answer</summary>

**(A)** The forward algorithm gives the probability of the observations and Baum-Welch learns the parameters. Apriori finds frequent item sets.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q64.** *XOR.* Why can one perceptron not learn XOR?

- (A) The learning rate is too small
- (B) XOR needs negative inputs
- (C) No single straight line separates the two classes
- (D) XOR has too many inputs

<details><summary>Show answer</summary>

**(C)** No single straight line separates the two classes

(0,1) and (1,0) are on one side, (0,0) and (1,1) on the other. One hidden layer solves it.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q65.** *Planar limit.* What is the largest number of edges of a simple planar graph with 7 vertices?

- (A) 12
- (B) 21
- (C) 14
- (D) 15

<details><summary>Show answer</summary>

**(D)** 15

3V − 6 = 15.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q66.** *Programming the basic computer.* In Mano's basic computer, a loop that runs a fixed number of times usually stores a negative count and tests it with

- (A) BSA
- (B) CLA
- (C) STA
- (D) ISZ

<details><summary>Show answer</summary>

**(D)** ISZ (increment and skip if zero) adds 1 to the count and skips the branch back when it reaches 0. BSA calls a subroutine.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

</details>

**Q67.** *Design patterns.* Match each pattern with its idea.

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

**Q68.** *NoSQL kinds.* Match each kind with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Key-value | **I** | Redis |
| **B** | Document | **II** | Neo4j |
| **C** | Wide column | **III** | MongoDB |
| **D** | Graph | **IV** | Cassandra |

Options:

- (A) A-II, B-III, C-I, D-IV
- (B) A-I, B-III, C-IV, D-II
- (C) A-IV, B-I, C-III, D-II
- (D) A-I, B-IV, C-II, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

Graph databases are good for networks of friends.

Topic: [Big data and NoSQL](../../paper-2/unit-04/09-big-data-and-nosql.md)

</details>

**Q69.** *Schedulers.* Match each scheduler with its job.

| | List I | | List II |
|---|---|---|---|
| **A** | Long-term | **I** | Swaps processes out and in again |
| **B** | Medium-term | **II** | Lets jobs into memory |
| **C** | Short-term | **III** | Gives the CPU to a ready process |
| **D** | Dispatcher | **IV** | Does the actual switch |

Options:

- (A) A-IV, B-I, C-II, D-III
- (B) A-II, B-I, C-IV, D-III
- (C) A-IV, B-I, C-III, D-II
- (D) A-II, B-I, C-III, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-I, C-III, D-IV

The short-term scheduler works most often, so it must be quick.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q70.** *Dijkstra.* Roads: S–A 4, S–B 1, B–A 2, A–C 5, B–C 8. What is the shortest distance from S to C?

- (A) 8
- (B) 9
- (C) 7
- (D) 10

<details><summary>Show answer</summary>

**(A)** 8

S–B–A–C = 1 + 2 + 5 = 8. S–B–C is 9 and S–A–C is 9.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q71.** *CNF steps.* A grammar is in Chomsky normal form. How many rule steps make a word of length 6?

- (A) 5
- (B) 12
- (C) 11
- (D) 6

<details><summary>Show answer</summary>

**(C)** 11

n − 1 = 5 steps make the variables and n = 6 steps make the letters: 2n − 1 = 11.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q72.** *GPRS.* Which nodes does GPRS add to a GSM network for packet data?

- (A) HLR and VLR
- (B) SGSN and GGSN
- (C) BTS and BSC
- (D) MSC and SMSC

<details><summary>Show answer</summary>

**(B)** SGSN serves the mobile stations of an area and GGSN connects to outside packet networks. The others are already part of a GSM network.

Topic: [Mobile technology](../../paper-2/unit-09/07-mobile-technology.md)

</details>

**Q73.** *Support.* Of 500 baskets, 60 hold bread and jam. What is the support of {bread, jam}?

- (A) 8.3%
- (B) 12%
- (C) 60%
- (D) 30%

<details><summary>Show answer</summary>

**(B)** 12%

60/500 = 0.12.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q74.** *Methods.* Match each problem with its usual method.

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

**Q75.** *Fetch and execute.* Put the steps in order.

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

**Q76.** *Static.* What does this program print?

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

**Q77.** *Tasks of mining.* Match each task with a question.

| | List I | | List II |
|---|---|---|---|
| **A** | Classification | **I** | Which customers are alike? |
| **B** | Regression | **II** | What is bought together? |
| **C** | Clustering | **III** | What will the house cost? |
| **D** | Association | **IV** | Is this mail spam or not? |

Options:

- (A) A-IV, B-III, C-I, D-II
- (B) A-IV, B-I, C-II, D-III
- (C) A-III, B-II, C-I, D-IV
- (D) A-I, B-III, C-II, D-IV

<details><summary>Show answer</summary>

**(A)** A-IV, B-III, C-I, D-II

The first two learn from examples with answers.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q78.** *Kinds of systems.* Match each system with its aim.

| | List I | | List II |
|---|---|---|---|
| **A** | Batch | **I** | Many users get quick answers |
| **B** | Time-sharing | **II** | Jobs run one after another without the user |
| **C** | Real-time | **III** | Several computers appear as one |
| **D** | Distributed | **IV** | Answers within a fixed time |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-I, B-IV, C-II, D-III
- (C) A-I, B-III, C-IV, D-II
- (D) A-IV, B-II, C-I, D-III

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-IV, D-III

An anti-lock brake needs a **hard** real-time system.

Topic: [Operating system basics](../../paper-2/unit-05/02-operating-system-basics.md)

</details>

**Q79.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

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

**Q80.** *Unique tree.* Read the assertion and the reason, then choose.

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

**Q81.** *Cohesion.* Order these from weakest to strongest.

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

**Q82.** *From the user to the cable.* Order the OSI layers from top to bottom.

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

**Q83.** *Counting weights.* Layers have 5, 4 and 2 neurons, all fully connected, and each non-input neuron has a bias. How many values are learned?

- (A) 11
- (B) 28
- (C) 40
- (D) 34

<details><summary>Show answer</summary>

**(D)** 34

5 × 4 + 4 × 2 = 28 weights and 4 + 2 = 6 biases.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q84.** *Models.* How many of the 16 rows make (p ∨ q) ∧ (r ∨ s) true?

- (A) 7
- (B) 9
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(B)** 9

Each bracket is true in 3 of 4 cases: 3 × 3 = 9.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q85.** *Display words.* Match each word with its meaning.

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

**Q86.** *Processor affinity.* A scheduler tries to keep a process on the same CPU mainly to

- (A) Prevent deadlock
- (B) Balance the load among CPUs
- (C) Reuse data already in that CPU's cache
- (D) Reduce the size of the page table

<details><summary>Show answer</summary>

**(C)** Moving a process makes its old cache contents useless. Load balancing is the opposite pressure.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q87.** *Approximation algorithm.* The usual algorithm for vertex cover picks an uncovered edge and adds both ends. If the smallest cover has 12 vertices, the guaranteed limit on the size of its result is

- (A) 144 vertices
- (B) 24 vertices
- (C) 12 vertices
- (D) 18 vertices

<details><summary>Show answer</summary>

**(B)** The picked edges share no vertex, and any cover needs one end of each. So the result is at most twice the optimum.

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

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

**Q89.** *SCTP.* SCTP resists SYN-flood style attacks mainly through

- (A) A four-way handshake with a cookie
- (B) Checksums on every chunk
- (C) Several streams in one association
- (D) A three-way handshake with a longer time-out

<details><summary>Show answer</summary>

**(A)** The server keeps no state until the client returns the cookie. Several streams solve a different problem, head-of-line blocking.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q90.** *Longest prefix.* A router has the lines 192.168.0.0/16 → P, 192.168.32.0/19 → Q, 192.168.48.0/20 → R and default → S. Where does a packet for 192.168.50.7 go?

- (A) Q
- (B) P
- (C) S
- (D) R

<details><summary>Show answer</summary>

**(D)** R

P, Q and R all match. The router takes the longest mask, /20, which covers 192.168.48.0 to 192.168.63.255.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q91.** *Subnet mask.* A class B network must be cut into at least 50 subnets, each as large as possible. Which mask fits?

- (A) 255.255.254.0
- (B) 255.255.248.0
- (C) 255.255.240.0
- (D) 255.255.252.0

<details><summary>Show answer</summary>

**(D)** 255.255.252.0

50 subnets need 6 bits, because 2⁵ = 32 is too few and 2⁶ = 64 is enough. 16 + 6 = 22 one-bits, and the third byte is 11111100 = 252.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q92.** *Hosts in a block.* How many usable host addresses are in 172.20.96.0/21?

- (A) 4094
- (B) 2048
- (C) 2046
- (D) 1022

<details><summary>Show answer</summary>

**(C)** 2046

32 − 21 = 11 host bits. 2¹¹ = 2048, minus the network and broadcast addresses.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q93.** *UDP.* Read the assertion and the reason, then choose.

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

**Q94.** *One move.* Put one step of a Turing machine in order.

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

**Q95.** *Which class.* A Turing machine halts on every input. The language it accepts is

- (A) Recursively enumerable but not recursive
- (B) Always regular
- (C) Not computable
- (D) Recursive (decidable)

<details><summary>Show answer</summary>

**(D)** Recursive (decidable)

Always halting means that it always answers yes or no.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q96.** *Closure.* Recursively enumerable languages are closed under

- **A.** Union
- **B.** Intersection
- **C.** Complement
- **D.** Joining (concatenation)

Options:

- (A) A only
- (B) A, B and C only
- (C) A and B only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

If they were closed under complement, the halting problem could be solved.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q97.** *Linear bounded automaton.* Read the assertion and the reason, then choose.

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

**Q98.** *Complement.* L and its complement are both recursively enumerable. Then L is

- (A) Not recursive
- (B) Regular
- (C) Recursive
- (D) Context-free

<details><summary>Show answer</summary>

**(C)** Recursive

Run both machines side by side. One of them must say yes, so there is always an answer.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>
