# Logic gates and Boolean algebra

[Unit 2: Computer System Architecture](../02-computer-system-architecture.md)

*AND, OR, NOT, NAND, NOR, XOR, XNOR and their laws*

**Exam weight:** 12 questions in 10 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

A computer is made of millions of tiny switches. Each switch is off or on. We write off as **0** and on as **1**. One 0 or 1 is a **bit**. Numbers, letters, photos and songs are all stored as long rows of bits.

**Counting with 0 and 1.** In 235 the places are worth 100, 10 and 1. In binary the places are worth 8, 4, 2 and 1. So 1011 means 8 + 0 + 2 + 1 = 11.

You can press the switches yourself in the [logic lab](https://khiruashish.github.io/net-prep-playbook/assets/logic-lab.html).

#### The seven logic gates

A **logic gate** takes one or two bits in and gives one bit out. A **truth table** lists every possible input with its output. With n inputs it has 2ⁿ rows.

##### AND: A·B

![AND gate symbol](../../assets/diagrams/gate-and.svg)

1 only when both inputs are 1. **Example:** A bank locker that needs your key and the bank’s key.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **1** |

##### OR: A + B

![OR gate symbol](../../assets/diagrams/gate-or.svg)

1 when at least one input is 1. **Example:** A doorbell with a front button and a back button.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **1** |

##### NOT: A′

![NOT gate symbol](../../assets/diagrams/gate-not.svg)

The opposite of its one input. **Example:** A fridge light: door closed, light off.

| A | Y |
|---|---|
| 0 | **1** |
| 1 | **0** |

##### NAND: (A·B)′

![NAND gate symbol](../../assets/diagrams/gate-nand.svg)

AND, then flipped. 0 only when both inputs are 1. **Example:** An alarm that is quiet only when both doors are shut.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **0** |

##### NOR: (A + B)′

![NOR gate symbol](../../assets/diagrams/gate-nor.svg)

OR, then flipped. 1 only when both inputs are 0. **Example:** A “room free” sign, lit when neither person is inside.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **0** |

##### XOR: A ⊕ B

![XOR gate symbol](../../assets/diagrams/gate-xor.svg)

1 when the inputs are different. **Example:** A staircase light with a switch upstairs and one downstairs.

| A | B | Y |
|---|---|---|
| 0 | 0 | **0** |
| 0 | 1 | **1** |
| 1 | 0 | **1** |
| 1 | 1 | **0** |

##### XNOR: A ⊙ B

![XNOR gate symbol](../../assets/diagrams/gate-xnor.svg)

1 when the inputs are the same. **Example:** Checking whether two answers match.

| A | B | Y |
|---|---|---|
| 0 | 0 | **1** |
| 0 | 1 | **0** |
| 1 | 0 | **0** |
| 1 | 1 | **1** |

**Universal gates.** NAND and NOR are universal: every other gate can be built from only NANDs, or only NORs. NOT from NAND: join both inputs, so (A·A)′ = A′. A NAND followed by that NOT gives AND.

#### Boolean algebra

Three signs are enough. **A·B** (or AB) means A AND B. **A + B** means A OR B. **A′** means NOT A. The plus sign is not addition: 1 + 1 = 1, because "yes or yes" is still "yes". Work out brackets first, then NOT, then AND, then OR. The full table of laws is in [Boolean algebra](../unit-01/07-boolean-algebra.md).

**Worked example.** Make A·B + A·B′ smaller.

1. Both parts contain A. Take it out: A·(B + B′).
2. B or not-B is always true, so B + B′ = 1.
3. A·1 = **A**.

We began with two ANDs, an OR and a NOT, and finished with one wire. Fewer gates means a cheaper, faster circuit that uses less power.

**Worked example.** Make A + A′·B smaller.

1. Distribute OR over AND: (A + A′)·(A + B).
2. A + A′ = 1.
3. 1·(A + B) = **A + B**.

**De Morgan's theorem in plain words.** "Not (tea and coffee)" means "no tea, or no coffee", so (A·B)′ = A′ + B′. "Not (tea or coffee)" means "no tea and no coffee", so (A + B)′ = A′·B′. Break the bar and change the sign.

#### How to draw a circuit diagram

Take **Y = A·B + C′**. Work from the inside out and draw from left to right.

1. Write the inputs A, B and C on the left.
2. C has a bar, so C goes through a NOT gate.
3. A and B are multiplied, so they enter an AND gate.
4. The plus sign joins the two results in an OR gate.
5. The wire leaving the OR gate is Y.

![Circuit: A and B enter an AND gate, C enters a NOT gate, and both results enter an OR gate that gives Y](../../assets/diagrams/circuit-ab-or-not-c.svg)

**The other way round.** Start at the inputs, write the result on the wire leaving each gate, and carry it to the next gate. The label on the last wire is the expression.

**Exam tip.** De Morgan changes both the letters and the sign. Changing only one of them is the usual wrong option.

**Quick check.** Which gate gives 1 only when its inputs are different?

<details>
<summary>Show the answer</summary>

XOR.

</details>

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q51.

### All the laws of Boolean algebra, one by one

Think of A and B as switches. "+" means OR and "·" means AND. Every law has two forms.

| Law | OR form | AND form | In plain words |
|---|---|---|---|
| Commutative | A + B = B + A | A·B = B·A | Order does not matter |
| Associative | (A + B) + C = A + (B + C) | (A·B)·C = A·(B·C) | Grouping does not matter |
| Distributive | A + B·C = (A + B)·(A + C) | A·(B + C) = A·B + A·C | One can be shared over the other |
| Identity | A + 0 = A | A·1 = A | 0 and 1 leave A unchanged |
| Null (domination, annulment) | A + 1 = 1 | A·0 = 0 | 1 wins in OR, 0 wins in AND |
| Idempotent | A + A = A | A·A = A | Repeating changes nothing |
| Complement (inverse) | A + A′ = 1 | A·A′ = 0 | A or its opposite is always on |
| Involution (double negation) | (A′)′ = A | | Two NOTs cancel |
| Absorption | A + A·B = A | A·(A + B) = A | The larger one swallows the smaller |
| Redundant literal | A + A′·B = A + B | A·(A′ + B) = A·B | The A′ is not needed |
| De Morgan | (A + B)′ = A′·B′ | (A·B)′ = A′ + B′ | Break the bar, change the sign |
| Consensus | A·B + A′·C + B·C = A·B + A′·C | (A + B)(A′ + C)(B + C) = (A + B)(A′ + C) | The third part is extra |
| Combining (adjacency) | A·B + A·B′ = A | (A + B)(A + B′) = A | Used in every K-map group |

**Duality:** change + to ·, · to +, 0 to 1 and 1 to 0, and one form becomes the other.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q6, Q10; [July 2018](../../previous-papers/july-2018-paper-2.md) Q93, Q99; [December 2018](../../previous-papers/2018.md?id=december-2018) Q11.

### Naming the laws: a favourite question

Recent papers give a list of laws and a list of formulas to match. Look for the **shape**:

| You see | It is |
|---|---|
| The same letters in another order | Commutative |
| Only the brackets move | Associative |
| One letter spread over a bracket | Distributive |
| A letter with 1 or 0, answer A | Identity |
| A letter with 1 or 0, answer 1 or 0 | Domination |
| A letter alone and again inside | Absorption |
| A bar over a whole bracket is broken | De Morgan |
| A letter with itself | Idempotent |
| A letter with its opposite | Complement |

**Trap:** x + y·z = (x + y)·(x + z) is **distributive**, although it looks strange.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q59; [June 2026](../../previous-papers/2026.md?id=june-2026) Q138.

### Commutative, associative and distributive laws, explained

**Commutative:** two switches side by side (OR) or one after another (AND) work the same if you exchange them.

**Associative:** a 3-input OR can be built from two 2-input ORs in any grouping.

```mermaid
flowchart LR
  A1[A] --> G1[OR]
  B1[B] --> G1
  G1 --> G2[OR] --> Y1["(A + B) + C"]
  C1[C] --> G2
```

**Distributive:** A·(B + C) = A·B + A·C looks like school algebra: "tea with (milk or sugar)" = "tea with milk, or tea with sugar". The left side needs 2 gates and the right side 3, so taking out a common letter saves a gate.

The second form, A + B·C = (A + B)·(A + C), is **not** true for ordinary numbers. Prove it:

1. (A + B)(A + C) = A·A + A·C + B·A + B·C
2. A·A = A, so it is A + A·C + A·B + B·C
3. Example: A·(1 + C + B) + B·C = A·1 + B·C = **A + B·C**

**Not every gate is associative.** AND, OR, XOR and XNOR are associative. NAND and NOR are commutative but **not** associative.

**Worked example.** A = 0, B = 0, C = 1. (A NAND B) NAND C = 1 NAND 1 = 0. A NAND (B NAND C) = 0 NAND 1 = 1. The answers differ.

### De Morgan's laws, proved and drawn

![De Morgan's laws as circuits: a NOR gate equals an AND gate with inverted inputs, and a NAND gate equals an OR gate with inverted inputs](../../assets/diagrams/de-morgan-circuits.svg)

| A | B | A + B | (A + B)′ | A′·B′ | A·B | (A·B)′ | A′ + B′ |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 |

Columns 4 and 5 match, and so do columns 7 and 8. That is a full proof.

**In gates:** NOR = AND with both inputs inverted. NAND = OR with both inputs inverted (a "bubbled OR").

**For many letters:** (A + B + C)′ = A′B′C′ and (ABC)′ = A′ + B′ + C′.

**Worked example.** Find the complement of F = A·B′ + C. Break the main bar first: (A·B′)′ · C′. Then (A·B′)′ = A′ + B. So F′ = **(A′ + B)·C′**.

**Worked example.** (A′ + B)′ = A·B′. **Wrong answer to avoid:** A + B′, where the sign was not changed.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q8; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q44; [December 2024](../../previous-papers/2024.md?id=december-2024) Q59.

### Absorption, idempotent and consensus, proved

- **Idempotent:** A + A = (A + A)·1 = (A + A)(A + A′) = A + A·A′ = A + 0 = A.
- **Absorption:** A + A·B = A·1 + A·B = A·(1 + B) = A·1 = A.
- **Redundant literal:** A + A′·B = (A + A′)(A + B) = 1·(A + B) = A + B.
- **Consensus:** B·C = B·C·(A + A′) = A·B·C + A′·B·C. The first is inside A·B and the second is inside A′·C, so B·C adds nothing.

**Worked example.** Simplify F = A·B + A·(B + C) + B·(B + C).

1. Distribute: A·B + A·B + A·C + B·B + B·C
2. Idempotent: A·B + A·C + B + B·C
3. Absorption: B swallows A·B and B·C
4. F = **B + A·C**

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q7; [December 2019](../../previous-papers/2019.md?id=december-2019) Q3.

### Laws of XOR and XNOR

![XOR gate built from four NAND gates](../../assets/diagrams/nand-xor.svg)

*XOR from exactly 4 NAND gates.*

| Rule | Result |
|---|---|
| A ⊕ 0 | A |
| A ⊕ 1 | A′ |
| A ⊕ A | 0 |
| A ⊕ A′ | 1 |
| A ⊕ B | A·B′ + A′·B |
| A ⊙ B | A·B + A′·B′ = (A ⊕ B)′ |
| A′ ⊕ B | (A ⊕ B)′ |

XOR is commutative and associative. If A ⊕ B = C, then A ⊕ C = B: this is why the same key can encrypt and decrypt.

AND distributes over XOR: A·(B ⊕ C) = A·B ⊕ A·C. OR does not.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q35.

### Gates with more than two inputs

AND, OR, NAND and NOR extend easily: a 3-input AND gives 1 only when all three are 1. A 3-input **XOR** gives 1 when the number of 1s is **odd**. This is why XOR is used for parity checks.

**Worked example.** A = 1, B = 1, C = 1. XOR: there are three 1s, an odd number, so the output is 1.

**Asked in:** [September 2022](../../previous-papers/2022.md?id=september-2022) Q6.

### Building other gates from NAND

![NOT, AND and OR gates built only from NAND gates](../../assets/diagrams/nand-universal.svg)

*NOT needs 1 NAND, AND needs 2 and OR needs 3.*

| Gate | NAND gates needed |
|---|---|
| NOT | 1 |
| AND | 2 |
| OR | 3 |
| XOR | 4 |
| NOR | 4 |
| XNOR | 5 |

With NOR gates, swap the pairs: OR needs 2, AND needs 3, NAND needs 4, XNOR needs 4 and XOR needs 5.

**Worked example.** OR from NAND: A + B = (A′·B′)′. Two NANDs make A′ and B′, and a third joins them.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q17.

### Integrated circuits and logic families

An **integrated circuit (IC)** is a small chip holding many gates. Chips are grouped by size: SSI (under about 10 gates), MSI, LSI and VLSI (many thousands or more).

- **TTL:** older standard. **ECL:** very fast, uses much power. **CMOS:** uses very little power when idle, so it is used in phones and computers.
- **Fan-out:** how many gate inputs one output can drive.
- **Propagation delay:** the time a gate takes to react.
- **Noise margin:** how much disturbance is allowed before 0 and 1 are confused.

**Positive logic** treats the high voltage as 1. **Negative logic** treats the low voltage as 1. A positive AND gate is a negative OR gate.

**Asked in:** [June 2026](../../previous-papers/2026.md?id=june-2026) Q67.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### From switch to computer

**Start here.** A computer is built in layers. Each layer hides the one below.

```mermaid
flowchart LR
  T[Transistor] --> G[Gate] --> B["Block: adder, register"] --> P["Processor"] --> S[Software]
```

**Integrated circuits** put many gates on one chip.

| Scale | Gates (rough) | Example |
|---|---|---|
| SSI | Under 10 | A few NAND gates |
| MSI | 10 to 200 | Decoder, counter |
| LSI | 200 to a few thousand | Small memory |
| VLSI | Many thousands and more | Processor |

Families: **TTL** (standard), **ECL** (fastest, uses most power), **MOS** (dense), **CMOS** (lowest static power, used today).

## Practice

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Gates.* Match each gate with its rule.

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

</details>

**Q2.** *De Morgan.* (A + B′)′ is equal to

- (A) A′ + B
- (B) A′B
- (C) A′B′
- (D) AB′

<details><summary>Show answer</summary>

**(B)** A′B

Break the bar, change + into ·, and each letter changes: A′ · B.

</details>

**Q3.** *Simplify.* AB + AB′ + A′B simplifies to

- (A) A
- (B) A′ + B′
- (C) A + B
- (D) AB

<details><summary>Show answer</summary>

**(C)** A + B

AB + AB′ = A. Then A + A′B = A + B.

</details>

**Q4.** *XOR facts.* Which are true?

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

</details>

## Past papers

11 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 67 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 59 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 51 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 59 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 35 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 44 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 6 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 3 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 7, 11, 17 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q7: Why is ECL fast?
