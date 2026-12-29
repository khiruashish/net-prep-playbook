# November 2017, Paper 2: practice paper

[2017 past papers](../2017.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real November 2017, Paper 2 paper, so you can practise the same mix.

**Questions:** 50 | **Marks:** 100 (2 each, no negative marking) | **Suggested time:** 60 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Letters.* How many different arrangements has the word LEVEL?

- (A) 20
- (B) 60
- (C) 30
- (D) 120

<details><summary>Show answer</summary>

**(C)** 30

5!/(2! × 2!) = 120/4 = 30, because L and E each occur twice.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q2.** *Unknown base.* (34) in base b equals (22) in base 10. What is b?

- (A) 5
- (B) 7
- (C) 6
- (D) 8

<details><summary>Show answer</summary>

**(C)** 6

3b + 4 = 22, so b = 6.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q3.** *Equivalence relations.* How many equivalence relations are there on a set of 4 items?

- (A) 12
- (B) 15
- (C) 24
- (D) 16

<details><summary>Show answer</summary>

**(B)** 15

Each one is a way to cut the set into groups. The Bell numbers are 1, 2, 5, 15.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q4.** *Onto functions.* In how many ways can 5 different tasks go to 2 people if each person gets at least one?

- (A) 10
- (B) 25
- (C) 32
- (D) 30

<details><summary>Show answer</summary>

**(D)** 30

2⁵ − 2 = 30. The two cases where one person gets everything are removed.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q5.** *Spanning tree.* Edges: AB 3, AC 1, BC 2, BD 6, CD 5. What is the weight of the minimum spanning tree?

- (A) 8
- (B) 11
- (C) 9
- (D) 6

<details><summary>Show answer</summary>

**(A)** 8

Kruskal: AC 1, BC 2, skip AB (it closes a loop), CD 5. Total 8.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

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

**Q7.** *Base change.* The number (3F)₁₆ in octal is

- (A) 63
- (B) 37
- (C) 76
- (D) 77

<details><summary>Show answer</summary>

**(D)** 77

3F = 0011 1111 = 111 111 in groups of three = 77. In decimal it is 63.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q8.** *Simplify.* ¬(p → q) ∨ (p ∧ q) is equivalent to

- (A) p
- (B) p ∨ q
- (C) q
- (D) p → q

<details><summary>Show answer</summary>

**(A)** p

¬(p → q) is p ∧ ¬q. Together with p ∧ q this gives p ∧ (¬q ∨ q) = p.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q9.** *Quantifiers.* The letters stand for whole numbers (positive, negative or zero). Which are true?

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

**Q10.** *Full adder.* In a full adder the inputs are 1, 1 and 1. What are sum and carry?

- (A) 1 and 1
- (B) 0 and 0
- (C) 0 and 1
- (D) 1 and 0

<details><summary>Show answer</summary>

**(A)** 1 and 1

1 + 1 + 1 = 3 = 11 in binary.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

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

**Q12.** *Operators.* Which operators can **not** be overloaded in C++?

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

**Q13.** *Exceptions.* What happens if an exception is thrown and no catch fits?

- (A) The compiler reports an error
- (B) The exception is ignored
- (C) The program is ended by terminate()
- (D) The function is started again

<details><summary>Show answer</summary>

**(C)** The program is ended by terminate()

catch(…) at the end would accept every exception.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q14.** *Virtual call.* What does this program print?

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

**Q15.** *C++ streams.* A C++ program must keep the old contents of a text file and write new lines only at its end. Which mode of `ofstream` suits this directly?

- (A) `ios::trunc`
- (B) `ios::binary`
- (C) `ios::app`
- (D) `ios::in`

<details><summary>Show answer</summary>

**(C)** With `ios::app` every write goes to the end of the file. `ios::trunc` removes the old contents.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q16.** *WHERE or HAVING.* Which query lists departments with more than 10 workers?

- (A) `SELECT dept FROM emp HAVING dept > 10`
- (B) `SELECT dept FROM emp GROUP BY dept WHERE COUNT(*) > 10`
- (C) `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`
- (D) `SELECT dept FROM emp WHERE COUNT(*) > 10 GROUP BY dept`

<details><summary>Show answer</summary>

**(C)** `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`

WHERE tests single rows before grouping. HAVING tests groups.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q17.** *SQL families.* Match each command with its family.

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

**Q18.** *Attributes.* Match each kind of attribute with an example.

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

**Q19.** *Candidate keys.* R(P, Q, R, S) with P → Q, Q → P, P → R, R → S. How many candidate keys are there?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

P gives Q, R, S. Q gives P and then everything. R and S cannot give P, so the keys are P and Q.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q20.** *Removing things.* Match each command with its effect.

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

**Q21.** *Heap array.* A max-heap is stored as [50, 30, 40, 10, 20, 35]. After the largest item is removed, what is the array?

- (A) [40, 30, 20, 10, 35]
- (B) [40, 35, 30, 10, 20]
- (C) [40, 30, 35, 10, 20]
- (D) [35, 30, 40, 10, 20]

<details><summary>Show answer</summary>

**(C)** [40, 30, 35, 10, 20]

Put the last item, 35, at the top. Its larger child is 40, so they swap. 35 has no larger child now.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q22.** *Sorted input.* Read the assertion and the reason, then choose.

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

**Q23.** *Unique tree.* Read the assertion and the reason, then choose.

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

**Q24.** *Costs.* Match each method with its worst case.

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

**Q25.** *Rebuild from two orders.* Inorder is D B E A C F and preorder is A B D E C F. What is postorder?

- (A) D E B C F A
- (B) E D B F C A
- (C) D E B F C A
- (D) D B E F C A

<details><summary>Show answer</summary>

**(C)** D E B F C A

A is the root. Left part D B E has root B. Right part C F has root C with F on its right. Postorder: D E B, F C, A.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q26.** *Layer and device.* Match each device with the highest layer it normally uses.

| | List I | | List II |
|---|---|---|---|
| **A** | Repeater | **I** | Physical |
| **B** | Switch | **II** | Data link |
| **C** | Router | **III** | Application |
| **D** | Application gateway | **IV** | Network |

Options:

- (A) A-III, B-II, C-IV, D-I
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-II, C-IV, D-III
- (D) A-II, B-I, C-IV, D-III

<details><summary>Show answer</summary>

**(C)** A-I, B-II, C-IV, D-III

A switch reads MAC addresses, a router reads IP addresses.

Topic: [Network models](../../paper-2/unit-09/03-network-models.md)

</details>

**Q27.** *Utilisation.* A frame takes 2 ms to send and the one-way delay is 9 ms. ACK time is ignored. What is the efficiency of stop-and-wait?

- (A) 22%
- (B) 20%
- (C) 18%
- (D) 10%

<details><summary>Show answer</summary>

**(D)** 10%

One round lasts 2 + 2 × 9 = 20 ms and only 2 ms of it are used: 2/20 = 10%.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q28.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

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

**Q29.** *Layer and job.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | Session | **I** | Process-to-process delivery |
| **B** | Presentation | **II** | Dialogue control and sync points |
| **C** | Transport | **III** | Encryption and data format |
| **D** | Network | **IV** | Finding a route |

Options:

- (A) A-II, B-IV, C-III, D-I
- (B) A-IV, B-II, C-I, D-III
- (C) A-II, B-I, C-III, D-IV
- (D) A-II, B-III, C-I, D-IV

<details><summary>Show answer</summary>

**(D)** A-II, B-III, C-I, D-IV

Session and presentation do not exist as separate layers in TCP/IP.

Topic: [Network models](../../paper-2/unit-09/03-network-models.md)

</details>

**Q30.** *Direct and indirect delivery.* Host H sends a packet through router R to host K on another network, without NAT. In the frame leaving H, the destination addresses are

- (A) MAC of R and IP of R
- (B) MAC of R and IP of K
- (C) MAC of K and IP of R
- (D) MAC of K and IP of K

<details><summary>Show answer</summary>

**(B)** In indirect delivery the frame goes to the next hop, while the IP packet stays addressed to the final host.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q31.** *Programming the basic computer.* In Mano's basic computer, a loop that runs a fixed number of times usually stores a negative count and tests it with

- (A) BSA
- (B) CLA
- (C) STA
- (D) ISZ

<details><summary>Show answer</summary>

**(D)** ISZ (increment and skip if zero) adds 1 to the count and skips the branch back when it reaches 0. BSA calls a subroutine.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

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

**Q33.** *Counting states.* What is the smallest number of states of a complete DFA over {0, 1} for binary words whose number of 1s divides by 5?

- (A) 32
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(B)** 5

Only the remainder of the count of 1s matters: 0, 1, 2, 3 or 4. That is five states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q34.** *Ambiguous grammar.* Which grammar is ambiguous?

- (A) S → S + S ∣ a
- (B) S → aSa ∣ bSb ∣ c
- (C) S → aSb ∣ ε
- (D) S → aS ∣ b

<details><summary>Show answer</summary>

**(A)** S → S + S ∣ a

a + a + a has two parse trees. In the other grammars each word has only one.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q35.** *Parser ideas.* Match.

| | List I | | List II |
|---|---|---|---|
| **A** | LL(1) | **I** | Top-down, one symbol of look-ahead |
| **B** | Shift-reduce | **II** | One function for each variable |
| **C** | Recursive descent | **III** | Compares the strength of signs |
| **D** | Operator precedence | **IV** | Bottom-up with a stack |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-I, B-IV, C-II, D-III
- (C) A-I, B-III, C-IV, D-II
- (D) A-I, B-II, C-IV, D-III

<details><summary>Show answer</summary>

**(B)** A-I, B-IV, C-II, D-III

LL reads left to right and makes a **leftmost** derivation; LR makes a rightmost one backwards.

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q36.** *Lamport clock.* A process has the clock value 7 and receives a message with the time stamp 12. What is its new value?

- (A) 8
- (B) 12
- (C) 13
- (D) 20

<details><summary>Show answer</summary>

**(C)** 13

max(7, 12) + 1 = 13.

Topic: [Distributed systems](../../paper-2/unit-05/11-distributed-systems.md)

</details>

**Q37.** *Disk scheduling.* Which statements are true?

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

**Q38.** *FCFS.* The head is at track 40. Requests in order: 60, 20, 90. How far does the head move with FCFS?

- (A) 110
- (B) 120
- (C) 130
- (D) 90

<details><summary>Show answer</summary>

**(C)** 130

20 + 40 + 70 = 130.

Topic: [Storage and files](../../paper-2/unit-05/08-storage-and-files.md)

</details>

**Q39.** *Schedulers.* Match each scheduler with its job.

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

**Q40.** *Counting semaphore.* A semaphore starts at 6. Then 14 wait and 11 signal operations are done. What is its value?

- (A) 3
- (B) 5
- (C) 31
- (D) 1

<details><summary>Show answer</summary>

**(A)** 3

6 − 14 + 11 = 3.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q41.** *Prototype.* Read the assertion and the reason, then choose.

- **Assertion A:** A throw-away prototype should not simply become the final product.
- **Reason R:** It is often built quickly, with little care for quality and upkeep.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

Shortcuts that are fine for a trial are dangerous in a real product.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q42.** *Reverse engineering.* Which belong to reverse engineering?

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

**Q43.** *Agile ideas.* Which are ideas of the Agile Manifesto?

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

**Q44.** *Levels.* Match each test with its aim.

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

**Q45.** *Regression and others.* Which statements are true?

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

**Q46.** *Connections.* Match each network with its property.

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

**Q47.** *Scrum words.* Match each Scrum word with its meaning.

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

**Q48.** *Tasks of mining.* Match each task with a question.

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

**Q49.** *Kinds of clouds.* Match each kind with its users.

| | List I | | List II |
|---|---|---|---|
| **A** | Public | **I** | One organisation |
| **B** | Private | **II** | Several organisations with the same needs |
| **C** | Community | **III** | Everyone who pays |
| **D** | Hybrid | **IV** | Mix of private and public |

Options:

- (A) A-IV, B-I, C-III, D-II
- (B) A-III, B-I, C-IV, D-II
- (C) A-III, B-IV, C-I, D-II
- (D) A-III, B-I, C-II, D-IV

<details><summary>Show answer</summary>

**(D)** A-III, B-I, C-II, D-IV

A bank may keep customer data in a private part.

Topic: [Cloud and Internet of Things](../../paper-2/unit-09/08-cloud-and-internet-of-things.md)

</details>

**Q50.** *Amdahl.* 90% of a program can run in parallel. What is the speed-up with 9 processors?

- (A) 10
- (B) 8.1
- (C) 5
- (D) 9

<details><summary>Show answer</summary>

**(C)** 5

1/(0.1 + 0.9/9) = 1/0.2 = 5.

Topic: [Multiprocessors](../../paper-2/unit-02/12-multiprocessors.md)

</details>
