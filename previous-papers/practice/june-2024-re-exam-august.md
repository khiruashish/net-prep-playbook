# June 2024 (re-exam, August): practice paper

[2024 past papers](../2024.md)

**These are not the real exam questions.** They are original questions from this site, in the topic order of the real June 2024 (re-exam, August) paper, so you can practise the same mix.

**Questions:** 100 | **Marks:** 200 (2 each, no negative marking) | **Suggested time:** 120 minutes

You have met some of these in the topic pages, and other years share some of them. 98 match the topic of the real question. The other 2 come from the same unit, because the site has no more questions on that topic.

## Questions

**Q1.** *Conflicts.* Which statements are true?

- **A.** An ambiguous grammar is never LL(1)
- **B.** Every LR(1) grammar is also LL(1)
- **C.** A reduce-reduce conflict means that two rules fit
- **D.** Joining LR(1) states for LALR can make a new shift-reduce conflict

Options:

- (A) A and C only
- (B) A, C and D only
- (C) All of them
- (D) A and D only

<details><summary>Show answer</summary>

**(A)** A and C only

Joining states with the same core can create only new reduce-reduce conflicts.

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q2.** *BCNF.* Read the assertion and the reason, then choose.

- **Assertion A:** A table can be in 3NF but not in BCNF.
- **Reason R:** Every dependency X → A that 3NF allows has a superkey as X.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

3NF also allows X → A when A is part of a candidate key. That exception is the only difference between the two.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q3.** *Declarations.* Match each declaration with its meaning.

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

**Q4.** *Ethernet address.* How long is a MAC address?

- (A) 32 bits
- (B) 64 bits
- (C) 128 bits
- (D) 48 bits

<details><summary>Show answer</summary>

**(D)** 48 bits

IPv4 has 32 bits and IPv6 has 128 bits.

Topic: [Networks and topologies](../../paper-2/unit-09/02-networks-and-topologies.md)

</details>

**Q5.** *Child processes.* What does this program print?

```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void) {
    int x = 5;
    if (fork() == 0) { x = x + 3; return 0; }
    wait(0);
    printf("%d", x);
    return 0;
}
```

- (A) 8
- (B) 13
- (C) 5
- (D) 58

<details><summary>Show answer</summary>

**(C)** 5

The child has its own copy of x. Its change does not reach the parent.

Topic: [Process management](../../paper-2/unit-05/03-process-management.md)

</details>

**Q6.** *Call by value.* Read the assertion and the reason, then choose.

- **Assertion A:** In C, a function can change the caller's int variable even if only the variable's value is passed.
- **Reason R:** C passes copies of the arguments to a function.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(D)** A is false, but R is true

The function gets a copy, so the original is safe. To change it, pass its address. A is false and R is true.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

</details>

**Q7.** *Reflexive and symmetric.* How many relations on 4 items are both reflexive and symmetric?

- (A) 64
- (B) 16
- (C) 1024
- (D) 4096

<details><summary>Show answer</summary>

**(A)** 64

The 4 pairs (x, x) must be there. The other 6 unordered pairs are free: 2⁶ = 64.

Topic: [Sets and relations](../../paper-2/unit-01/02-sets-and-relations.md)

</details>

**Q8.** *Candidate keys.* R(P, Q, R, S) with P → Q, Q → P, P → R, R → S. How many candidate keys are there?

- (A) 4
- (B) 3
- (C) 2
- (D) 1

<details><summary>Show answer</summary>

**(C)** 2

P gives Q, R, S. Q gives P and then everything. R and S cannot give P, so the keys are P and Q.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q9.** *Pointers.* Which operations are allowed on two pointers p and q into the same int array?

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

**Q10.** *Adaptive Software Development.* What are the three phases of Adaptive Software Development?

- (A) Inception, construction, transition
- (B) Predict, measure, control
- (C) Plan, build, test
- (D) Speculate, collaborate, learn

<details><summary>Show answer</summary>

