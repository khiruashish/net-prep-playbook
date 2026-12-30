# Counting and induction

[Unit 1: Discrete Structures and Optimization](../01-discrete-structures-optimization.md)

*Counting without listing: permutations, combinations, pigeonhole, inclusion-exclusion, mathematical induction*

**Exam weight:** 30 questions in 13 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

Counting means finding "how many ways" without writing them all down.

- **Product rule:** 3 shirts and 4 trousers give 3 × 4 = 12 outfits.
- **Sum rule:** 3 buses or 2 trains to a city give 3 + 2 = 5 choices.
- **Permutation:** order matters. nPr = n! / (n−r)!. Choosing a captain and a vice-captain is a permutation.
- **Combination:** order does not matter. nCr = n! / (r!(n−r)!). Choosing two friends for a movie is a combination.

The sign n! ("n factorial") means n × (n−1) × … × 1. So 4! = 24.

**Pigeonhole principle:** 13 people must include two born in the same month, because there are only 12 months.

**Inclusion-exclusion:** |A ∪ B| = |A| + |B| − |A ∩ B|. We subtract the overlap because it was counted twice.

**Mathematical induction** proves a rule for all numbers, like falling dominoes. First show it works for 1. Then show that if it works for k, it also works for k + 1.

**Worked example.** In a class, 20 like cricket, 15 like football and 5 like both. How many like at least one? 20 + 15 − 5 = 30.

**Worked example.** Arrange the letters of LEVEL. There are 5 letters, with L twice and E twice: 5! / (2! × 2!) = 120 / 4 = 30.

**Exam tip.** Ways to share n identical items among r people: C(n+r−1, r−1).

**Quick check.** How many handshakes happen if 6 people each shake hands once with everyone?

<details>
<summary>Show the answer</summary>

6C2 = 15.

</details>

### Which counting rule should I use?

Ask two questions: does order matter, and can items repeat?

```mermaid
flowchart TD
  A{"Does the order matter?"} -->|Yes| B{"Repeats allowed?"}
  A -->|No| C{"Repeats allowed?"}
  B -->|Yes| D["n^r"]
  B -->|No| E["n! / (n − r)!"]
  C -->|Yes| F["C(n + r − 1, r)"]
  C -->|No| G["C(n, r)"]
```

| | Order matters | Order does not matter |
|---|---|---|
| No repeats | nPr = n!/(n−r)! | nCr = n!/(r!(n−r)!) |
| Repeats allowed | nʳ | C(n+r−1, r) |

**Worked example.** Choose 2 letters from {A, B, C}. Order, no repeat: 6 (AB, BA, AC, CA, BC, CB). No order, no repeat: 3. Order with repeat: 9. No order with repeat: 6.

**Worked example.** How many 4-digit PINs are there? Repeats are allowed and order matters: 10⁴ = 10,000.

**Asked in:** [June 2025](../../previous-papers/2025.md?id=june-2025) Q1.

### Arrangements with repeated letters, and poker hands

**Worked example.** BANANA has 6 letters: A three times, N twice. 6!/(3! 2!) = 720/12 = **60**.

**Worked example.** 5 cards from 52: 52C5 = **2,598,960**.

**Circular arrangements:** (n − 1)!, because turning the table changes nothing. Six people round a table: 120. For a necklace that can be turned over: (n − 1)!/2.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q4; [July 2018](../../previous-papers/july-2018-paper-2.md) Q80.

### Stars and bars, worked

How many ways can x + y + z = 7 with whole numbers from 0? Draw 7 stars and 2 bars: ★★|★★★★|★ means 2 + 4 + 1. Choose the places of the bars: C(9, 2) = **36**.

**General:** x₁ + … + xᵣ = n has C(n + r − 1, r − 1) answers.

**If each must be at least 1:** give one to each first, then C(n − 1, r − 1). Example: x + y + z = 7 with all ≥ 1: C(6, 2) = 15.

**Minimum values:** subtract them first. Example: x ≥ 2, y ≥ 1, z ≥ 0, sum 7: spread the other 4: C(6, 2) = 15.

The same formula counts 7 equal balls in 3 different boxes.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q2; [June 2023](../../previous-papers/2023.md?id=june-2023) Q50; [June 2026](../../previous-papers/2026.md?id=june-2026) Q52.

### Onto functions, equal boxes and climbing stairs

**Every person gets at least one job.** Count all ways, then use inclusion and exclusion.

