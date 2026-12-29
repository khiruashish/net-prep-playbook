# December 2023: practice paper

[2023 past papers](../2023.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2023 paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Sample space.* Two dice are thrown. What is the chance that the sum is 9?

- (A) 5/36
- (B) 1/6
- (C) 1/9
- (D) 1/12

<details><summary>Show answer</summary>

**(C)** 1/9

(3,6), (4,5), (5,4), (6,3): 4 of 36.

Topic: [Probability](../../paper-2/unit-01/04-probability.md)

</details>

**Q2.** *Dynamic programming.* When does dynamic programming fit?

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

**Q3.** *Sorted input.* Read the assertion and the reason, then choose.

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

**Q4.** *Uses.* Match each structure with a use.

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

**Q5.** *Latch and flip-flop.* Which are true?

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

**Q6.** *Codes.* Match each code for the digit 7.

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

**Q7.** *Micro-operations.* Match each kind with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Register transfer | **I** | R1 ← R1 ∧ R2 |
| **B** | Arithmetic | **II** | R2 ← R1 |
| **C** | Logic | **III** | R3 ← R1 + R2 |
| **D** | Shift | **IV** | R1 ← shl R1 |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-I, B-II, C-III, D-IV
- (C) A-II, B-III, C-IV, D-I
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-I, D-IV

One such step is done in one clock pulse.

Topic: [Register transfer and microoperations](../../paper-2/unit-02/05-register-transfer-and-microoperations.md)

</details>

**Q8.** *Subroutines.* Which are true?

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

**Q9.** *Order matters.* The point (1, 0) is first moved by (2, 0) and then turned by 90° anticlockwise about the origin. Where is it?

- (A) (3, 0)
- (B) (−3, 0)
- (C) (2, 1)
- (D) (0, 3)

<details><summary>Show answer</summary>

**(D)** (0, 3)

After the move it is at (3, 0). The turn gives (0, 3). In the other order it would be (2, 1).

Topic: [2-D geometry and viewing](../../paper-2/unit-03/08-2-d-geometry-and-viewing.md)

</details>

**Q10.** *Virtual call.* What does this program print?

```cpp
#include <iostream>
using namespace std;
class A { public:
    virtual void f() { cout << "A"; }
    void g() { cout << "a"; }
};
class B : public A { public:
    void f() { cout << "B"; }
    void g() { cout << "b"; }
};
int main() {
    A *p = new B;
    p->f(); p->g();
}
```

- (A) Bb
- (B) Ba
- (C) Aa
- (D) Ab

<details><summary>Show answer</summary>

**(B)** Ba

f is virtual, so the real object decides. g is not, so the type of the pointer decides.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q11.** *Loop and ++.* What does this program print?

```c
#include <stdio.h>
int main(void) {
    int i = 0, s = 0;
    while (i++ < 4)
        s += i;
    printf("%d %d", i, s);
    return 0;
}
```

- (A) 4 6
- (B) 4 10
- (C) 5 15
- (D) 5 10

<details><summary>Show answer</summary>

**(D)** 5 10

The test uses the old i and then adds 1, so the body sees i = 1, 2, 3, 4: the sum is 10. The last, failed test still adds 1, so i ends at 5.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q12.** *Frame buffer.* How much memory does a screen of 1024 × 1024 pixels with 256 colours need?

- (A) 8 MB
- (B) 1 MB
- (C) 3 MB
- (D) 256 KB

<details><summary>Show answer</summary>

**(B)** 1 MB

256 colours need 8 bits = 1 byte. 1024 × 1024 bytes = 1 MB.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q13.** *Languages.* Match each language with its job.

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

**Q14.** *Allocation of frames.* 60 frames are shared in proportion to size by two processes of 30 and 90 pages. They receive

- (A) 30 and 30 frames
- (B) 20 and 40 frames
- (C) 15 and 45 frames
- (D) 30 and 90 frames

<details><summary>Show answer</summary>

**(C)** The total size is 120 pages. 30/120 × 60 = 15 and 90/120 × 60 = 45.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q15.** *Cycle stealing.* In cycle stealing the DMA controller

- (A) reads the registers of the CPU
- (B) changes the clock speed
- (C) takes the bus for one memory cycle at a time
- (D) stops the CPU for the whole transfer

<details><summary>Show answer</summary>

**(C)** takes the bus for one memory cycle at a time

Taking the bus for a whole block is called **burst mode**.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q16.** *Macro.* What does this program print?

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

**Q17.** *Disk scheduling.* Which statements are true?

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

**Q18.** *TLB time.* TLB search takes 10 ns, memory 100 ns, hit rate 90%, one-level page table. What is the average access time?

- (A) 111 ns
- (B) 110 ns
- (C) 210 ns
- (D) 120 ns

<details><summary>Show answer</summary>

**(D)** 120 ns

Hit: 10 + 100 = 110. Miss: 10 + 200 = 210. 0.9 × 110 + 0.1 × 210 = 120.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q19.** *Linux.* Which are true?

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

**Q20.** *Steganography.* Hiding a message in the least significant bits of an image so that nobody suspects it is

- (A) Steganography
- (B) A digital signature
- (C) Hashing
- (D) Symmetric encryption

<details><summary>Show answer</summary>

**(A)** Steganography hides that a message exists. Encryption hides only its meaning.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q21.** *Regular expression.* Which expression describes all words over {a, b} that contain **no** two a's side by side?

- (A) (a + b)\*bb(a + b)\*
- (B) (ab + ba)\*
- (C) (b + ab)\*
- (D) (b + ab)\*(a + ε)

<details><summary>Show answer</summary>

**(D)** (b + ab)\*(a + ε)

Every a must be followed by b, except perhaps the last one. (b + ab)\* alone misses words that end in a, such as "a".

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q22.** *Linear grammars.* The grammar S → aA, A → Sb \| b generates

- (A) a⁺b⁺, which is regular
- (B) {aⁿbⁿ : n ≥ 1}, which is not regular
- (C) {aⁿbⁿ : n ≥ 0}, which is not regular
- (D) {aⁿbⁿ : n ≥ 1}, which is regular

<details><summary>Show answer</summary>

**(B)** S gives aSb or ab. Mixing right-linear and left-linear rules can leave the class of regular languages.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q23.** *Backpatching.* Backpatching is used mainly to

- (A) Find the live variables in a block
- (B) Allocate registers by graph colouring
- (C) Fill in jump targets that were unknown when the jump was generated
- (D) Remove left recursion from a grammar

<details><summary>Show answer</summary>

**(C)** Lists of incomplete jumps are kept and completed later, so code can be made in one pass.

Topic: [Run-time system and intermediate code](../../paper-2/unit-08/08-run-time-system-and-intermediate-code.md)

</details>

**Q24.** *Lexer.* Read the assertion and the reason, then choose.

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

**Q25.** *Load factor.* 30 keys are in a table with chaining and 12 places. What is the load factor?

- (A) 18
- (B) 42
- (C) 2.5
- (D) 0.4

<details><summary>Show answer</summary>

**(C)** 2.5

30/12. With chaining it may be larger than 1; with open addressing it may not.

Topic: [Graphs and hashing](../../paper-2/unit-07/03-graphs-and-hashing.md)

</details>

**Q26.** *Union-find.* Which are true?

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

**Q27.** *Master theorem.* T(n) = 8T(n/2) + n². The solution is

- (A) Θ(n² log n)
- (B) Θ(n⁸)
- (C) Θ(n²)
- (D) Θ(n³)

<details><summary>Show answer</summary>

**(D)** Θ(n³)

n to the power log₂ 8 is n³, which is larger than n².

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q28.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 14
- (B) 5
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(A)** 14

C(8, 4)/5 = 70/5 = 14.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q29.** *Mapping.* Match each way of placing blocks with its fact.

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

**Q30.** *Array addressing.* An array A[5..20] of 4-byte elements has base address 1000. In the form i × 4 + c, the compile-time constant c is

- (A) 980
- (B) 1020
- (C) 995
- (D) 1000

<details><summary>Show answer</summary>

**(A)** c = base − low × width = 1000 − 5 × 4 = 980. Check: A[5] is at 20 + 980 = 1000.

Topic: [Run-time system and intermediate code](../../paper-2/unit-08/08-run-time-system-and-intermediate-code.md)

</details>

**Q31.** *Third from the end.* The smallest DFA for words over {a, b} whose third letter from the end is a has how many states?

- (A) 8
- (B) 3
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(A)** 8

The DFA must remember the last 3 letters: 2³ = 8 cases. An NFA needs only 4 states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q32.** *Cyclomatic complexity.* A flow graph has 11 edges and 8 nodes, in one piece. What is its cyclomatic complexity?

- (A) 19
- (B) 4
- (C) 3
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

E − N + 2 = 11 − 8 + 2 = 5.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q33.** *Changing the signal.* Match each word with its change.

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

**Q34.** *Protocol and transport.* Match each protocol with its usual transport and port.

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

**Q35.** *Utilisation.* A frame takes 2 ms to send and the one-way delay is 9 ms. ACK time is ignored. What is the efficiency of stop-and-wait?

- (A) 22%
- (B) 20%
- (C) 18%
- (D) 10%

<details><summary>Show answer</summary>

**(D)** 10%

One round lasts 2 + 2 × 9 = 20 ms and only 2 ms of it are used: 2/20 = 10%.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q36.** *Design patterns.* Match each pattern with its idea.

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

**Q37.** *Agents.* Which are typical of an agent?

- **A.** It acts by itself
- **B.** It reacts to its surroundings
- **C.** It must have a body
- **D.** It can talk to other agents

Options:

- (A) All of them
- (B) A, B and D only
- (C) B only
- (D) B and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

Many agents are only programs.

Topic: [Multi-agent systems](../../paper-2/unit-10/06-multi-agent-systems.md)

</details>

**Q38.** *Triangle.* A triangular membership function has the corners 10, 20 and 40. What is the membership of 25?

- (A) 0.75
- (B) 0.80
- (C) 0.25
- (D) 0.50

<details><summary>Show answer</summary>

**(A)** 0.75

On the falling side: (40 − 25)/(40 − 20) = 15/20.

Topic: [Fuzzy sets](../../paper-2/unit-10/07-fuzzy-sets.md)

</details>

**Q39.** *One-point crossover.* The parents 101100 and 010011 are cut after bit 2. What is the child that begins like the first parent?

- (A) 011100
- (B) 101111
- (C) 100100
- (D) 100011

<details><summary>Show answer</summary>

**(D)** 100011

10 from the first and 0011 from the second.

Topic: [Genetic algorithms](../../paper-2/unit-10/08-genetic-algorithms.md)

</details>

**Q40.** *One training round.* Put the steps of backpropagation in order.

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

**Q41.** *Quantifiers.* The letters stand for whole numbers (positive, negative or zero). Which are true?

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

**Q42.** *Tautologies.* Which formulas are always true?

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

**Q43.** *Equivalence relations.* How many equivalence relations are there on a set of 4 items?

- (A) 12
- (B) 15
- (C) 24
- (D) 16

<details><summary>Show answer</summary>

**(B)** 15

Each one is a way to cut the set into groups. The Bell numbers are 1, 2, 5, 15.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q44.** *Modes of transfer.* Match each mode with its behaviour.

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

**Q45.** *Average time.* A cache answers in 4 ns with a hit rate of 95%. A miss costs 60 ns more. What is the average time?

- (A) 5 ns
- (B) 7 ns
- (C) 6.8 ns
- (D) 64 ns

<details><summary>Show answer</summary>

**(B)** 7 ns

4 + 0.05 × 60 = 7 ns.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q46.** *Contrapositive.* What is the contrapositive of "If it rains, the match stops"?

- (A) If the match stops, it rains
- (B) It rains and the match does not stop
- (C) If it does not rain, the match does not stop
- (D) If the match does not stop, it does not rain

<details><summary>Show answer</summary>

**(D)** If the match does not stop, it does not rain

Turn p → q round and put "not" on both sides: ¬q → ¬p. It always has the same truth value as the sentence itself.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q47.** *Projections.* Match each kind with its rule.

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

**Q48.** *Operators.* Which operators can **not** be overloaded in C++?

- **A.** :: (scope)
- **B.** . (member access)
- **C.** + (plus)
- **D.** ?: (conditional)

Options:

- (A) A only
- (B) A, B and D only
- (C) B and D only
- (D) A, C and D only

<details><summary>Show answer</summary>

**(B)** A, B and D only

sizeof and .\* cannot be overloaded either.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q49.** *Serialisable?.* The schedule is r1(X), w2(X), w1(X). What is it?

- (A) Conflict serialisable as T2, T1
- (B) Not conflict serialisable
- (C) Serial
- (D) Conflict serialisable as T1, T2

<details><summary>Show answer</summary>

**(B)** Not conflict serialisable

r1 before w2 gives T1 → T2, and w2 before w1 gives T2 → T1: a loop.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q50.** *Dense and sparse.* Read the assertion and the reason, then choose.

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

**Q51.** *Memory of multiprocessors.* Which are true?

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

**Q52.** *File allocation.* Match each method with its main property.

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

**Q53.** *Waiting processes.* A semaphore has the value −4. What does this mean, if negative values are allowed?

- (A) 4 places are free
- (B) 4 processes are inside
- (C) An error has happened
- (D) 4 processes are waiting

<details><summary>Show answer</summary>

**(D)** 4 processes are waiting

The size of a negative value is the number of processes in the queue.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q54.** *Memory areas.* Match each area with its content.

| | List I | | List II |
|---|---|---|---|
| **A** | Code | **I** | Instructions |
| **B** | Static | **II** | Activation records |
| **C** | Stack | **III** | Global variables |
| **D** | Heap | **IV** | Memory asked for while running |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-I, B-III, C-II, D-IV
- (C) A-IV, B-III, C-I, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-II, D-IV

Stack and heap usually grow towards each other.

Topic: [Run-time system and intermediate code](../../paper-2/unit-08/08-run-time-system-and-intermediate-code.md)

</details>

**Q55.** *Not regular.* Which language is **not** regular?

- (A) Words that begin and end with the same letter
- (B) Words with equal numbers of a's and b's
- (C) Words whose length divides by 7
- (D) {aⁿbᵐ ∣ n, m ≥ 0}

<details><summary>Show answer</summary>

**(B)** Words with equal numbers of a's and b's

Comparing two counts without a limit needs unlimited memory. The other three need only a fixed number of states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q56.** *Simplify.* ¬(p → q) ∨ (p ∧ q) is equivalent to

- (A) p
- (B) p ∨ q
- (C) q
- (D) p → q

<details><summary>Show answer</summary>

**(A)** p

¬(p → q) is p ∧ ¬q. Together with p ∧ q this gives p ∧ (¬q ∨ q) = p.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q57.** *Wrong converse.* Read the assertion and the reason, then choose.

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

**Q58.** *Cut-set.* In a connected graph, the number of edges common to a cut-set and a circuit is always

- (A) Odd
- (B) At least two
- (C) Exactly one
- (D) Even

<details><summary>Show answer</summary>

**(D)** A circuit that crosses from one side to the other must come back, so it crosses an even number of times. The number may be zero.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q59.** *Multiple access.* Match each method with its idea.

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

**Q60.** *Feature Driven Development.* What is the first activity in Feature Driven Development?

- (A) Build a feature list
- (B) Develop an overall model
- (C) Build by feature
- (D) Plan by feature

<details><summary>Show answer</summary>

**(B)** The order is: overall model, feature list, plan by feature, design by feature, build by feature.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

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

**Q62.** *Bit stuffing.* Read the assertion and the reason, then choose.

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

**Q63.** *Decibel.* A signal goes from 10 mW to 0.1 mW. What is the loss?

- (A) 2 dB
- (B) 20 dB
- (C) 10 dB
- (D) 100 dB

<details><summary>Show answer</summary>

**(B)** 20 dB

10 × log₁₀(100) = 20.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q64.** *Kinds of ambiguity.* "I saw the man with the telescope." The sentence is an example of

- (A) a spelling mistake
- (B) lexical ambiguity only
- (C) a false statement
- (D) structural ambiguity

<details><summary>Show answer</summary>

**(D)** structural ambiguity

It is unclear who has the telescope. Two parse trees are possible.

Topic: [Natural language processing](../../paper-2/unit-10/05-natural-language-processing.md)

</details>

**Q65.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q66.** *Divisor order.* In the set {2, 3, 4, 6, 12} ordered by "divides", which items are minimal?

- (A) 12
- (B) 2 and 3
- (C) 1
- (D) 2 only

<details><summary>Show answer</summary>

**(B)** 2 and 3

Nothing else in the set divides 2 or 3. There are two minimal items, so there is no least item. 12 is the greatest.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q67.** *Stored program.* Read the assertion and the reason, then choose.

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

**Q68.** *Window to viewport.* A window from (0, 0) to (50, 50) is mapped to a viewport from (100, 100) to (300, 200). The point (20, 30) goes to

- (A) (140, 160)
- (B) (180, 160)
- (C) (180, 130)
- (D) (80, 60)

<details><summary>Show answer</summary>

**(B)** The scale factors are 200/50 = 4 and 100/50 = 2. So x = 100 + 20 × 4 = 180 and y = 100 + 30 × 2 = 160.

Topic: [2-D geometry and viewing](../../paper-2/unit-03/08-2-d-geometry-and-viewing.md)

</details>

**Q69.** *Closure.* R(A, B, C, D, E) with A → B, B → C, CD → E. What is {A, D}⁺?

- (A) {A, B, C, D, E}
- (B) {A, B, C, D}
- (C) {A, B, D, E}
- (D) {A, D}

<details><summary>Show answer</summary>

**(A)** {A, B, C, D, E}

A gives B, B gives C, and C with D gives E. So AD is a key.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q70.** *Page number bits.* Logical addresses have 20 bits and a page has 2 KB. How many pages can a process have?

- (A) 256
- (B) 512
- (C) 2048
- (D) 1024

<details><summary>Show answer</summary>

**(B)** 512

2 KB = 2¹¹, so 11 bits are the offset. 20 − 11 = 9 bits: 2⁹ = 512 pages.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q71.** *FOLLOW.* S → AB, A → a ∣ ε, B → b ∣ c. What is FOLLOW(A)?

- (A) {b, c, $}
- (B) {b, c}
- (C) {a, b}
- (D) {$}

<details><summary>Show answer</summary>

**(B)** {b, c}

B comes right after A and never vanishes, so FOLLOW(A) = FIRST(B).

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q72.** *Everyday sentences.* B(x) means "x is a bird" and F(x) means "x can fly". Match.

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

**Q74.** *Two kinds of keys.* Read the assertion and the reason, then choose.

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

**Q75.** *Searches.* Match each search with the node it opens next.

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

**Q76.** *Number theory.* The multiplicative inverse of 11 modulo 26 is

- (A) 21
- (B) 19
- (C) 15
- (D) 7

<details><summary>Show answer</summary>

**(B)** 11 × 19 = 209 = 8 × 26 + 1.

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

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

**Q78.** *Array and pointer.* What does this program print?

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

**Q79.** *Good design.* Which are signs of a good design?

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

**Q80.** *Pipe.* What does the command line ls ∣ wc -l give?

- (A) The longest file name
- (B) The size of the folder in bytes
- (C) The number of entries in the folder
- (D) The number of words in all files

<details><summary>Show answer</summary>

**(C)** The number of entries in the folder

ls writes one name on each line, and wc -l counts lines.

Topic: [Linux and Windows](../../paper-2/unit-05/10-linux-and-windows.md)

</details>

**Q81.** *Left recursion.* Which grammar replaces E → E + T ∣ T without left recursion?

- (A) E → E T X, X → + ∣ ε
- (B) E → T + E ∣ E
- (C) E → X T, X → T + ∣ ε
- (D) E → T X, X → + T X ∣ ε

<details><summary>Show answer</summary>

**(D)** E → T X, X → + T X ∣ ε

A → Aα ∣ β becomes A → βX, X → αX ∣ ε. Here α is "+ T" and β is "T".

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q82.** *Models by key phrase.* Match.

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

**Q83.** *Encoding.* Which encoding fits the travelling salesman problem best?

- (A) One bit
- (B) Permutation of the towns
- (C) A single real number
- (D) A tree of formulas

<details><summary>Show answer</summary>

**(B)** Permutation of the towns

Each town must occur exactly once. Special crossover keeps this property.

Topic: [Genetic algorithms](../../paper-2/unit-10/08-genetic-algorithms.md)

</details>

**Q84.** *Reverse DNS.* Which DNS record maps an IP address to a name?

- (A) PTR
- (B) CNAME
- (C) A
- (D) MX

<details><summary>Show answer</summary>

**(A)** A maps a name to an IPv4 address, MX gives the mail server and CNAME gives an alias.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q85.** *Support vector machine.* A support vector machine chooses the separating hyperplane that

- (A) Passes through the support vectors
- (B) Has the largest margin to the nearest points of the classes
- (C) Passes through the mean of all points
- (D) Has the smallest distance to all points

<details><summary>Show answer</summary>

**(B)** The nearest points are the support vectors. They lie on the edges of the margin, not on the hyperplane.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q86.** *Direct product.* Which group is cyclic?

- (A) Z₆ × Z₉
- (B) Z₄ × Z₉
- (C) Z₂ × Z₈
- (D) Z₄ × Z₆

<details><summary>Show answer</summary>

**(B)** Z_m × Z_n is cyclic exactly when gcd(m, n) = 1. Only 4 and 9 have no common factor above 1.

Topic: [Group theory](../../paper-2/unit-01/05-group-theory.md)

</details>

**Q87.** *C++ streams.* A C++ program must keep the old contents of a text file and write new lines only at its end. Which mode of `ofstream` suits this directly?

- (A) `ios::trunc`
- (B) `ios::binary`
- (C) `ios::app`
- (D) `ios::in`

<details><summary>Show answer</summary>

**(C)** With `ios::app` every write goes to the end of the file. `ios::trunc` removes the old contents.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q88.** *Thread cancellation.* In deferred cancellation, the target thread

- (A) Is stopped at once by the calling thread
- (B) Checks at certain points whether it should stop
- (C) Is never stopped
- (D) Is changed into a process

<details><summary>Show answer</summary>

**(B)** This lets the thread release its resources in a safe place. Stopping it at once is asynchronous cancellation.

Topic: [Threads](../../paper-2/unit-05/04-threads.md)

</details>

**Q89.** *Activities.* Which framework activity comes first in the generic process model?

- (A) Planning
- (B) Communication
- (C) Construction
- (D) Modelling

<details><summary>Show answer</summary>

**(B)** Communication

The order is communication, planning, modelling, construction, deployment.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q90.** *Virtual LANs.* Which are true?

- **A.** A VLAN groups devices by software
- **B.** Devices of one VLAN can sit in different rooms
- **C.** Broadcasts of one VLAN reach all other VLANs
- **D.** Two VLANs need a router to talk to each other

Options:

- (A) B and D only
- (B) A, B and D only
- (C) B, C and D only
- (D) A, B and C only

<details><summary>Show answer</summary>

**(B)** A, B and D only

Fewer broadcasts and more safety are the reasons for VLANs.

Topic: [Networks and topologies](../../paper-2/unit-09/02-networks-and-topologies.md)

</details>

**Q91.** *Critical path.* A (3 days) comes first. B (5) and C (2) follow A. D (4) follows B and C. How long does the project take, and what is the slack of C?

- (A) 12 days, 3 days
- (B) 12 days, 2 days
- (C) 9 days, 3 days
- (D) 14 days, 0 days

<details><summary>Show answer</summary>

**(A)** 12 days, 3 days

A–B–D takes 3 + 5 + 4 = 12. C needs 2 days in a gap of 5.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q92.** *Sensitivity analysis.* At the optimum of a linear program, a resource constraint has slack 7. Its shadow price is

- (A) 1/7
- (B) 1
- (C) 0
- (D) 7

<details><summary>Show answer</summary>

**(C)** One more unit of a resource that is not fully used adds nothing to the objective. This is complementary slackness.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q93.** *Crashing a project.* A project has one critical path. Two of its activities can be shortened: P at ₹300 a day and Q at ₹200 a day (Q by up to 3 days). Indirect cost is ₹250 a day. No other path becomes critical. If the project is shortened by 2 days at the least cost, total cost

- (A) Falls by ₹100
- (B) Falls by ₹500
- (C) Rises by ₹100
- (D) Rises by ₹400

<details><summary>Show answer</summary>

**(A)** Shorten the cheaper activity Q: extra direct cost 2 × 200 = ₹400. Indirect cost saved 2 × 250 = ₹500. Net saving ₹100.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q94.** *Dual simplex.* In the dual simplex method, which choice is made first at each step?

- (A) The entering variable, from the largest right side
- (B) An artificial variable to be removed
- (C) The leaving variable, from the most negative right side
- (D) The entering variable, from the smallest ratio of right sides

<details><summary>Show answer</summary>

**(C)** Dual simplex starts from an infeasible table that already meets the optimality test. The leaving row is chosen first and the entering column by a ratio test.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q95.** *Resource levelling.* Resource levelling in a project network mainly works by

- (A) Shifting non-critical activities within their float
- (B) Shortening every critical activity
- (C) Raising the number of workers each day
- (D) Removing dummy activities

<details><summary>Show answer</summary>

**(A)** Moving activities that have float smooths the daily demand without changing the project time.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q96.** *Attributes.* Match each kind of attribute with an example.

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

**Q97.** *Outer join.* Table X has keys 1, 2, 3, 4. Table Y has keys 3, 4, 5. How many rows has the full outer join on the key?

- (A) 2
- (B) 12
- (C) 7
- (D) 5

<details><summary>Show answer</summary>

**(D)** 5

Two keys match (3, 4). Add the lonely rows 1, 2 from X and 5 from Y: 2 + 2 + 1 = 5.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q98.** *Natural join size.* R(A, B) has 40 rows and S(B, C) has 12 rows. B is the primary key of S, and a non-null foreign key in R. How many rows does the natural join have?

- (A) 52
- (B) 40
- (C) 480
- (D) 12

<details><summary>Show answer</summary>

**(B)** 40

Each row of R finds exactly one partner in S, so the join has as many rows as R.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q99.** *Algebra signs.* Match each operation with its result.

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

**Q100.** *Keys.* Which statements are true?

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