**(D)** Speculation replaces rigid planning because the result is uncertain. Inception, construction and transition belong to the Unified Process.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q11.** *Two's complement.* What is −45 in 8-bit two's complement?

- (A) 11010011
- (B) 10101101
- (C) 11010010
- (D) 00101101

<details><summary>Show answer</summary>

**(A)** 11010011

45 = 00101101. Turn the bits: 11010010. Add 1: 11010011.

Topic: [Data representation](../../paper-2/unit-02/04-data-representation.md)

</details>

**Q12.** *Array and pointer.* What does this program print?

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

**Q13.** *Perceptron update.* Weight 0.3, learning rate 0.1, input 2, wanted output 1, given output 0. What is the new weight?

- (A) 0.5
- (B) 0.1
- (C) 0.4
- (D) 0.32

<details><summary>Show answer</summary>

**(A)** 0.5

New = old + rate × (wanted − given) × input = 0.3 + 0.1 × 1 × 2 = 0.5.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q14.** *Layer and device.* Match each device with the highest layer it normally uses.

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

**Q15.** *Crystal.* A member of the Crystal family of methods is chosen mainly by

- (A) Team size and criticality of the system
- (B) The programming language used
- (C) The number of function points only
- (D) The length of the requirements document

<details><summary>Show answer</summary>

**(A)** More people and higher risk call for heavier methods, shown by darker colours such as Orange and Red.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q16.** *Privileged.* Which action must be **privileged**?

- (A) Reading the own variables
- (B) Switching off interrupts
- (C) Calling an own function
- (D) Adding two numbers

<details><summary>Show answer</summary>

**(B)** Switching off interrupts

A user program that switches off interrupts could keep the CPU for ever.

Topic: [Operating system basics](../../paper-2/unit-05/02-operating-system-basics.md)

</details>

**Q17.** *CSMA/CD.* Put the actions of a station in order when a clash happens.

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

**Q18.** *FOLLOW.* S → AB, A → a ∣ ε, B → b ∣ c. What is FOLLOW(A)?

- (A) {b, c, $}
- (B) {b, c}
- (C) {a, b}
- (D) {$}

<details><summary>Show answer</summary>

**(B)** {b, c}

B comes right after A and never vanishes, so FOLLOW(A) = FIRST(B).

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q19.** *Fields that change.* Which IPv4 header fields can change at an ordinary router (no address translation)?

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

**Q20.** *Linear grammars.* The grammar S → aA, A → Sb \| b generates

- (A) a⁺b⁺, which is regular
- (B) {aⁿbⁿ : n ≥ 1}, which is not regular
- (C) {aⁿbⁿ : n ≥ 0}, which is not regular
- (D) {aⁿbⁿ : n ≥ 1}, which is regular

<details><summary>Show answer</summary>

**(B)** S gives aSb or ab. Mixing right-linear and left-linear rules can leave the class of regular languages.

Topic: [Regular languages](../../paper-2/unit-08/02-regular-languages.md)

</details>

**Q21.** *Lossless join.* R(A, B, C) has only A → B. Which splits are lossless?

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

**Q22.** *Agile ideas.* Which are ideas of the Agile Manifesto?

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

**Q23.** *Reference.* What does this program print?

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

**Q24.** *Rules of inference.* Match each name with its pattern.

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

**Q25.** *COCOMO modes.* Match each mode with its project.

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

**Q26.** *One-point crossover.* The parents 101100 and 010011 are cut after bit 2. What is the child that begins like the first parent?

- (A) 011100
- (B) 101111
- (C) 100100
- (D) 100011

<details><summary>Show answer</summary>

**(D)** 100011

10 from the first and 0011 from the second.

Topic: [Genetic algorithms](../../paper-2/unit-10/08-genetic-algorithms.md)

</details>

**Q27.** *Static.* What does this program print?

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

**Q28.** *Logical order.* In which order does SQL work out these parts of a query?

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

**Q29.** *Exceptions.* What happens if an exception is thrown and no catch fits?

- (A) The compiler reports an error
- (B) The exception is ignored
- (C) The program is ended by terminate()
- (D) The function is started again

