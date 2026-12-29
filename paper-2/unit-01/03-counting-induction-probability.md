# Counting, induction and probability

[Back to Unit 1](../01-discrete-structures-optimization.md)

**Syllabus covered:** basics of counting; pigeonhole principle; permutations and combinations; inclusion-exclusion; mathematical induction; probability; Bayes' theorem.

## Basics of counting

**Start here.** Two rules solve most questions.

- **Product rule:** step 1 *and then* step 2. Multiply.
- **Sum rule:** one kind *or* another kind, with no overlap. Add.

**Worked example.** A password has 2 letters and then 3 digits: 26² × 10³ = **676,000**. If the characters may not repeat: 26 × 25 × 10 × 9 × 8 = **468,000**.

"At least one" is easier by the opposite: total − none. Four-bit strings with at least one 1: 16 − 1 = **15**.

## Permutations and combinations

```mermaid
flowchart TD
  Q{Does order matter?} -->|Yes| A{May items repeat?}
  Q -->|No| B{May items repeat?}
  A -->|Yes| C["nʳ"]
  A -->|No| D["P(n, r) = n!/(n − r)!"]
  B -->|No| E["C(n, r) = n!/(r!(n − r)!)"]
  B -->|Yes| F["C(n + r − 1, r)"]
```

| Case | n = 5, r = 3 | Example |
|---|---|---|
| Order, repeat | 125 | PIN with 5 symbols |
| Order, no repeat | 60 | Gold, silver, bronze |
| No order, no repeat | 10 | Choose a team |
| No order, repeat | 35 | Three scoops from five flavours |

- **Repeated letters.** MISSISSIPPI: 11!/(4! 4! 2!) = **34,650**.
- **Round table:** (n − 1)! seatings. For a necklace that can be flipped: (n − 1)!/2.
- **Stars and bars.** x + y + z = 10 with x, y, z ≥ 0: C(12, 2) = **66**. If each is at least 1: C(9, 2) = **36**.
- **Pascal:** C(n, r) = C(n − 1, r − 1) + C(n − 1, r). **Sum of a row** = 2ⁿ.
- **Binomial theorem:** the term in xʳ of (1 + x)ⁿ is C(n, r)xʳ.

## Pigeonhole principle

**Start here.** Put 5 pigeons in 4 holes and some hole has at least 2.

> n items in k boxes: some box has at least **⌈n/k⌉** items.

- Among 100 people, at least ⌈100/12⌉ = **9** share a birth month.
- **Fewest items to be sure of m in one box:** k(m − 1) + 1. To be sure of 3 socks of one colour from 4 colours: 4 × 2 + 1 = **9**.

**Trap.** It says that a box exists. It does not say which one.

## Inclusion-exclusion

**Start here.** If you add two overlapping groups, the overlap is counted twice, so subtract it once.

- ∣A ∪ B∣ = ∣A∣ + ∣B∣ − ∣A ∩ B∣
- ∣A ∪ B ∪ C∣ = singles − pairs + triple

![Venn diagram of developers who know Java, Python and SQL](../../assets/diagrams/inclusion-exclusion.svg)

Java 38, Python 23, SQL 23. The pairs are 8, 10 and 7, and all three is 3. So 84 − 25 + 3 = **62** know at least one.

**Derangements** (nobody gets their own item): Dₙ = n!(1 − 1/1! + 1/2! − … ± 1/n!). The values are 0, 1, 2, 9, 44, 265 for n = 1 to 6.

**Euler's φ** also comes from it: φ(60) = 60 × 1/2 × 2/3 × 4/5 = **16**.

## Mathematical induction

**Start here.** Think of dominoes. The first one falls, and each one knocks over the next. So all of them fall.

```mermaid
flowchart LR
  B["Base: P(1) is true"] --> K["Assume P(k)"]
  K --> N["Prove P(k + 1)"]
  N --> A["P(n) for all n ≥ 1"]
```

