# December 2019: practice paper

[2019 past papers](../2019.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real December 2019 paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. All of them match the topic of the real question.

## Questions

**Q1.** *Methods.* Match each problem with its usual method.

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

**Q2.** *Crashing a project.* A project has one critical path. Two of its activities can be shortened: P at ₹300 a day and Q at ₹200 a day (Q by up to 3 days). Indirect cost is ₹250 a day. No other path becomes critical. If the project is shortened by 2 days at the least cost, total cost

- (A) Falls by ₹100
- (B) Falls by ₹500
- (C) Rises by ₹100
- (D) Rises by ₹400

<details><summary>Show answer</summary>

**(A)** Shorten the cheaper activity Q: extra direct cost 2 × 200 = ₹400. Indirect cost saved 2 × 250 = ₹500. Net saving ₹100.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q3.** *Simplify.* AB + AB′ + A′B simplifies to

- (A) A
- (B) A′ + B′
- (C) A + B
- (D) AB

<details><summary>Show answer</summary>

**(C)** A + B

AB + AB′ = A. Then A + A′B = A + B.

Topic: [Logic gates and Boolean algebra](../../paper-2/unit-02/01-logic-gates-and-boolean-algebra.md)

</details>

**Q4.** *Relation "divides".* On the positive whole numbers, "a divides b" is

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

**Q5.** *Transitive closure.* Read the assertion and the reason, then choose.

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

**Q6.** *Unique tree.* Read the assertion and the reason, then choose.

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

**Q7.** *Handshaking.* A simple graph has the degrees 4, 3, 3, 2, 2, 2. How many edges has it?

- (A) 6
- (B) 8
- (C) 16
- (D) 9

<details><summary>Show answer</summary>

**(B)** 8

The sum 16 counts each edge twice.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q8.** *Reflexive and symmetric.* How many relations on 4 items are both reflexive and symmetric?

- (A) 64
- (B) 16
- (C) 1024
- (D) 4096

<details><summary>Show answer</summary>

**(A)** 64

The 4 pairs (x, x) must be there. The other 6 unordered pairs are free: 2⁶ = 64.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q9.** *Pipeline time.* A pipeline has 6 stages of 5 ns each. How long do 95 instructions take without stalls?

- (A) 500 ns
- (B) 505 ns
- (C) 475 ns
- (D) 2850 ns

<details><summary>Show answer</summary>

**(A)** 500 ns

(6 + 95 − 1) × 5 = 500.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q10.** *RISC.* Which fit a RISC processor?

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

**Q11.** *Two kinds of microcode.* Match each with its property.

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

**Q12.** *Range.* Which numbers fit into 10-bit two's complement?

- (A) −511 to 511
- (B) 0 to 1023
- (C) −512 to 512
- (D) −512 to 511

<details><summary>Show answer</summary>

**(D)** −512 to 511

−2⁹ to 2⁹ − 1. There is one more negative number than positive ones.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q13.** *Registers.* Match each register with its content.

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

**Q14.** *Loop and ++.* What does this program print?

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

**Q15.** *C++ streams.* A C++ program must keep the old contents of a text file and write new lines only at its end. Which mode of `ofstream` suits this directly?

- (A) `ios::trunc`
- (B) `ios::binary`
- (C) `ios::app`
- (D) `ios::in`

<details><summary>Show answer</summary>

**(C)** With `ios::app` every write goes to the end of the file. `ios::trunc` removes the old contents.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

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

**Q17.** *Order matters.* The point (1, 0) is first moved by (2, 0) and then turned by 90° anticlockwise about the origin. Where is it?

- (A) (3, 0)
- (B) (−3, 0)
- (C) (2, 1)
- (D) (0, 3)

<details><summary>Show answer</summary>

**(D)** (0, 3)

After the move it is at (3, 0). The turn gives (0, 3). In the other order it would be (2, 1).

Topic: [2-D geometry and viewing](../../paper-2/unit-03/08-2-d-geometry-and-viewing.md)

</details>

**Q18.** *Window to viewport.* The window goes from 0 to 10 and the viewport from 100 to 300 in x. Where does x = 4 land?

- (A) 180
- (B) 220
- (C) 80
- (D) 140

<details><summary>Show answer</summary>

**(A)** 180

100 + 4 × 200/10 = 180.

Topic: [2-D geometry and viewing](../../paper-2/unit-03/08-2-d-geometry-and-viewing.md)

</details>

**Q19.** *Midpoint ellipse.* For an ellipse with rx = 8 and ry = 6, centred at the origin, the initial decision parameter of region 1 in the midpoint algorithm is

- (A) 52
- (B) −400
- (C) −348
- (D) −332

<details><summary>Show answer</summary>

**(D)** p₀ = ry² − rx²·ry + rx²/4 = 36 − 384 + 16 = −332.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q20.** *Query processing.* Put the steps in order.

- **A.** Choose a cheap plan
- **B.** Turn it into relational algebra
- **C.** Run the plan
- **D.** Parse and check the query

Options:

- (A) C, B, A, D
- (B) A, B, C, D
- (C) D, B, A, C
- (D) D, A, B, C

<details><summary>Show answer</summary>

**(C)** D, B, A, C

The third step is the work of the optimiser.

Topic: [Query processing and optimization](../../paper-2/unit-04/06-query-processing-and-optimization.md)

</details>

**Q21.** *Attributes.* Match each kind of attribute with an example.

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

**Q22.** *Count.* Column bonus holds 100, NULL, 300, NULL, 200. What do COUNT(\*) and AVG(bonus) give?

- (A) 3 and 120
- (B) 5 and 200
- (C) 3 and 200
- (D) 5 and 120

<details><summary>Show answer</summary>

**(B)** 5 and 200

COUNT(\*) counts rows. AVG leaves out NULLs: 600/3 = 200.

Topic: [SQL](../../paper-2/unit-04/03-sql.md)

</details>

**Q23.** *Tables from an ER diagram.* Two entity sets E and F are linked by a many-to-many relationship that has one attribute. What is the smallest number of tables?

- (A) 1
- (B) 4
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

One table for E, one for F and one for the relationship, which holds both keys and its attribute.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q24.** *Counting semaphore.* A semaphore starts at 6. Then 14 wait and 11 signal operations are done. What is its value?

- (A) 3
- (B) 5
- (C) 31
- (D) 1

<details><summary>Show answer</summary>

**(A)** 3

6 − 14 + 11 = 3.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q25.** *Steganography.* Hiding a message in the least significant bits of an image so that nobody suspects it is

- (A) Steganography
- (B) A digital signature
- (C) Hashing
- (D) Symmetric encryption

<details><summary>Show answer</summary>

**(A)** Steganography hides that a message exists. Encryption hides only its meaning.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q26.** *Commands.* Match each UNIX command with its use.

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

**Q27.** *Address translation.* Pages have 1000 bytes. Page 3 is in frame 7. Where is logical address 3250?

- (A) 10250
- (B) 3725
- (C) 7250
- (D) 7325

<details><summary>Show answer</summary>

**(C)** 7250

3250 is page 3, offset 250. Frame 7 starts at 7000.

Topic: [Memory management](../../paper-2/unit-05/07-memory-management.md)

</details>

**Q28.** *Recovery.* Which is a way to **recover** from a deadlock?

- (A) End one of the processes
- (B) Number the resources
- (C) Use the Banker's algorithm
- (D) Ask for all resources at the start

<details><summary>Show answer</summary>

**(A)** End one of the processes

The Banker's algorithm avoids and the other two prevent a deadlock.

Topic: [Deadlocks](../../paper-2/unit-05/06-deadlocks.md)

</details>

**Q29.** *Ways to talk.* Match each way of communication with its fact.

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

**Q30.** *Methods.* Match each method with its typical problem.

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

**Q31.** *Kernel structures.* Which are true?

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

**Q32.** *HTML.* Match each tag with its use.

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

**Q33.** *Design patterns.* Match each pattern with its idea.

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

**Q34.** *Timeline chart.* On a timeline (Gantt) chart, a diamond usually marks

- (A) A decision
- (B) A risk
- (C) A milestone
- (D) A task on the critical path

<details><summary>Show answer</summary>

**(C)** Bars show tasks over the calendar. In a flowchart, a diamond is a decision.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q35.** *Parallel algorithms.* An algorithm has work W = 1000 and depth D = 20. The bound that Brent's theorem gives for its time on 50 processors is

- (A) 1000
- (B) 50
- (C) 20
- (D) 40

<details><summary>Show answer</summary>

**(D)** T ≤ W/p + D = 1000/50 + 20 = 40.

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

</details>

**Q36.** *Bipartite.* Which graph is bipartite?

- (A) A cycle with 5 vertices
- (B) K₄
- (C) A cycle with 8 vertices
- (D) K₃

<details><summary>Show answer</summary>

**(C)** A cycle with 8 vertices

A graph is bipartite exactly when it has no cycle of odd length.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q37.** *Uses.* Match each structure with a use.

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

**Q38.** *Search tree shapes.* How many different binary search trees can store the keys 1, 2, 3, 4?

- (A) 14
- (B) 5
- (C) 16
- (D) 24

<details><summary>Show answer</summary>

**(A)** 14

C(8, 4)/5 = 70/5 = 14.

Topic: [Trees](../../paper-2/unit-07/02-trees.md)

</details>

**Q39.** *Subtract and conquer.* T(n) = T(n − 1) + n with T(1) = 1. What is T(10)?

- (A) 55
- (B) 100
- (C) 45
- (D) 20

<details><summary>Show answer</summary>

**(A)** 55

1 + 2 + … + 10 = 55, in general n(n + 1)/2.

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q40.** *Dijkstra.* Roads: S–A 4, S–B 1, B–A 2, A–C 5, B–C 8. What is the shortest distance from S to C?

- (A) 8
- (B) 9
- (C) 7
- (D) 10

<details><summary>Show answer</summary>

**(A)** 8

S–B–A–C = 1 + 2 + 5 = 8. S–B–C is 9 and S–A–C is 9.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q41.** *Structures.* Match each method with its helper.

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

**Q42.** *Fast Fourier transform.* Two polynomials of degree n in coefficient form can be multiplied through the FFT in

- (A) Θ(n²)
- (B) Θ(n)
- (C) Θ(n log n)
- (D) Θ(n² log n)

<details><summary>Show answer</summary>

**(C)** Two transforms, a pointwise product in Θ(n) and one inverse transform. The simple method takes Θ(n²).

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

</details>

**Q43.** *CNF steps.* A grammar is in Chomsky normal form. How many rule steps make a word of length 6?

- (A) 5
- (B) 12
- (C) 11
- (D) 6

<details><summary>Show answer</summary>

**(C)** 11

n − 1 = 5 steps make the variables and n = 6 steps make the letters: 2n − 1 = 11.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q44.** *Language of a grammar.* S → aSbb ∣ ε generates

- (A) {aⁿbⁿ ∣ n ≥ 0}
- (B) (abb)\*
- (C) {a²ⁿbⁿ ∣ n ≥ 0}
- (D) {aⁿb²ⁿ ∣ n ≥ 0}

<details><summary>Show answer</summary>

**(D)** {aⁿb²ⁿ ∣ n ≥ 0}

Every step puts one a on the left and two b's on the right.

Topic: [Context-free languages](../../paper-2/unit-08/03-context-free-languages.md)

</details>

**Q45.** *Linear grammars.* The grammar S → aA, A → Sb \| b generates

- (A) a⁺b⁺, which is regular
- (B) {aⁿbⁿ : n ≥ 1}, which is not regular
- (C) {aⁿbⁿ : n ≥ 0}, which is not regular
- (D) {aⁿbⁿ : n ≥ 1}, which is regular

<details><summary>Show answer</summary>

**(B)** S gives aSb or ab. Mixing right-linear and left-linear rules can leave the class of regular languages.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q46.** *Not regular.* Which language is **not** regular?

- (A) Words that begin and end with the same letter
- (B) Words with equal numbers of a's and b's
- (C) Words whose length divides by 7
- (D) {aⁿbᵐ ∣ n, m ≥ 0}

<details><summary>Show answer</summary>

**(B)** Words with equal numbers of a's and b's

Comparing two counts without a limit needs unlimited memory. The other three need only a fixed number of states.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q47.** *Automata and languages.* Match each machine with its language family.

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

**Q48.** *Which are context-free?.* Which languages are context-free?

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

**Q49.** *Cleaning a grammar.* Put the safe order of cleaning a grammar for CNF.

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

**Q50.** *Grammar types.* Match each type with the shape of its rules.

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

**Q51.** *Halting.* Read the assertion and the reason, then choose.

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

**Q52.** *Post correspondence problem.* Pairs (top, bottom) are 1: (a, ab) and 2: (ba, a). Which sequence is a solution?

- (A) 2, 2
- (B) 1, 2
- (C) 1, 1
- (D) 2, 1

<details><summary>Show answer</summary>

**(B)** For 1, 2 the top is a·ba = aba and the bottom is ab·a = aba. The existence of a solution is undecidable in general, but a given sequence is easy to check.

Topic: [Unsolvable problems](../../paper-2/unit-08/05-unsolvable-problems.md)

</details>

**Q53.** *Hosts in a block.* How many usable host addresses are in 172.20.96.0/21?

- (A) 4094
- (B) 2048
- (C) 2046
- (D) 1022

<details><summary>Show answer</summary>

**(C)** 2046

32 − 21 = 11 host bits. 2¹¹ = 2048, minus the network and broadcast addresses.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q54.** *Bit stuffing.* Read the assertion and the reason, then choose.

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

**Q55.** *Cellular topology.* A cellular system has 480 channels and uses a cluster with i = 2 and j = 2. The number of channels per cell is

- (A) 40
- (B) 120
- (C) 80
- (D) 60

<details><summary>Show answer</summary>

**(A)** N = i² + ij + j² = 4 + 4 + 4 = 12, and 480/12 = 40.

Topic: [Mobile technology](../../paper-2/unit-09/07-mobile-technology.md)

</details>

**Q56.** *Nyquist.* A noiseless channel has 5 kHz bandwidth and uses 16 levels. What is its largest bit rate?

- (A) 20 kbps
- (B) 160 kbps
- (C) 40 kbps
- (D) 80 kbps

<details><summary>Show answer</summary>

**(C)** 40 kbps

2 × 5000 × log₂ 16 = 10,000 × 4.

Topic: [Data communication](../../paper-2/unit-09/01-data-communication.md)

</details>

**Q57.** *Protocol and transport.* Match each protocol with its usual transport and port.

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

**Q58.** *Joint table.* P(cold and cough) = 0.06, P(cold, no cough) = 0.02, P(no cold, cough) = 0.09. What is P(cold given cough)?

- (A) 0.75
- (B) 0.06
- (C) 0.40
- (D) 0.15

<details><summary>Show answer</summary>

**(C)** 0.40

P(cough) = 0.06 + 0.09 = 0.15 and 0.06/0.15 = 0.4.

Topic: [Knowledge representation](../../paper-2/unit-10/03-knowledge-representation.md)

</details>

**Q59.** *Rules of inference.* Match each name with its pattern.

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

**Q60.** *Alpha-beta.* In the tree of leaves (4, 9), (6, 7), (2, 12), read from left to right, which leaf is never looked at?

- (A) 9
- (B) 12
- (C) 7
- (D) 2

<details><summary>Show answer</summary>

**(B)** 12

After the second MIN node, MAX already has 6. The third shows 2, so it cannot be better, and 12 is skipped.

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q61.** *Triangle.* A triangular membership function has the corners 10, 20 and 40. What is the membership of 25?

- (A) 0.75
- (B) 0.80
- (C) 0.25
- (D) 0.50

<details><summary>Show answer</summary>

**(A)** 0.75

On the falling side: (40 − 25)/(40 − 20) = 15/20.

Topic: [Fuzzy sets](../../paper-2/unit-10/07-fuzzy-sets.md)

</details>

**Q62.** *Fuzzy sets.* Which are true?

- **A.** The membership can be any number from 0 to 1
- **B.** A ∩ A′ is always empty
- **C.** Classic sets are a special case
- **D.** "Very" can be modelled by squaring the membership

Options:

- (A) A, B and D only
- (B) D only
- (C) A, C and D only
- (D) A and C only

<details><summary>Show answer</summary>

**(C)** A, C and D only

With membership 0.5, x belongs to A and to A′ to the degree 0.5.

Topic: [Fuzzy sets](../../paper-2/unit-10/07-fuzzy-sets.md)

</details>

**Q63.** *Learning rate.* Read the assertion and the reason, then choose.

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

**Q64.** *One-point crossover.* The parents 101100 and 010011 are cut after bit 2. What is the child that begins like the first parent?

- (A) 011100
- (B) 101111
- (C) 100100
- (D) 100011

<details><summary>Show answer</summary>

**(D)** 100011

10 from the first and 0011 from the second.

Topic: [Genetic algorithms](../../paper-2/unit-10/08-genetic-algorithms.md)

</details>

**Q65.** *Encoding.* Which encoding fits the travelling salesman problem best?

- (A) One bit
- (B) Permutation of the towns
- (C) A single real number
- (D) A tree of formulas

<details><summary>Show answer</summary>

**(B)** Permutation of the towns

Each town must occur exactly once. Special crossover keeps this property.

Topic: [Genetic algorithms](../../paper-2/unit-10/08-genetic-algorithms.md)

</details>

**Q66.** *Structures.* Match each structure with what it adds to the one before.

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

**Q67.** *Dual simplex.* In the dual simplex method, which choice is made first at each step?

- (A) The entering variable, from the largest right side
- (B) An artificial variable to be removed
- (C) The leaving variable, from the most negative right side
- (D) The entering variable, from the smallest ratio of right sides

<details><summary>Show answer</summary>

**(C)** Dual simplex starts from an infeasible table that already meets the optimality test. The leaving row is chosen first and the entering column by a ratio test.

Topic: [Optimization](../../paper-2/unit-01/08-optimization.md)

</details>

**Q68.** *Effective address.* The program counter (already moved on) is 804 and the relative address is −12. Which address is used?

- (A) 816
- (B) 804
- (C) 780
- (D) 792

<details><summary>Show answer</summary>

**(D)** 792

804 − 12 = 792.

Topic: [Central processing unit](../../paper-2/unit-02/08-central-processing-unit.md)

</details>

**Q69.** *Overflow.* Which 4-bit two's complement sum overflows?

- (A) 0101 + 1100
- (B) 0101 + 0100
- (C) 1111 + 1110
- (D) 0011 + 0010

<details><summary>Show answer</summary>

**(B)** 0101 + 0100

5 + 4 = 9 is larger than 7. The others are 5 − 4 = 1, −1 − 2 = −3 and 3 + 2 = 5.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q70.** *Filling.* Which filling method starts from one inside point and paints until it meets a given **border colour**?

- (A) Edge fill
- (B) Boundary fill
- (C) Flood fill
- (D) Scan-line fill

<details><summary>Show answer</summary>

**(B)** Boundary fill

Flood fill instead replaces one **old colour** by a new one.

Topic: [Graphics basics](../../paper-2/unit-03/07-graphics-basics.md)

</details>

**Q71.** *Virtual call.* What does this program print?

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

**Q72.** *Declarations.* Match each declaration with its meaning.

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

**Q73.** *Problems.* Match each problem with its picture.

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

**Q74.** *Real-time scheduling.* Two periodic tasks have (computation, period) = (25, 50) and (35, 80), with deadlines at the end of each period. On one preemptive processor

- (A) Rate monotonic meets all deadlines but EDF does not
- (B) EDF meets all deadlines but rate monotonic does not
- (C) Neither meets all deadlines
- (D) Both meet all deadlines

<details><summary>Show answer</summary>

**(B)** U = 0.5 + 0.4375 = 0.9375, which is at most 1, so EDF works. Under rate monotonic, task 2 gets only 25 + 5 = 30 of its 35 units before time 80.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q75.** *Random methods.* A method always gives the right answer, but its running time depends on chance. It is a

- (A) Monte Carlo method
- (B) greedy method
- (C) Las Vegas method
- (D) parallel method

<details><summary>Show answer</summary>

**(C)** Las Vegas method

A Monte Carlo method has a fixed time but may be wrong with a small chance.

Topic: [Advanced algorithms](../../paper-2/unit-07/09-advanced-algorithms.md)

</details>

**Q76.** *Longest common subsequence.* How long is the longest common subsequence of STONE and LONGEST?

- (A) 4
- (B) 5
- (C) 3
- (D) 2

<details><summary>Show answer</summary>

**(C)** 3

ONE occurs in both, with gaps in LONGEST.

Topic: [Design techniques](../../paper-2/unit-07/06-design-techniques.md)

</details>

**Q77.** *Changing the signal.* Match each word with its change.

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

**Q78.** *Elasticity.* A shop needs 10 servers on most days and 80 on a festival day. Which cloud property helps most?

- (A) A fixed contract for 80 servers
- (B) Quick elasticity
- (C) Measured service only
- (D) Vendor lock-in

<details><summary>Show answer</summary>

**(B)** Quick elasticity

Resources grow and shrink with the need, and only the used time is paid.

Topic: [Cloud and Internet of Things](../../paper-2/unit-09/08-cloud-and-internet-of-things.md)

</details>

**Q79.** *Goals of security.* Match each goal with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Confidentiality | **I** | Only the right people can read it |
| **B** | Integrity | **II** | The sender cannot deny it later |
| **C** | Authentication | **III** | Nobody has changed it on the way |
| **D** | Non-repudiation | **IV** | The sender is really who he says |

Options:

- (A) A-I, B-III, C-IV, D-II
- (B) A-IV, B-III, C-II, D-I
- (C) A-III, B-I, C-IV, D-II
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-I, B-III, C-IV, D-II

A digital signature gives the last three, but it does not hide the message.

Topic: [Network security](../../paper-2/unit-09/06-network-security.md)

</details>

**Q80.** *A-star facts.* Which statements are true?

- **A.** An admissible h never guesses too much
- **B.** Every consistent h is admissible
- **C.** A\* never needs much memory
- **D.** With h = 0, A\* works like uniform cost search

Options:

- (A) A and D only
- (B) A, B and D only
- (C) A only
- (D) A and B only

<details><summary>Show answer</summary>

**(B)** A, B and D only

A\* keeps all opened nodes, so memory is often its weak point. (Consistent h has h(goal) = 0.)

Topic: [Problem solving and search](../../paper-2/unit-10/02-problem-solving-and-search.md)

</details>

**Q81.** *Support vector machine.* A support vector machine chooses the separating hyperplane that

- (A) Passes through the support vectors
- (B) Has the largest margin to the nearest points of the classes
- (C) Passes through the mean of all points
- (D) Has the smallest distance to all points

<details><summary>Show answer</summary>

**(B)** The nearest points are the support vectors. They lie on the edges of the margin, not on the hyperplane.

Topic: [Data warehousing and mining](../../paper-2/unit-04/08-data-warehousing-and-mining.md)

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

**Q83.** *ISO 9126.* Which is NOT one of the six main quality characteristics of ISO 9126?

- (A) Efficiency
- (B) Usability
- (C) Portability
- (D) Testability

<details><summary>Show answer</summary>

**(D)** The six are functionality, reliability, usability, efficiency, maintainability and portability. Testability is a sub-characteristic of maintainability.

Topic: [Software quality](../../paper-2/unit-06/04-software-quality.md)

</details>

**Q84.** *Crystal.* A member of the Crystal family of methods is chosen mainly by

- (A) Team size and criticality of the system
- (B) The programming language used
- (C) The number of function points only
- (D) The length of the requirements document

<details><summary>Show answer</summary>

**(A)** More people and higher risk call for heavier methods, shown by darker colours such as Orange and Red.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q85.** *XML.* Which rules must a well-formed XML document obey?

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

**Q86.** *Stack machine.* How does a zero-address machine work out (A + B) × C?

- (A) PUSH A, PUSH B, ADD, PUSH C, MUL
- (B) PUSH A, PUSH B, PUSH C, ADD, MUL
- (C) PUSH A, ADD, PUSH B, MUL, PUSH C
- (D) ADD A, B, MUL C

<details><summary>Show answer</summary>

**(A)** PUSH A, PUSH B, ADD, PUSH C, MUL

It is the postfix form A B + C ×.

Topic: [Central processing unit](../../paper-2/unit-02/08-central-processing-unit.md)

</details>

**Q87.** *Interrupts.* Which are true?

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

**Q88.** *Microinstruction.* A control memory has 512 words. How many bits has the address of the next microinstruction?

- (A) 10
- (B) 8
- (C) 9
- (D) 512

<details><summary>Show answer</summary>

**(C)** 9

2⁹ = 512.

Topic: [Assembly and microprogrammed control](../../paper-2/unit-02/07-assembly-and-microprogrammed-control.md)

</details>

**Q89.** *UML.* Match each diagram with its question.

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

**Q90.** *Two kinds of keys.* Read the assertion and the reason, then choose.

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

**Q91.** *Which box?.* Match each method with its kind.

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

**Q92.** *Tests for coverage.* How many tests are needed at least for 100% **branch** coverage of: if (a > 0) x = 1; if (b > 0) y = 1; ?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

One test with both conditions true and one with both false covers all four branches. Path coverage needs 4.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q93.** *Boundary values.* A field accepts whole numbers from 18 to 60. Which set tests just inside, on and just outside the limits?

- (A) 17, 18, 19, 59, 60, 61
- (B) 18, 19, 59, 60
- (C) 17, 61
- (D) 18, 39, 60

<details><summary>Show answer</summary>

**(A)** 17, 18, 19, 59, 60, 61

Mistakes often sit at the edges, so test on both sides of each edge.

Topic: [Testing](../../paper-2/unit-06/06-testing.md)

</details>

**Q94.** *Levels.* Match each test with its aim.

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

**Q95.** *Regression and others.* Which statements are true?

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

**Q96.** *Steps of normalising.* Put the normal forms in order, from weakest to strongest.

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

**Q97.** *Candidate keys.* R(P, Q, R, S) with P → Q, Q → P, P → R, R → S. How many candidate keys are there?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

P gives Q, R, S. Q gives P and then everything. R and S cannot give P, so the keys are P and Q.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q98.** *Highest normal form.* R(A, B, C) with key AB and also C → B. In which normal form is R at most?

- (A) BCNF
- (B) 3NF
- (C) 1NF
- (D) 2NF

<details><summary>Show answer</summary>

**(B)** 3NF

C is not a superkey, so BCNF fails. But B is part of a key (prime), so 3NF holds.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q99.** *Closure.* R(A, B, C, D, E) with A → B, B → C, CD → E. What is {A, D}⁺?

- (A) {A, B, C, D, E}
- (B) {A, B, C, D}
- (C) {A, B, D, E}
- (D) {A, D}

<details><summary>Show answer</summary>

**(A)** {A, B, C, D, E}

A gives B, B gives C, and C with D gives E. So AD is a key.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q100.** *Lossless join.* R(A, B, C) has only A → B. Which splits are lossless?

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