<details><summary>Show answer</summary>

**(C)** The program is ended by terminate()

catch(…) at the end would accept every exception.

Topic: [Programming in C++](../../paper-2/unit-03/05-programming-in-cpp.md)

</details>

**Q30.** *Notation.* Which are true?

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

**Q31.** *Division.* Took = {(s1, c1), (s1, c2), (s2, c1), (s3, c1), (s3, c2), (s3, c3)}. Need = {c1, c2}. What is Took ÷ Need?

- (A) {s1}
- (B) {s3}
- (C) {s1, s2, s3}
- (D) {s1, s3}

<details><summary>Show answer</summary>

**(D)** {s1, s3}

s1 has both c1 and c2. s3 has both and one more, which is fine. s2 misses c2.

Topic: [Data modelling](../../paper-2/unit-04/02-data-modelling.md)

</details>

**Q32.** *Hosts in a block.* How many usable host addresses are in 172.20.96.0/21?

- (A) 4094
- (B) 2048
- (C) 2046
- (D) 1022

<details><summary>Show answer</summary>

**(C)** 2046

32 − 21 = 11 host bits. 2¹¹ = 2048, minus the network and broadcast addresses.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q33.** *Memory interleaving.* A memory has 8 modules with low-order interleaving. Address 45 (decimal) lies in module

- (A) 6
- (B) 5
- (C) 0
- (D) 4

<details><summary>Show answer</summary>

**(B)** Low-order interleaving uses address mod 8, and 45 mod 8 = 5. Neighbouring addresses go to different modules, which suits vector processing.

Topic: [Memory hierarchy](../../paper-2/unit-02/11-memory-hierarchy.md)

</details>

**Q34.** *Euler and Hamilton.* Which statements are true for connected graphs?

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

**Q35.** *Highest normal form.* R(A, B, C) with key AB and also C → B. In which normal form is R at most?

- (A) BCNF
- (B) 3NF
- (C) 1NF
- (D) 2NF

<details><summary>Show answer</summary>

**(B)** 3NF

C is not a superkey, so BCNF fails. But B is part of a key (prime), so 3NF holds.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q36.** *Problems.* Match each problem with its picture.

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

**Q37.** *Pipeline time.* A pipeline has 6 stages of 5 ns each. How long do 95 instructions take without stalls?

- (A) 500 ns
- (B) 505 ns
- (C) 475 ns
- (D) 2850 ns

<details><summary>Show answer</summary>

**(A)** 500 ns

(6 + 95 − 1) × 5 = 500.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q38.** *Full adder.* In a full adder the inputs are 1, 1 and 1. What are sum and carry?

- (A) 1 and 1
- (B) 0 and 0
- (C) 0 and 1
- (D) 1 and 0

<details><summary>Show answer</summary>

**(A)** 1 and 1

1 + 1 + 1 = 3 = 11 in binary.

Topic: [K-maps and combinational circuits](../../paper-2/unit-02/02-k-maps-and-combinational-circuits.md)

</details>

**Q39.** *One training round.* Put the steps of backpropagation in order.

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

**Q40.** *Ripple counter.* A ripple counter has 5 flip-flops, each with a delay of 12 ns. What is the longest delay until the count is right?

- (A) 60 ns
- (B) 24 ns
- (C) 32 ns
- (D) 12 ns

<details><summary>Show answer</summary>

**(A)** 60 ns

The change passes through all five, one after another: 5 × 12.

Topic: [Flip-flops and sequential circuits](../../paper-2/unit-02/03-flip-flops-and-sequential-circuits.md)

</details>

**Q41.** *Second normal form.* Marks(roll, subject, teacher, marks) has key (roll, subject), and subject → teacher. What is the problem?

- (A) A partial dependency, so it is not in 2NF
- (B) A transitive dependency, so it is not in 3NF only
- (C) There is no problem
- (D) A multivalued dependency

<details><summary>Show answer</summary>

**(A)** A partial dependency, so it is not in 2NF

teacher depends on only a part of the key.