**Worked example.** 4 different jobs, 3 people: 3⁴ − 3 × 2⁴ + 3 × 1⁴ = 81 − 48 + 3 = **36**.

**Equal books in equal boxes:** only the group sizes matter. Example: 5 equal books in at most 3 equal boxes: 5; 4+1; 3+2; 3+1+1; 2+2+1: **5** ways.

**Stairs, one or two at a time:** the last move was 1 or 2, so ways(n) = ways(n − 1) + ways(n − 2): 1, 2, 3, 5, 8. Example: 5 stairs: 8 ways (Fibonacci numbers).

**Several letters in a power:** the number in front of xᵃyᵇzᶜ in (x + y + z)ⁿ is n!/(a! b! c!). Example: x²yz in the 4th power: 24/2 = **12**.

**Always divisible:** n³ − n = (n − 1)n(n + 1), three neighbours, so 6 divides it.

**Asked in:** [November 2020](../../previous-papers/2020.md?id=november-2020) Q2, Q80; [November 2021](../../previous-papers/2021.md?id=november-2021) Q23, Q25; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q2, Q3.

### Adding up all numbers made from given digits

Make every 3-digit number from the digits 1, 3 and 5, each used once. What is their sum?

1. There are 3! = 6 numbers.
2. In each place every digit appears 6/3 = 2 times.
3. The digits add up to 9, so each place adds 2 × 9 = 18.
4. Sum = 18 × (100 + 10 + 1) = 18 × 111 = **1998**.

Check: 135 + 153 + 315 + 351 + 513 + 531 = 1998.

**General:** (n − 1)! × (sum of the digits) × 11…1 (n ones), for n different digits.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q70.

### Pigeonhole principle in detail

If n items go into k boxes, some box holds at least ⌈n/k⌉ items. (⌈ ⌉ means round up.)

**Worked example.** 100 people: at least ⌈100/12⌉ = 9 share a birth month.

**Worked example.** How many people are needed so that surely 3 share a birth month? In the worst case each month has 2: 24 people. One more makes **25**.

