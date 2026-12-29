# December 2016, Paper 2: practice paper

[2016 past papers](../2016.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2016, Paper 2 paper, so you can practise the same mix.

**Questions:** 50 | **Marks:** 100 (2 each, no negative marking) | **Suggested time:** 60 minutes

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

**Q2.** *Contrapositive.* What is the contrapositive of "If it rains, the match stops"?

- (A) If the match stops, it rains
- (B) It rains and the match does not stop
- (C) If it does not rain, the match does not stop
- (D) If the match does not stop, it does not rain

<details><summary>Show answer</summary>

**(D)** If the match does not stop, it does not rain

Turn p → q round and put "not" on both sides: ¬q → ¬p. It always has the same truth value as the sentence itself.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q3.** *Functions.* A has 3 items and B has 5. How many one-to-one functions go from A to B?

- (A) 10
- (B) 243
- (C) 60
- (D) 125

<details><summary>Show answer</summary>

**(C)** 60

5 × 4 × 3 = 60.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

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

**Q5.** *Handshaking.* A simple graph has the degrees 4, 3, 3, 2, 2, 2. How many edges has it?

- (A) 6
- (B) 8
- (C) 16
- (D) 9

<details><summary>Show answer</summary>

**(B)** 8

The sum 16 counts each edge twice.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q6.** *Models.* How many of the 16 rows make (p ∨ q) ∧ (r ∨ s) true?

- (A) 7
- (B) 9
- (C) 8
- (D) 12

<details><summary>Show answer</summary>

**(B)** 9

Each bracket is true in 3 of 4 cases: 3 × 3 = 9.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q7.** *Gates.* Match each gate with its rule.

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

**Q8.** *Latch and flip-flop.* Which are true?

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

**Q9.** *Base change.* The number (3F)₁₆ in octal is

- (A) 63
- (B) 37
- (C) 76
- (D) 77

<details><summary>Show answer</summary>

**(D)** 77

3F = 0011 1111 = 111 111 in groups of three = 77. In decimal it is 63.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q10.** *Two's complement.* What is −45 in 8-bit two's complement?

- (A) 11010011
- (B) 10101101
- (C) 11010010
- (D) 00101101

<details><summary>Show answer</summary>

**(A)** 11010011

45 = 00101101. Turn the bits: 11010010. Add 1: 11010011.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q11.** *Reference.* What does this program print?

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

**Q12.** *Virtual call.* What does this program print?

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

**Q13.** *Loop and ++.* What does this program print?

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

**Q14.** *Operators.* Which operators can **not** be overloaded in C++?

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

**Q15.** *Array and pointer.* What does this program print?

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

**Q16.** *Count.* Column bonus holds 100, NULL, 300, NULL, 200. What do COUNT(\*) and AVG(bonus) give?

- (A) 3 and 120
- (B) 5 and 200
- (C) 3 and 200
- (D) 5 and 120

<details><summary>Show answer</summary>

**(B)** 5 and 200

COUNT(\*) counts rows. AVG leaves out NULLs: 600/3 = 200.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q17.** *Natural join size.* R(A, B) has 40 rows and S(B, C) has 12 rows. B is the primary key of S, and a non-null foreign key in R. How many rows does the natural join have?

- (A) 52
- (B) 40
- (C) 480
- (D) 12

<details><summary>Show answer</summary>

**(B)** 40

Each row of R finds exactly one partner in S, so the join has as many rows as R.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q18.** *Tables from an ER diagram.* Two entity sets E and F are linked by a many-to-many relationship that has one attribute. What is the smallest number of tables?

- (A) 1
- (B) 4
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

One table for E, one for F and one for the relationship, which holds both keys and its attribute.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q19.** *Lossless join.* R(A, B, C) has only A → B. Which splits are lossless?

- **A.** (A, B) and (A, C)
- **B.** (A, B) and (B, C)
- **C.** (A, C) and (B, C)

Options:

- (A) All of them
- (B) B only
- (C) A and B only
- (D) A only

<details><summary>Show answer</summary>

**(D)** A only

The common column must be a key of one part. A is a key of (A, B). B and C are not keys of anything here.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q20.** *B-trees.* Which statements are true for a B-tree of order m (at most m children)?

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

**Q21.** *Costs.* Match each method with its worst case.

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

**Q22.** *Uses.* Match each structure with a use.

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

**Q23.** *Heap array.* A max-heap is stored as [50, 30, 40, 10, 20, 35]. After the largest item is removed, what is the array?

- (A) [40, 30, 20, 10, 35]
- (B) [40, 35, 30, 10, 20]
- (C) [40, 30, 35, 10, 20]
- (D) [35, 30, 40, 10, 20]

<details><summary>Show answer</summary>

**(C)** [40, 30, 35, 10, 20]

Put the last item, 35, at the top. Its larger child is 40, so they swap. 35 has no larger child now.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q24.** *Quadratic probing.* A table has 10 places, h(k) = k mod 10, and quadratic probing adds 1, 4, 9 … Keys 23, 43, 13 are inserted. Where does 13 go?

- (A) 5
- (B) 7
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 7

3 is taken by 23, 4 by 43. Then 3 + 4 = 7 is free.

Topic: [Graphs and hashing](../../paper-2/unit-07/03-graphs-and-hashing.md)

</details>

**Q25.** *Topological order.* Which statements are true?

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

**Q26.** *Layer and unit.* Match each layer with the name of its unit.

| | List I | | List II |
|---|---|---|---|
| **A** | Transport | **I** | Frame |
| **B** | Network | **II** | Bit |
| **C** | Data link | **III** | Segment |
| **D** | Physical | **IV** | Packet |

Options:

- (A) A-III, B-IV, C-I, D-II
- (B) A-III, B-II, C-IV, D-I
- (C) A-II, B-IV, C-III, D-I
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(A)** A-III, B-IV, C-I, D-II

On the way down each layer packs the unit of the layer above.

Topic: [Network models](../../paper-2/unit-09/03-network-models.md)

</details>

**Q27.** *Opening and closing TCP.* Put the first messages of a TCP connection and its use in order.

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

**Q28.** *Switching.* Which statements are true?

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

**Q29.** *Hamming distance.* A code has smallest distance 7. How many wrong bits can it always correct?

- (A) 3
- (B) 6
- (C) 7
- (D) 4

<details><summary>Show answer</summary>

**(A)** 3

Correcting t errors needs distance 2t + 1. 2 × 3 + 1 = 7.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q30.** *Bit stuffing.* Read the assertion and the reason, then choose.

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

**Q32.** *Assembler directives.* Which one is a pseudo-instruction, which gives no machine code?

- (A) HLT
- (B) END
- (C) ADD
- (D) LDA

<details><summary>Show answer</summary>

**(B)** END

END and ORG only tell the assembler something.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

</details>

**Q33.** *Programs.* Match each program with its result.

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

**Q34.** *Range.* Which numbers fit into 10-bit two's complement?

- (A) −511 to 511
- (B) 0 to 1023
- (C) −512 to 512
- (D) −512 to 511

<details><summary>Show answer</summary>

**(D)** −512 to 511

−2⁹ to 2⁹ − 1. There is one more negative number than positive ones.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q35.** *Relocation.* A program was linked for address 0 and is loaded at 4000. An address in it says 120. Which address is really used?

- (A) 120
- (B) 3880
- (C) 4000
- (D) 4120

<details><summary>Show answer</summary>

**(D)** 4120

Relocation adds the start address.

Topic: [System software](../../paper-2/unit-05/01-system-software.md)

</details>

**Q36.** *Counting semaphore.* A semaphore starts at 6. Then 14 wait and 11 signal operations are done. What is its value?

- (A) 3
- (B) 5
- (C) 31
- (D) 1

<details><summary>Show answer</summary>

**(A)** 3

6 − 14 + 11 = 3.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q37.** *TLB time.* TLB search takes 10 ns, memory 100 ns, hit rate 90%, one-level page table. What is the average access time?

- (A) 111 ns
- (B) 110 ns
- (C) 210 ns
- (D) 120 ns

<details><summary>Show answer</summary>

**(D)** 120 ns

Hit: 10 + 100 = 110. Miss: 10 + 200 = 210. 0.9 × 110 + 0.1 × 210 = 120.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q38.** *Modes of transfer.* Match each mode with its behaviour.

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

**Q39.** *Real-time scheduling.* Two periodic tasks have (computation, period) = (25, 50) and (35, 80), with deadlines at the end of each period. On one preemptive processor

- (A) Rate monotonic meets all deadlines but EDF does not
- (B) EDF meets all deadlines but rate monotonic does not
- (C) Neither meets all deadlines
- (D) Both meet all deadlines

<details><summary>Show answer</summary>

**(B)** U = 0.5 + 0.4375 = 0.9375, which is at most 1, so EDF works. Under rate monotonic, task 2 gets only 25 + 5 = 30 of its 35 units before time 80.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q40.** *Distributed words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Location transparency | **I** | The user does not see where a file lies |
| **B** | Scalability | **II** | Several copies of the data |
| **C** | Fault tolerance | **III** | It goes on after a failure |
| **D** | Replication | **IV** | The system can grow |

Options:

- (A) A-I, B-II, C-III, D-IV
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-III, D-II

Copies help against failures, but they must be kept equal.

Topic: [Distributed systems](../../paper-2/unit-05/11-distributed-systems.md)

</details>

**Q41.** *Agile ideas.* Which are ideas of the Agile Manifesto?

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

**Q42.** *Reviews.* Read the assertion and the reason, then choose.

- **Assertion A:** Mistakes should be found as early as possible.
- **Reason R:** A mistake found late costs much more to repair.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

A wrong requirement can spoil design, code and tests.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q43.** *Good design.* Which are signs of a good design?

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

**Q44.** *Choosing a model.* Needs are clear and will not change, and the customer wants strict stages with documents. Which model fits best?

- (A) Extreme programming
- (B) Prototype
- (C) Spiral
- (D) Waterfall

<details><summary>Show answer</summary>

**(D)** Waterfall

Waterfall works when needs are fixed at the start.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q45.** *UML.* Match each diagram with its question.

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

**Q46.** *Models by key phrase.* Match.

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

**Q47.** *Hidden Markov model.* Which algorithm finds the most likely sequence of hidden states for a given series of observations?

- (A) Viterbi
- (B) Apriori
- (C) Forward
- (D) Baum-Welch

<details><summary>Show answer</summary>

**(A)** The forward algorithm gives the probability of the observations and Baum-Welch learns the parameters. Apriori finds frequent item sets.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

</details>

**Q48.** *Frequency reuse.* A system has 490 channels and groups of 7 cells. How many channels has one cell?

- (A) 7
- (B) 70
- (C) 35
- (D) 490

<details><summary>Show answer</summary>

**(B)** 70

490/7 = 70. The next group uses the same channels again.

Topic: [Mobile technology](../../paper-2/unit-09/07-mobile-technology.md)

</details>

**Q49.** *Handoff.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Hard handoff | **I** | Using the network of another company |
| **B** | Soft handoff | **II** | New link first, then break |
| **C** | Roaming | **III** | Break first, then make the new link |
| **D** | Cell | **IV** | Area of one base station |

Options:

- (A) A-I, B-III, C-II, D-IV
- (B) A-III, B-IV, C-I, D-II
- (C) A-III, B-II, C-I, D-IV
- (D) A-IV, B-III, C-I, D-II

<details><summary>Show answer</summary>

**(C)** A-III, B-II, C-I, D-IV

Soft handoff is typical of CDMA.

Topic: [Mobile technology](../../paper-2/unit-09/07-mobile-technology.md)

</details>

**Q50.** *Risk.* Which model looks at risk again in every round?

- (A) Spiral
- (B) Incremental
- (C) Waterfall
- (D) Prototype

<details><summary>Show answer</summary>

**(A)** Spiral

Each loop of the spiral has a step for risk analysis.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>