Topic: [Normalisation](../../paper-2/unit-04/04-normalisation.md)

</details>

**Q42.** *Operators.* Which operators can **not** be overloaded in C++?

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

**Q43.** *Activities.* Which framework activity comes first in the generic process model?

- (A) Planning
- (B) Communication
- (C) Construction
- (D) Modelling

<details><summary>Show answer</summary>

**(B)** Communication

The order is communication, planning, modelling, construction, deployment.

Topic: [Software process models](../../paper-2/unit-06/01-software-process-models.md)

</details>

**Q44.** *Schema and instance.* The present content of a database at one moment is its

- (A) model
- (B) view
- (C) instance
- (D) schema

<details><summary>Show answer</summary>

**(C)** instance

The schema changes rarely, the instance all the time.

Topic: [Database concepts and architecture](../../paper-2/unit-04/01-database-concepts-and-architecture.md)

</details>

**Q45.** *Sample space.* Two dice are thrown. What is the chance that the sum is 9?

- (A) 5/36
- (B) 1/6
- (C) 1/9
- (D) 1/12

<details><summary>Show answer</summary>

**(C)** 1/9

(3,6), (4,5), (5,4), (6,3): 4 of 36.

Topic: [Probability](../../paper-2/unit-01/04-probability.md)

</details>

**Q46.** *Circuits.* Match each circuit with its job.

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

**Q47.** *Tautologies.* Which formulas are always true?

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

**Q48.** *Virtual call.* What does this program print?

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

**Q49.** *Automata and languages.* Match each machine with its language family.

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

**Q50.** *sizeof.* On a machine where int has 4 bytes, what does this program print?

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

**Q51.** *Optimisations.* Match each name with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | Constant folding | **I** | × 2 becomes a shift |
| **B** | Dead code removal | **II** | 3 × 4 becomes 12 |
| **C** | Loop-invariant motion | **III** | A fixed sum moves out of the loop |
| **D** | Strength reduction | **IV** | A line whose result is never used goes away |

Options:

- (A) A-I, B-IV, C-II, D-III
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-I, C-III, D-II
- (D) A-II, B-IV, C-III, D-I

<details><summary>Show answer</summary>

**(D)** A-II, B-IV, C-III, D-I

Common subexpressions are also worked out only once.

Topic: [Code generation and optimization](../../paper-2/unit-08/09-code-generation-and-optimization.md)

</details>

**Q52.** *Servlet life.* Put the calls in the life of a servlet in order.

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

**Q53.** *Ring and Johnson.* With 6 flip-flops, a ring counter and a Johnson counter have how many states?

- (A) 6 and 64
- (B) 6 and 12
- (C) 64 and 12
- (D) 12 and 6

<details><summary>Show answer</summary>

**(B)** 6 and 12

Ring: n. Johnson (twisted ring): 2n.

Topic: [Flip-flops and sequential circuits](../../paper-2/unit-02/03-flip-flops-and-sequential-circuits.md)

</details>

**Q54.** *Macro.* What does this program print?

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

**Q55.** *Next burst.* The last guess was 10 ms and the last burst 6 ms. With α = 0.5, what is the next guess?

- (A) 16 ms
- (B) 10 ms
- (C) 8 ms
- (D) 6 ms

<details><summary>Show answer</summary>

**(C)** 8 ms

0.5 × 6 + 0.5 × 10 = 8.

Topic: [CPU scheduling](../../paper-2/unit-05/05-cpu-scheduling.md)

</details>

**Q56.** *Protocol and transport.* Match each protocol with its usual transport and port.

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

**Q57.** *System call.* Put the steps in order.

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

**Q58.** *Longest prefix.* A router has the lines 192.168.0.0/16 → P, 192.168.32.0/19 → Q, 192.168.48.0/20 → R and default → S. Where does a packet for 192.168.50.7 go?

- (A) Q
- (B) P
- (C) S
- (D) R

<details><summary>Show answer</summary>

**(D)** R