**Formula:** to force r items into one of k boxes you need k(r − 1) + 1.

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q7; [November 2021](../../previous-papers/2021.md?id=november-2021) Q24; [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q4.

### Inclusion-exclusion for three sets

Add the singles, subtract the pairs, add back the triple:

|A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|

**Worked example.** Numbers from 1 to 100 divisible by 2, 3 or 5. Singles: 50 + 33 + 20 = 103. Pairs (by 6, 10, 15): 16 + 10 + 6 = 32. Triple (by 30): 3. Total 103 − 32 + 3 = **74**.

**Derangement:** nobody gets their own item. For 1, 2, 3, 4, 5 items the counts are 0, 1, 2, 9, 44.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q4; [June 2019](../../previous-papers/2019.md?id=june-2019) Q3; [November 2020](../../previous-papers/2020.md?id=november-2020) Q1; [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) Q79; [June 2025](../../previous-papers/2025.md?id=june-2025) Q35; [June 2026](../../previous-papers/2026.md?id=june-2026) Q56.

### Counting multiples in a range

Multiples of k from 1 to N: ⌊N/k⌋. Include 0 and negative numbers if the range has them.

**Worked example.** Multiples of 6 from 0 to 100: 0, 6, …, 96: 17 of them.

**Worked example.** Multiples of 6 from −6 to 34: −6, 0, 6, 12, 18, 24, 30: 7.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q4; [June 2023](../../previous-papers/2023.md?id=june-2023) Q23.

### Mathematical induction, a full proof

Show that 1 + 2 + … + n = n(n + 1)/2.

```mermaid
flowchart TD
  N0["Base: true for n = 1"] --> N1
  N1["Assume it is true for k"] --> N2
  N2["Prove it for k + 1"] --> N3
  N3["So it is true for every n"]
```

1. **Base step.** n = 1: left side 1, right side 1 × 2/2 = 1. True.
2. **Assume** it is true for n = k: the sum to k is k(k + 1)/2.
3. **Show** it for k + 1: k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2. This is the formula with n = k + 1. Done.

**Strong induction** assumes it is true for all numbers up to k, not only k. Use it when the next case depends on several earlier ones.

### Binomial theorem and recurrence

(a + b)ⁿ is the sum of C(n, r) aⁿ⁻ʳ bʳ. So (a + b)³ = a³ + 3a²b + 3ab² + b³. Putting a = b = 1 shows that all the C(n, r) add up to 2ⁿ.

A **recurrence** defines a term from earlier terms, such as Fibonacci: F(n) = F(n−1) + F(n−2).

**Worked example.** Solve a(n) = 5a(n−1) − 6a(n−2). Write r² − 5r + 6 = 0, so r = 2 or 3. The answer has the form a(n) = A·2ⁿ + B·3ⁿ. Find A and B from the first two terms.

### Working out a recurrence forwards and backwards

**Worked example.** F(0) = 1, F(1) = 2, F(n) = F(n−1) + 2F(n−2). F(2) = 4, F(3) = 8, F(4) = 16. The pattern is 2ⁿ.

**Backwards:** if h(n) = 2h(n−1) + 4 and h(4) = 92, then h(3) = (92 − 4)/2 = 44, h(2) = 20, h(1) = 8, h(0) = 2.

**Catalan numbers** 1, 1, 2, 5, 14, 42 count brackets, binary trees and stack orders: C(2n, n)/(n + 1).

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q24; [December 2016](../../previous-papers/december-2016-paper-2.md) Q1.

### Clock (modular) arithmetic

a mod n is the remainder. a ≡ b (mod n) means that n divides a − b.

**Worked example.** It is 4 o'clock on a 12-hour clock. After 101 hours: 101 mod 12 = 5, so it is **9 o'clock**.

You may take remainders at any step: (a + b) mod n = ((a mod n) + (b mod n)) mod n. The same goes for ×. **Do not** do this with division.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q1.

### Prime factors and divisors

Every whole number above 1 is a product of primes in only one way.

**Worked example.** 360 = 2³ × 3² × 5. It has 3 **distinct** primes. Number of divisors: (3 + 1)(2 + 1)(1 + 1) = **24**.

**GCD × LCM** = product of the two numbers. Example: 12 and 18: 6 × 36 = 216 = 12 × 18.

**Triangles from dots:** choose 3 dots, then subtract those on one line. Example: 10 dots with 4 on a line: C(10,3) − C(4,3) = 120 − 4 = 116.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q27; [June 2025](../../previous-papers/2025.md?id=june-2025) Q87; [June 2026](../../previous-papers/2026.md?id=june-2026) Q53.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Basics of counting

**Start here.** Two rules solve most questions.

- **Product rule:** step 1 *and then* step 2. Multiply.
- **Sum rule:** one kind *or* another kind, with no overlap. Add.

**Worked example.** A password has 2 letters and then 3 digits: 26² × 10³ = **676,000**. If the characters may not repeat: 26 × 25 × 10 × 9 × 8 = **468,000**.

"At least one" is easier by the opposite: total − none. Four-bit strings with at least one 1: 16 − 1 = **15**.

### Permutations and combinations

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

### Pigeonhole principle

**Start here.** Put 5 pigeons in 4 holes and some hole has at least 2.

> n items in k boxes: some box has at least **⌈n/k⌉** items.

- Among 100 people, at least ⌈100/12⌉ = **9** share a birth month.
- **Fewest items to be sure of m in one box:** k(m − 1) + 1. To be sure of 3 socks of one colour from 4 colours: 4 × 2 + 1 = **9**.

**Trap.** It says that a box exists. It does not say which one.

### Inclusion-exclusion

**Start here.** If you add two overlapping groups, the overlap is counted twice, so subtract it once.

- ∣A ∪ B∣ = ∣A∣ + ∣B∣ − ∣A ∩ B∣
- ∣A ∪ B ∪ C∣ = singles − pairs + triple

![Venn diagram of developers who know Java, Python and SQL](../../assets/diagrams/inclusion-exclusion.svg)

Java 38, Python 23, SQL 23. The pairs are 8, 10 and 7, and all three is 3. So 84 − 25 + 3 = **62** know at least one.

**Derangements** (nobody gets their own item): Dₙ = n!(1 − 1/1! + 1/2! − … ± 1/n!). The values are 0, 1, 2, 9, 44, 265 for n = 1 to 6.

**Euler's φ** also comes from it: φ(60) = 60 × 1/2 × 2/3 × 4/5 = **16**.

### Mathematical induction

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

### Recurrences and generating functions

**Linear recurrence.** For aₙ = 5aₙ₋₁ − 6aₙ₋₂ with a₀ = 1, a₁ = 4, solve r² − 5r + 6 = 0. The roots are 2 and 3. So aₙ = A·2ⁿ + B·3ⁿ with A + B = 1 and 2A + 3B = 4. This gives A = −1, B = 2: **aₙ = 2·3ⁿ − 2ⁿ**.

With a double root r, use (A + Bn)rⁿ. **Generating function:** 1/(1 − x) = 1 + x + x² + …

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many 3-digit even numbers can be made from 1, 2, 3, 4, 5 without repeating a digit?
2. How many cards must be drawn from a pack of 52 to be sure of 4 of the same suit?
3. How many numbers from 1 to 100 are divisible by 2 or 5?

<details>
<summary>Show answers</summary>

1. **24**. Two choices for the last digit, then 4 × 3.
2. **13**. 4 × 3 + 1.
3. **60**. 50 + 20 − 10.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Pigeonhole.* How many people must be in a room so that at least 4 were born in the same month?

- (A) 13
- (B) 48
- (C) 37
- (D) 36

<details><summary>Show answer</summary>

**(C)** 37

With 36 people every month could have exactly 3. One more gives a fourth: 12 × 3 + 1 = 37.

</details>

**Q2.** *Inclusion-exclusion.* How many numbers from 1 to 300 divide by 4 or by 6?

- (A) 75
- (B) 125
- (C) 112
- (D) 100

<details><summary>Show answer</summary>

**(D)** 100

75 + 50 − 25 (those that divide by 12) = 100.

</details>

**Q3.** *Stars and bars.* In how many ways can 9 equal pens go to 4 children?

- (A) 495
- (B) 220
- (C) 126
- (D) 84

<details><summary>Show answer</summary>

**(B)** 220

C(9 + 3, 3) = C(12, 3) = 220.

</details>

**Q4.** *Letters.* How many different arrangements has the word LEVEL?

- (A) 20
- (B) 60
- (C) 30
- (D) 120

<details><summary>Show answer</summary>

**(C)** 30

5!/(2! × 2!) = 120/4 = 30, because L and E each occur twice.

</details>

**Q5.** *Bit strings.* How many 7-bit words begin with 11 or end with 0?

- (A) 64
- (B) 80
- (C) 96
- (D) 112

<details><summary>Show answer</summary>

**(B)** 80

32 + 64 − 16 = 80.

</details>

**Q6.** *Onto functions.* In how many ways can 5 different tasks go to 2 people if each person gets at least one?

- (A) 10
- (B) 25
- (C) 32
- (D) 30

<details><summary>Show answer</summary>

**(D)** 30

2⁵ − 2 = 30. The two cases where one person gets everything are removed.

</details>

**Q7.** *Proof by induction.* Put the steps of a proof by induction in order.

- **A.** Show that P(1) is true
- **B.** Show that P(k + 1) is then true
- **C.** State what P(n) says
- **D.** Assume that P(k) is true

Options:

- (A) C, A, D, B
- (B) C, D, B, A
- (C) C, B, D, A
- (D) D, C, A, B

<details><summary>Show answer</summary>

**(A)** C, A, D, B

P(1) starts the chain. The step from k to k + 1 keeps it going.

</details>

**Q8.** *Combinations.* Read the assertion and the reason, then choose.

- **Assertion A:** C(20, 17) = C(20, 3).
- **Reason R:** C(n, r) = C(n, r + 1) for all n and r.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(C)** A is true, but R is false

Choosing 17 things to take is the same as choosing 3 to leave: C(n, r) = C(n, n − r). R fails for C(4, 1) = 4 and C(4, 2) = 6.

</details>

## Past papers

24 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 52, 53, 56 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 1, 35, 87 |
| [June 2024 (re-exam, August)](../../previous-papers/2024.md?id=june-2024-re-exam-august) | 79 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 23, 27, 50, 70 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 2, 3, 4 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 23, 24, 25 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 1, 2, 80 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 2, 3, 7 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 4 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 2](../../previous-papers/december-2016-paper-2.md)

- Q1: Values of a recursive sequence F(n) = (10F(n−1) + 100)/F(n−2).
- Q4: Multiples of 6 between 0 and 100, and −6 and 34.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q24: h(4) = 88. Find h(0) = k.

[November 2017, Paper 2](../../previous-papers/november-2017-paper-2.md)

- Q1: The time is 4. What is it after 101 hours?
- Q4: Different arrangements of BANANA.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q80: Number of five-card hands.
