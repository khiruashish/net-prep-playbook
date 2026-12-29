# December 2025 (held January 2026): practice paper

[2025 past papers](../2025.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2025 (held January 2026) paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Fields.* Read the assertion and the reason, then choose.

- **Assertion A:** The integers with + and × form a field.
- **Reason R:** In a field every non-zero element has a multiplicative inverse.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

2 has no inverse among the integers, so they form only an integral domain.

Topic: [Group theory](../../paper-2/unit-01/05-group-theory.md)

</details>

**Q2.** *Integral domain.* Which ring is an integral domain but not a field?

- (A) All 2 × 2 real matrices
- (B) Z₇
- (C) Z₆
- (D) The integers Z

<details><summary>Show answer</summary>

**(D)** In Z, ab = 0 forces a = 0 or b = 0, but 2 has no inverse. Z₆ has zero divisors (2·3 = 0), Z₇ is a field, and matrix multiplication is not commutative and has zero divisors.

Topic: [Group theory](../../paper-2/unit-01/05-group-theory.md)

</details>

**Q3.** *Lagrange.* A group has 24 elements. Which can **not** be the size of a subgroup?

- (A) 9
- (B) 12
- (C) 8
- (D) 6

<details><summary>Show answer</summary>

**(A)** 9

The size of a subgroup must divide 24.

Topic: [Group theory](../../paper-2/unit-01/05-group-theory.md)

</details>

**Q4.** *Transitive closure.* Read the assertion and the reason, then choose.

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

**Q5.** *Tautologies.* Which formulas are always true?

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

**Q6.** *Rules of inference.* Match each name with its pattern.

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

**Q7.** *Cut-set.* In a connected graph, the number of edges common to a cut-set and a circuit is always

- (A) Odd
- (B) At least two
- (C) Exactly one
- (D) Even

<details><summary>Show answer</summary>

**(D)** A circuit that crosses from one side to the other must come back, so it crosses an even number of times. The number may be zero.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q8.** *Linked lists.* Which take constant time?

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

**Q9.** *XOR facts.* Which are true?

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

**Q10.** *Methods.* Match each problem with its usual method.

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

**Q11.** *Homogeneous coordinates.* Read the assertion and the reason, then choose.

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

**Q13.** *Bézier curves.* Which are true?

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

**Q14.** *Exceptions.* What happens if an exception is thrown and no catch fits?

- (A) The compiler reports an error
- (B) The exception is ignored
- (C) The program is ended by terminate()
- (D) The function is started again

<details><summary>Show answer</summary>

**(C)** The program is ended by terminate()

catch(…) at the end would accept every exception.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q15.** *Scope.* x is 1 globally. p() prints x. q() declares its own x = 2 and calls p(). What is printed with static and with dynamic scope?

- (A) 1 and 1
- (B) 2 and 2
- (C) 2 and 1
- (D) 1 and 2

<details><summary>Show answer</summary>

**(D)** 1 and 2

Static scope looks at the place where p is written. Dynamic scope looks at who called p.

Topic: [Data types and control](../../paper-2/unit-03/02-data-types-and-control.md)

</details>

**Q16.** *Servlet life.* Put the calls in the life of a servlet in order.

- **A.** service()
- **B.** init()
- **C.** destroy()
- **D.** doGet() or doPost()

Options:

- (A) D, A, B, C
- (B) B, D, A, C
- (C) B, A, D, C
- (D) B, C, A, D

<details><summary>Show answer</summary>

**(C)** B, A, D, C

init and destroy happen only once. service runs for each request.

Topic: [Web programming](../../paper-2/unit-03/06-web-programming.md)

</details>

**Q17.** *C++ streams.* A C++ program must keep the old contents of a text file and write new lines only at its end. Which mode of `ofstream` suits this directly?

- (A) `ios::trunc`
- (B) `ios::binary`
- (C) `ios::app`
- (D) `ios::in`

<details><summary>Show answer</summary>

**(C)** With `ios::app` every write goes to the end of the file. `ios::trunc` removes the old contents.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q18.** *3D clipping.* How many bits does a region code need when the Cohen-Sutherland method is extended to three dimensions?

- (A) 8
- (B) 6
- (C) 4
- (D) 9

<details><summary>Show answer</summary>

**(B)** Four bits cover left, right, bottom and top. Two more are needed for near and far.

Topic: [3-D graphics](../../paper-2/unit-03/09-3-d-graphics.md)

</details>

**Q19.** *Bezier surface.* A Bezier surface patch uses a 4 × 5 grid of control points. Its degrees in the two directions are

- (A) 4 and 5
- (B) 2 and 3
- (C) 3 and 4
- (D) 5 and 6

<details><summary>Show answer</summary>

**(C)** A direction with n + 1 control points gives degree n.

Topic: [3-D graphics](../../paper-2/unit-03/09-3-d-graphics.md)

</details>

**Q20.** *Virtual call.* What does this program print?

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

**Q21.** *Algebra signs.* Match each operation with its result.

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

**Q22.** *ACID.* Match each property with its meaning.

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

**Q23.** *Warehouse words.* Match each word with its meaning.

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

**Q24.** *MapReduce.* In a word-count job, the main benefit of a combiner is that it

- (A) Reduces the data sent from map tasks to reduce tasks
- (B) Removes the need for reduce tasks
- (C) Restarts failed map tasks
- (D) Sorts the input files before mapping

<details><summary>Show answer</summary>

**(A)** It adds counts locally on the map side, so fewer pairs cross the network.

Topic: [Big data and NoSQL](../../paper-2/unit-04/09-big-data-and-nosql.md)

</details>

**Q25.** *Conflict.* Which pair of operations is **in conflict**?

- (A) T1 writes X, T2 writes Y
- (B) T1 reads X, T1 writes X
- (C) T1 reads X, T2 reads X
- (D) T1 reads X, T2 writes X

<details><summary>Show answer</summary>

**(D)** T1 reads X, T2 writes X

There must be different transactions, the same item and at least one write.

Topic: [Transactions and concurrency](../../paper-2/unit-04/05-transactions-and-concurrency.md)

</details>

**Q26.** *HDFS.* A 500 MB file is stored in HDFS with a block size of 128 MB and a replication factor of 3. The total number of block replicas is

- (A) 15
- (B) 12
- (C) 4
- (D) 3

<details><summary>Show answer</summary>

**(B)** 500/128 needs 4 blocks (the last one is partly full), and 4 × 3 = 12.

Topic: [Big data and NoSQL](../../paper-2/unit-04/09-big-data-and-nosql.md)

</details>

**Q27.** *Dense and sparse.* Read the assertion and the reason, then choose.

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

**Q28.** *WHERE or HAVING.* Which query lists departments with more than 10 workers?

- (A) `SELECT dept FROM emp HAVING dept > 10`
- (B) `SELECT dept FROM emp GROUP BY dept WHERE COUNT(*) > 10`
- (C) `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`
- (D) `SELECT dept FROM emp WHERE COUNT(*) > 10 GROUP BY dept`

<details><summary>Show answer</summary>

**(C)** `SELECT dept FROM emp GROUP BY dept HAVING COUNT(*) > 10`

WHERE tests single rows before grouping. HAVING tests groups.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q29.** *UML.* Match each diagram with its question.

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

**Q30.** *Linux.* Which are true?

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

**Q31.** *Real-time scheduling.* Two periodic tasks have (computation, period) = (25, 50) and (35, 80), with deadlines at the end of each period. On one preemptive processor

- (A) Rate monotonic meets all deadlines but EDF does not
- (B) EDF meets all deadlines but rate monotonic does not
- (C) Neither meets all deadlines
- (D) Both meet all deadlines

<details><summary>Show answer</summary>

**(B)** U = 0.5 + 0.4375 = 0.9375, which is at most 1, so EDF works. Under rate monotonic, task 2 gets only 25 + 5 = 30 of its 35 units before time 80.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q32.** *Thrashing.* Read the assertion and the reason, then choose.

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

**Q33.** *File allocation.* Match each method with its main property.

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

**Q34.** *Kinds of systems.* Match each system with its aim.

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

**Q35.** *Context switch.* Read the assertion and the reason, then choose.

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

**Q36.** *System call.* Put the steps in order.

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

**Q37.** *B-star tree.* Apart from the root, the nodes of a B\* tree are kept at least about

- (A) Completely full
- (B) Three quarters full
- (C) Half full
- (D) Two thirds full

<details><summary>Show answer</summary>

**(D)** A full node first shares keys with a sibling. Two full nodes are then split into three.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q38.** *Loops.* for (i = 1; i &lt;= n; i = i \* 2) for (j = 0; j &lt; n; j++) work(); How often does work() run?

- (A) About log n times
- (B) About 2n times
- (C) About n² times
- (D) About n log n times

<details><summary>Show answer</summary>

**(D)** About n log n times

The outer loop doubles i, so it runs log n times. The inner loop always runs n times.

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q39.** *B-tree.* What is the largest number of keys in a B-tree of order 4 (at most 4 children) and height 2, with the root at height 0?

- (A) 255
- (B) 21
- (C) 64
- (D) 63

<details><summary>Show answer</summary>

**(D)** There are 1 + 4 + 16 = 21 nodes with 3 keys each. That is also 4³ − 1.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q40.** *Binary search.* How many comparisons with items does binary search need at most in a sorted list of 1000 items?

- (A) 500
- (B) 10
- (C) 100
- (D) 9

<details><summary>Show answer</summary>

**(B)** 10

2⁹ = 512 is too small, and 2¹⁰ = 1024 is enough.

Topic: [Searching and sorting](../../paper-2/unit-07/05-searching-and-sorting.md)

</details>

**Q41.** *Notation.* Which are true?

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

**Q42.** *Which method.* A graph has some **negative** edges but no negative loop. Which method finds the shortest paths from one start?

- (A) Breadth-first search
- (B) Dijkstra
- (C) Bellman-Ford
- (D) Prim

<details><summary>Show answer</summary>

**(C)** Bellman-Ford

Dijkstra fixes a distance too early when a later edge can be negative.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q43.** *Topological order.* Which statements are true?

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

**Q44.** *Kruskal.* Put the steps in order.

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

**Q45.** *Structures.* Match each method with its helper.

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

**Q46.** *Fractional knapsack.* The capacity is 10 kg. Items (value, weight): (60, 5), (40, 4), (30, 6). What is the best value if parts are allowed?

- (A) 130
- (B) 100
- (C) 90
- (D) 105

<details><summary>Show answer</summary>

**(D)** 105

Values for 1 kg: 12, 10, 5. Take 5 kg + 4 kg + 1 kg: 60 + 40 + 5.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q47.** *0/1 knapsack.* The capacity is 7 kg. Items (value, weight): (10, 3), (13, 4), (18, 6). What is the best value if items cannot be cut?

- (A) 28
- (B) 23
- (C) 18
- (D) 31

<details><summary>Show answer</summary>

**(B)** 23

3 kg + 4 kg fit exactly: 10 + 13 = 23.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q48.** *Running times.* Match each method with its time for V nodes and E edges.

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

**Q49.** *Regular expression.* Which expression describes all words over {a, b} that contain **no** two a's side by side?

- (A) (a + b)\*bb(a + b)\*
- (B) (ab + ba)\*
- (C) (b + ab)\*
- (D) (b + ab)\*(a + ε)

<details><summary>Show answer</summary>

**(D)** (b + ab)\*(a + ε)

Every a must be followed by b, except perhaps the last one. (b + ab)\* alone misses words that end in a, such as "a".

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q50.** *Parser power.* Order these parsers from weakest to strongest.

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

**Q51.** *Linear grammars.* The grammar S → aA, A → Sb \| b generates

- (A) a⁺b⁺, which is regular
- (B) {aⁿbⁿ : n ≥ 1}, which is not regular
- (C) {aⁿbⁿ : n ≥ 0}, which is not regular
- (D) {aⁿbⁿ : n ≥ 1}, which is regular

<details><summary>Show answer</summary>

**(B)** S gives aSb or ab. Mixing right-linear and left-linear rules can leave the class of regular languages.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q52.** *Complement.* L and its complement are both recursively enumerable. Then L is

- (A) Not recursive
- (B) Regular
- (C) Recursive
- (D) Context-free

<details><summary>Show answer</summary>

**(C)** Recursive

Run both machines side by side. One of them must say yes, so there is always an answer.

Topic: [Turing machines](../../paper-2/unit-08/04-turing-machines.md)

</details>

**Q53.** *Not regular.* Which language is **not** regular?

- (A) Words that begin and end with the same letter
- (B) Words with equal numbers of a's and b's
- (C) Words whose length divides by 7
- (D) {aⁿbᵐ ∣ n, m ≥ 0}

<details><summary>Show answer</summary>

**(B)** Words with equal numbers of a's and b's

Comparing two counts without a limit needs unlimited memory. The other three need only a fixed number of states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q54.** *Closure.* L and M are regular. Which languages must be regular too?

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

**Q55.** *Finite languages.* Read the assertion and the reason, then choose.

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

**Q56.** *Which are context-free?.* Which languages are context-free?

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

**Q57.** *FIRST.* S → AB, A → a ∣ ε, B → b ∣ c. What is FIRST(S)?

- (A) {a, b, c, ε}
- (B) {a, ε}
- (C) {a, b, c}
- (D) {b, c}

<details><summary>Show answer</summary>

**(C)** {a, b, c}

A can vanish, so B's first letters count too. B cannot vanish, so ε is not in FIRST(S).

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q58.** *Chomsky's families.* Order from smallest to largest.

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

**Q59.** *From the user to the cable.* Order the OSI layers from top to bottom.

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

**Q60.** *Transfer.* How long does it take to **send out** a file of 2 MB (16 million bits) at 8 Mbps?

- (A) 16 s
- (B) 0.25 s
- (C) 4 s
- (D) 2 s

<details><summary>Show answer</summary>

**(D)** 2 s

16/8 = 2. The travel time of the signal would be added.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q61.** *Utilisation.* A frame takes 2 ms to send and the one-way delay is 9 ms. ACK time is ignored. What is the efficiency of stop-and-wait?

- (A) 22%
- (B) 20%
- (C) 18%
- (D) 10%

<details><summary>Show answer</summary>

**(D)** 10%

One round lasts 2 + 2 × 9 = 20 ms and only 2 ms of it are used: 2/20 = 10%.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q62.** *Changing the signal.* Match each word with its change.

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

**Q63.** *Two kinds of keys.* Read the assertion and the reason, then choose.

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

**Q64.** *CSMA/CD.* Put the actions of a station in order when a clash happens.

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

**Q65.** *Subnet mask.* A class B network must be cut into at least 50 subnets, each as large as possible. Which mask fits?

- (A) 255.255.254.0
- (B) 255.255.248.0
- (C) 255.255.240.0
- (D) 255.255.252.0

<details><summary>Show answer</summary>

**(D)** 255.255.252.0

50 subnets need 6 bits, because 2⁵ = 32 is too few and 2⁶ = 64 is enough. 16 + 6 = 22 one-bits, and the third byte is 11111100 = 252.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q66.** *Layer and unit.* Match each layer with the name of its unit.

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

**Q67.** *CSMA/CD frame.* The speed is 100 Mbps and the largest one-way delay is 4 µs. What is the smallest frame?

- (A) 1600 bits
- (B) 400 bits
- (C) 200 bits
- (D) 800 bits

<details><summary>Show answer</summary>

**(D)** 800 bits

The sender must still be sending when a clash comes back: 2 × 4 µs × 100 Mbps = 800 bits.

Topic: [Functions of the layers](../../paper-2/unit-09/04-functions-of-the-layers.md)

</details>

**Q68.** *Decibel.* A signal goes from 10 mW to 0.1 mW. What is the loss?

- (A) 2 dB
- (B) 20 dB
- (C) 10 dB
- (D) 100 dB

<details><summary>Show answer</summary>

**(B)** 20 dB

10 × log₁₀(100) = 20.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q69.** *Planning words.* Match each word with its meaning.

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

**Q70.** *Resolution proof.* Put the steps in order.

- **A.** Write everything in logic
- **B.** Add the opposite of the goal
- **C.** Resolve until the empty clause appears
- **D.** Change it to clauses

Options:

- (A) A, D, C, B
- (B) C, A, B, D
- (C) D, B, A, C
- (D) A, D, B, C

<details><summary>Show answer</summary>

**(D)** A, D, B, C

The empty clause is a contradiction, so the goal must be true.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q71.** *Closure.* The family of context-free languages is closed under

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

**Q72.** *Turing test.* In the Turing test, a machine passes if

- (A) it wins a game of chess
- (B) it calculates faster than a human
- (C) a person cannot tell it from a human in conversation
- (D) it knows all facts

<details><summary>Show answer</summary>

**(C)** a person cannot tell it from a human in conversation

It tests behaviour, not consciousness.

Topic: [Approaches to AI](../../paper-2/unit-10/01-approaches-to-ai.md)

</details>

**Q73.** *One training round.* Put the steps of backpropagation in order.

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

**Q74.** *Learning rate.* Read the assertion and the reason, then choose.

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

**Q75.** *Knowledge sharing.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Ontology | **I** | Shared meaning of terms |
| **B** | KQML | **II** | Brings agents together |
| **C** | RDF | **III** | Language for messages between agents |
| **D** | Broker | **IV** | Facts as subject, predicate and object |

Options:

- (A) A-III, B-I, C-IV, D-II
- (B) A-I, B-III, C-IV, D-II
- (C) A-II, B-III, C-I, D-IV
- (D) A-I, B-II, C-III, D-IV

<details><summary>Show answer</summary>

**(B)** A-I, B-III, C-IV, D-II

FIPA ACL is another language for messages.

Topic: [Multi-agent systems](../../paper-2/unit-10/06-multi-agent-systems.md)

</details>

**Q76.** *Bigram.* "tea" occurs 40 times and "tea shop" 10 times in a text. What is P(shop given tea)?

- (A) 0.40
- (B) 0.10
- (C) 0.25
- (D) 4

<details><summary>Show answer</summary>

**(C)** 0.25

10/40.

Topic: [Natural language processing](../../paper-2/unit-10/05-natural-language-processing.md)

</details>

**Q77.** *Tasks.* Which are tasks of language processing?

- **A.** Translation
- **B.** Finding names in a text
- **C.** Compressing pictures
- **D.** Judging whether a review is positive

Options:

- (A) A, B and C only
- (B) B only
- (C) A, C and D only
- (D) A, B and D only

<details><summary>Show answer</summary>

**(D)** A, B and D only

The last one is called sentiment analysis.

Topic: [Natural language processing](../../paper-2/unit-10/05-natural-language-processing.md)

</details>

**Q78.** *XOR.* Why can one perceptron not learn XOR?

- (A) The learning rate is too small
- (B) XOR needs negative inputs
- (C) No single straight line separates the two classes
- (D) XOR has too many inputs

<details><summary>Show answer</summary>

**(C)** No single straight line separates the two classes

(0,1) and (1,0) are on one side, (0,0) and (1,1) on the other. One hidden layer solves it.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q79.** *Backpropagation.* An output unit with sigmoid activation gives y = 0.8 for the target t = 1. Its error term δ = (t − y)·y·(1 − y) is

- (A) 0.032
- (B) 0.16
- (C) 0.2
- (D) 0.04

<details><summary>Show answer</summary>

**(A)** 0.2 × 0.8 × 0.2 = 0.032.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q80.** *Networks.* Match each network with its idea.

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

**Q81.** *Clauses.* Which of these are Horn clauses?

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

**Q82.** *Registers.* Match each register with its content.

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

**Q83.** *RISC.* Which fit a RISC processor?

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

**Q84.** *Direct and indirect delivery.* Host H sends a packet through router R to host K on another network, without NAT. In the frame leaving H, the destination addresses are

- (A) MAC of R and IP of R
- (B) MAC of R and IP of K
- (C) MAC of K and IP of R
- (D) MAC of K and IP of K

<details><summary>Show answer</summary>

**(B)** In indirect delivery the frame goes to the next hop, while the IP packet stays addressed to the final host.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q85.** *Stalls.* The ideal CPI is 1. 25% of the instructions are loads, and 40% of the loads cause 1 stall. What is the real CPI?

- (A) 1.65
- (B) 1.10
- (C) 1.40
- (D) 1.25

<details><summary>Show answer</summary>

**(B)** 1.10

0.25 × 0.4 × 1 = 0.1 extra.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q86.** *Design patterns.* Match each pattern with its idea.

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

**Q87.** *Testing order.* Put these in the usual order.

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

**Q88.** *Levels.* Match each test with its aim.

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

**Q89.** *Worst coupling.* Module A changes a variable **inside** module B directly. Which coupling is this?

- (A) Control
- (B) Stamp
- (C) Common
- (D) Content

<details><summary>Show answer</summary>

**(D)** Content

Content coupling is the strongest and the worst.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q90.** *Models by key phrase.* Match.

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

**Q91.** *COCOMO modes.* Match each mode with its project.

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

**Q92.** *Brooks's law.* Adding people to a late project makes it later, because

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

**Q93.** *Timeline chart.* On a timeline (Gantt) chart, a diamond usually marks

- (A) A decision
- (B) A risk
- (C) A milestone
- (D) A task on the critical path

<details><summary>Show answer</summary>

**(C)** Bars show tasks over the calendar. In a flowchart, a diamond is a decision.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q94.** *Function points.* A project has 80 function points and the team makes 5 a week. How long does it take?

- (A) 13 weeks
- (B) 20 weeks
- (C) 16 weeks
- (D) 400 weeks

<details><summary>Show answer</summary>

**(C)** 16 weeks

80/5 = 16.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q95.** *Earned value.* BCWP is ₹90,000 and ACWP is ₹1,00,000. What is the cost performance index?

- (A) 1.90
- (B) 1.11
- (C) 0.10
- (D) 0.90

<details><summary>Show answer</summary>

**(D)** 0.90

90/100 = 0.9: below 1, so the project is too dear.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q96.** *Modes of transfer.* Match each mode with its behaviour.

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

**Q97.** *Cycle stealing.* In cycle stealing the DMA controller

- (A) reads the registers of the CPU
- (B) changes the clock speed
- (C) takes the bus for one memory cycle at a time
- (D) stops the CPU for the whole transfer

<details><summary>Show answer</summary>

**(C)** takes the bus for one memory cycle at a time

Taking the bus for a whole block is called **burst mode**.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q98.** *Serial line.* A line runs at 9600 baud. Each character uses 1 start bit, 8 data bits and 1 stop bit. How many characters pass in a second?

- (A) 1200
- (B) 1066
- (C) 9600
- (D) 960

<details><summary>Show answer</summary>

**(D)** 960

9600/10 = 960.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q99.** *Serial communication.* An asynchronous line runs at 19,200 baud with 1 start bit, 7 data bits, 1 parity bit and 1 stop bit. The maximum rate in characters per second is

- (A) 19200
- (B) 2400
- (C) 2743
- (D) 1920

<details><summary>Show answer</summary>

**(D)** Each character needs 1 + 7 + 1 + 1 = 10 bits, and 19,200/10 = 1920.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q100.** *Interrupts.* Which are true?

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