P, Q and R all match. The router takes the longest mask, /20, which covers 192.168.48.0 to 192.168.63.255.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q59.** *Bubble sort.* How many swaps does bubble sort make for 5, 1, 4, 2?

- (A) 4
- (B) 3
- (C) 5
- (D) 6

<details><summary>Show answer</summary>

**(A)** 4

It equals the number of pairs in the wrong order: (5,1), (5,4), (5,2), (4,2).

Topic: [Searching and sorting](../../paper-2/unit-07/05-searching-and-sorting.md)

</details>

**Q60.** *B-trees.* Which statements are true for a B-tree of order m (at most m children)?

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

**Q61.** *Quantifiers.* The letters stand for whole numbers (positive, negative or zero). Which are true?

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

**Q62.** *Loop and ++.* What does this program print?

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

**Q63.** *One move.* Put one step of a Turing machine in order.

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

**Q64.** *Worst coupling.* Module A changes a variable **inside** module B directly. Which coupling is this?

- (A) Control
- (B) Stamp
- (C) Common
- (D) Content

<details><summary>Show answer</summary>

**(D)** Content

Content coupling is the strongest and the worst.

Topic: [Software design](../../paper-2/unit-06/03-software-design.md)

</details>

**Q65.** *Closure.* L and M are regular. Which languages must be regular too?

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

**Q66.** *Brooks's law.* Adding people to a late project makes it later, because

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

**Q67.** *Design phases.* Put the phases of database design in order.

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

**Q68.** *UDP.* Read the assertion and the reason, then choose.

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

**Q69.** *Fragment offset.* A datagram carries 3000 bytes of data. The next link has an MTU of 1020 bytes and headers are 20 bytes. What is the offset field of the third fragment?

- (A) 250
- (B) 2000
- (C) 375
- (D) 125

<details><summary>Show answer</summary>

**(A)** 250

Each fragment can carry 1000 bytes, which divides by 8. The third one starts at byte 2000, and the field counts in units of 8: 2000/8 = 250.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q70.** *Reverse engineering.* Which belong to reverse engineering?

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

**Q71.** *Tokens.* How many tokens has the C line: total = total + 25 ; ?

- (A) 7
- (B) 5
- (C) 6
- (D) 4

<details><summary>Show answer</summary>

**(C)** 6

total, =, total, +, 25, ; are six tokens. Spaces are not tokens.

Topic: [Lexical and syntax analysis](../../paper-2/unit-08/06-lexical-and-syntax-analysis.md)

</details>

**Q72.** *Events.* Which statements are true?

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

**Q73.** *Kinds of learning.* Match.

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

**Q74.** *Spanning tree.* Edges: AB 3, AC 1, BC 2, BD 6, CD 5. What is the weight of the minimum spanning tree?

- (A) 8
- (B) 11
- (C) 9
- (D) 6

<details><summary>Show answer</summary>

**(A)** 8

Kruskal: AC 1, BC 2, skip AB (it closes a loop), CD 5. Total 8.

Topic: [Graph algorithms](../../paper-2/unit-07/07-graph-algorithms.md)

</details>

**Q75.** *Schedulers.* Match each scheduler with its job.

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

**Q76.** The declaration int (\*p)[10]; means that p is

- (A) An array of 10 pointers to integers
- (B) A pointer to an array of 10 integers
- (C) A pointer to a function with 10 parameters
- (D) A function returning a pointer

<details><summary>Show answer</summary>

**(B)** The brackets bind \* to p first. Without them, p would be an array of pointers.

Topic: [Programming in C](../../paper-2/unit-03/03-programming-in-c.md)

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

**Q78.** *Cut-set.* In a connected graph, the number of edges common to a cut-set and a circuit is always

- (A) Odd
- (B) At least two
- (C) Exactly one
- (D) Even

<details><summary>Show answer</summary>

**(D)** A circuit that crosses from one side to the other must come back, so it crosses an even number of times. The number may be zero.

Topic: [Graph theory](../../paper-2/unit-01/06-graph-theory.md)

</details>