**Worked example.** Show that 1 + 3 + … + (2n − 1) = n².

1. Base: 1 = 1².
2. Assume the sum of the first k is k².
3. Add the next odd number: k² + (2k + 1) = (k + 1)². Done.

**Strong induction** assumes P(1), …, P(k) together. Use it when a case depends on earlier ones, as in "every n ≥ 2 has a prime factor". Ordinary induction, strong induction and the well-ordering principle are equivalent.

**Trap.** Without the base case a false claim can be "proved": if n = n + 1 is assumed for k, it follows for k + 1.

## Recurrences and generating functions

**Linear recurrence.** For aₙ = 5aₙ₋₁ − 6aₙ₋₂ with a₀ = 1, a₁ = 4, solve r² − 5r + 6 = 0. The roots are 2 and 3. So aₙ = A·2ⁿ + B·3ⁿ with A + B = 1 and 2A + 3B = 4. This gives A = −1, B = 2: **aₙ = 2·3ⁿ − 2ⁿ**.

With a double root r, use (A + Bn)rⁿ. **Generating function:** 1/(1 − x) = 1 + x + x² + …

## Probability

**Start here.** With equally likely outcomes, P = favourable ÷ total.

| Rule | Form |
|---|---|
| Complement | P(not A) = 1 − P(A) |
| Addition | P(A ∪ B) = P(A) + P(B) − P(A ∩ B) |
| Conditional | P(A given B) = P(A ∩ B)/P(B) |
| Independent | P(A ∩ B) = P(A)·P(B) |
| Mutually exclusive | P(A ∩ B) = 0 |

**Trap.** Mutually exclusive events with non-zero probability are **never** independent. If one occurs, the other cannot.

**Worked example.** Two dice. P(sum 7) = 6/36 = **1/6**. P(sum 7 given that the first is 4) is also 1/6, so these two events are independent.

| Distribution | Use | Mean | Variance |
|---|---|---|---|
| Binomial (n, p) | Successes in n trials | np | np(1 − p) |
| Geometric (p) | Trials up to the first success | 1/p | (1 − p)/p² |
| Poisson (λ) | Rare events in an interval | λ | λ |

**Linearity:** E(X + Y) = E(X) + E(Y), even if X and Y are **dependent**. If n people take hats at random, the expected number of correct hats is n × 1/n = 1.

## Bayes' theorem

**Start here.** You know how often a cause gives a result. Bayes turns it round: you saw the result, so how likely is the cause?

> P(cause given result) = P(result given cause) × P(cause) ÷ P(result)

**Worked example.** 1% of code changes have a serious bug. A scanner flags 90% of the bad changes and 5% of the good ones. A change is flagged. How likely is a bug? Take 10,000 changes:

```mermaid
flowchart LR
  A[10,000 changes] --> B[100 bad]
  A --> G[9,900 good]
  B --> BF[90 flagged]
  B --> BN[10 missed]
  G --> GF[495 flagged]
  G --> GN[9,405 clear]
```

P = 90/(90 + 495) = **0.154**, or about 15%. The bug is rare, so most flags are false. Ignoring this is the *base rate fallacy*.

## Check yourself

1. How many 3-digit even numbers can be made from 1, 2, 3, 4, 5 without repeating a digit?
2. How many cards must be drawn from a pack of 52 to be sure of 4 of the same suit?
3. How many numbers from 1 to 100 are divisible by 2 or 5?
4. Box A has 3 red and 1 blue ball. Box B has 1 red and 3 blue. A box is picked at random and a red ball is drawn. Find P(box A).

<details>
<summary>Show answers</summary>

1. **24**. Two choices for the last digit, then 4 × 3.
2. **13**. 4 × 3 + 1.
3. **60**. 50 + 20 − 10.
4. **3/4**. (3/4)/(3/4 + 1/4); the halves cancel.

</details>