**Q79.** *Inclusion-exclusion.* How many numbers from 1 to 300 divide by 4 or by 6?

- (A) 75
- (B) 125
- (C) 112
- (D) 100

<details><summary>Show answer</summary>

**(D)** 100

75 + 50 − 25 (those that divide by 12) = 100.

Topic: [Counting and induction](../../paper-2/unit-01/03-counting-and-induction.md)

</details>

**Q80.** *SCTP.* SCTP resists SYN-flood style attacks mainly through

- (A) A four-way handshake with a cookie
- (B) Checksums on every chunk
- (C) Several streams in one association
- (D) A three-way handshake with a longer time-out

<details><summary>Show answer</summary>

**(A)** The server keeps no state until the client returns the cookie. Several streams solve a different problem, head-of-line blocking.

Topic: [Protocols and addressing](../../paper-2/unit-09/05-protocols-and-addressing.md)

</details>

**Q81.** *Levels.* Match each test with its aim.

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

**Q82.** *Stored program.* Read the assertion and the reason, then choose.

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

**Q83.** *Dynamic programming.* When does dynamic programming fit?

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

**Q84.** *Connections.* Match each network with its property.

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

**Q85.** *Cycle stealing.* In cycle stealing the DMA controller

- (A) reads the registers of the CPU
- (B) changes the clock speed
- (C) takes the bus for one memory cycle at a time
- (D) stops the CPU for the whole transfer

<details><summary>Show answer</summary>

**(C)** takes the bus for one memory cycle at a time

Taking the bus for a whole block is called **burst mode**.

Topic: [Input-output organization](../../paper-2/unit-02/10-input-output-organization.md)

</details>

**Q86.** *Subtract and conquer.* T(n) = T(n − 1) + n with T(1) = 1. What is T(10)?

- (A) 55
- (B) 100
- (C) 45
- (D) 20

<details><summary>Show answer</summary>

**(A)** 55

1 + 2 + … + 10 = 55, in general n(n + 1)/2.

Topic: [Performance analysis](../../paper-2/unit-07/04-performance-analysis.md)

</details>

**Q87.** *Contrapositive.* What is the contrapositive of "If it rains, the match stops"?

- (A) If the match stops, it rains
- (B) It rains and the match does not stop
- (C) If it does not rain, the match does not stop
- (D) If the match does not stop, it does not rain

<details><summary>Show answer</summary>

**(D)** If the match does not stop, it does not rain

Turn p → q round and put "not" on both sides: ¬q → ¬p. It always has the same truth value as the sentence itself.

Topic: [Mathematical logic](../../paper-2/unit-01/01-mathematical-logic.md)

</details>

**Q88.** *Flynn's classes.* Match each class with an example.

| | List I | | List II |
|---|---|---|---|
| **A** | SISD | **I** | Vector or array processor |
| **B** | SIMD | **II** | Classic one-processor computer |
| **C** | MISD | **III** | Multicore computer |
| **D** | MIMD | **IV** | Hardly ever built |

Options:

- (A) A-II, B-I, C-IV, D-III
- (B) A-III, B-I, C-IV, D-II
- (C) A-I, B-IV, C-II, D-III
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-IV, D-III

S is single and M is multiple; I is instruction and D is data.

Topic: [Pipelining and vector processing](../../paper-2/unit-02/09-pipelining-and-vector-processing.md)

</details>

**Q89.** *Function points.* A project has 80 function points and the team makes 5 a week. How long does it take?

- (A) 13 weeks
- (B) 20 weeks
- (C) 16 weeks
- (D) 400 weeks

<details><summary>Show answer</summary>

**(C)** 16 weeks

80/5 = 16.

Topic: [Estimation and scheduling](../../paper-2/unit-06/05-estimation-and-scheduling.md)

</details>

**Q90.** *Which are context-free?.* Which languages are context-free?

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

**Q91.** *Learning rate.* Read the assertion and the reason, then choose.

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

**Q92.** *Hopfield network.* A Hopfield network with zero diagonal stores the single pattern (1, 1, −1). From the state (1, −1, −1), unit 2 is updated. Its net input and new state are

- (A) 0 and −1
- (B) −2 and −1
- (C) 2 and 1
- (D) 1 and 1

<details><summary>Show answer</summary>

**(C)** w₁₂ = 1 and w₂₃ = −1. Net = (1)(1) + (−1)(−1) = 2, so the state becomes 1 and the stored pattern is recalled.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q93.** *Networks.* Match each network with its idea.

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

**Q94.** *Backpropagation.* An output unit with sigmoid activation gives y = 0.8 for the target t = 1. Its error term δ = (t − y)·y·(1 − y) is

- (A) 0.032
- (B) 0.16
- (C) 0.2
- (D) 0.04

<details><summary>Show answer</summary>

**(A)** 0.2 × 0.8 × 0.2 = 0.032.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q95.** *Net input.* Inputs 2, −1, 3; weights 0.5, 1, 0.2; bias 0.4. What is the net input?

- (A) 0.6
- (B) 1.0
- (C) 1.4
- (D) 3.0

<details><summary>Show answer</summary>

**(B)** 1.0

1.0 − 1.0 + 0.6 + 0.4 = 1.0.

Topic: [Artificial neural networks](../../paper-2/unit-10/09-artificial-neural-networks.md)

</details>

**Q96.** *Recovery.* Which is a way to **recover** from a deadlock?

- (A) End one of the processes
- (B) Number the resources
- (C) Use the Banker's algorithm
- (D) Ask for all resources at the start

<details><summary>Show answer</summary>

**(A)** End one of the processes

The Banker's algorithm avoids and the other two prevent a deadlock.

Topic: [Deadlocks](../../paper-2/unit-05/06-deadlocks.md)

</details>

**Q97.** *Four conditions.* Match each condition of deadlock with a way to break it.

| | List I | | List II |
|---|---|---|---|
| **A** | Mutual exclusion | **I** | Ask for everything at the start |
| **B** | Hold and wait | **II** | Take resources away |
| **C** | No preemption | **III** | Make the resource shareable |
| **D** | Circular wait | **IV** | Number the resources and ask in that order |

Options:

- (A) A-III, B-I, C-II, D-IV
- (B) A-III, B-IV, C-II, D-I
- (C) A-IV, B-III, C-II, D-I
- (D) A-III, B-II, C-IV, D-I

<details><summary>Show answer</summary>

**(A)** A-III, B-I, C-II, D-IV

If one condition is missing, a deadlock is impossible.

Topic: [Deadlocks](../../paper-2/unit-05/06-deadlocks.md)

</details>

**Q98.** *Enough resources.* 6 processes need at most 4 units each of the same resource. How many units make a deadlock impossible?

- (A) 18
- (B) 24
- (C) 23
- (D) 19

<details><summary>Show answer</summary>

**(D)** 19

6 × (4 − 1) + 1 = 19.

Topic: [Deadlocks](../../paper-2/unit-05/06-deadlocks.md)

</details>

**Q99.** *Resource graph.* Which are true?

- **A.** Without a cycle there is no deadlock
- **B.** With one unit of each resource, a cycle means deadlock
- **C.** With several units, a cycle always means deadlock
- **D.** An arrow from a process to a resource means a request

Options:

- (A) B only
- (B) A, C and D only
- (C) A, B and D only
- (D) A and B only

<details><summary>Show answer</summary>

**(C)** A, B and D only

With several units, another process may still give one back.

Topic: [Deadlocks](../../paper-2/unit-05/06-deadlocks.md)

</details>

**Q100.** **Assertion (A):** Belady's anomaly cannot occur with LRU.<br>
**Reason (R):** With LRU, the pages held in n frames are always a subset of those held in n+1 frames.

- (A) Both A and R are true, and R is the correct explanation of A
- (B) Both A and R are true, but R is not the correct explanation of A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** This inclusion property defines stack algorithms and prevents extra faults with more frames.

Topic: [Deadlocks](../../paper-2/unit-05/06-deadlocks.md)

</details>
