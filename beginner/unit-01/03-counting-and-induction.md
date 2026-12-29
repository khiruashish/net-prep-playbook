# Counting and induction

[Back to Unit 1 lessons](../unit-01.md) · [Detailed notes for this unit](../../paper-2/01-discrete-structures-optimization.md)

*Counting without listing: permutations, combinations, pigeonhole, inclusion-exclusion, mathematical induction*

**In this lesson:** the basics; Which counting rule should I use?; Pigeonhole principle in detail; Inclusion-exclusion for three sets; Mathematical induction, a full proof; Binomial theorem and recurrence; Clock (modular) arithmetic; Counting multiples in a range; Arrangements with repeated letters, and poker hands; Working out a recurrence forwards and backwards; Stars and bars, worked; Prime factors and divisors; Onto functions, equal boxes and climbing stairs; Adding up all numbers made from given digits.

**Exam weight:** 30 questions in 13 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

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

## Which counting rule should I use?

Ask two questions: does order matter, and can items repeat?

| | Order matters | Order does not matter |
|---|---|---|
| No repeats | nPr = n!/(n−r)! | nCr = n!/(r!(n−r)!) |
| Repeats allowed | nʳ | C(n+r−1, r) |

**Worked example.** Choose 2 letters from {A, B, C}. Order, no repeat: 6 (AB, BA, AC, CA, BC, CB). No order, no repeat: 3. Order with repeat: 9. No order with repeat: 6.

**Worked example.** How many 4-digit PINs are there? Repeats are allowed and order matters: 10⁴ = 10,000.

**Asked in:** [June 2025](../../previous-papers/sessions/june-2025.md) Q1.

## Pigeonhole principle in detail

If n items go into k boxes, some box holds at least ⌈n/k⌉ items. (⌈ ⌉ means round up.)

**Worked example.** 100 people: at least ⌈100/12⌉ = 9 share a birth month.

**Worked example.** How many people are needed so that surely 3 share a birth month? In the worst case each month has 2: 24 people. One more makes **25**.

**Formula:** to force r items into one of k boxes you need k(r − 1) + 1.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q7; [November 2021](../../previous-papers/sessions/november-2021.md) Q24; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q4.

## Inclusion-exclusion for three sets

Add the singles, subtract the pairs, add back the triple:

|A ∪ B ∪ C| = |A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|

**Worked example.** Numbers from 1 to 100 divisible by 2, 3 or 5. Singles: 50 + 33 + 20 = 103. Pairs (by 6, 10, 15): 16 + 10 + 6 = 32. Triple (by 30): 3. Total 103 − 32 + 3 = **74**.

**Derangement:** nobody gets their own item. For 1, 2, 3, 4, 5 items the counts are 0, 1, 2, 9, 44.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q4; [June 2019](../../previous-papers/sessions/june-2019.md) Q3; [November 2020](../../previous-papers/sessions/november-2020.md) Q1; [June 2024 (re-exam, August)](../../previous-papers/sessions/june-2024-re-exam-august.md) Q79; [June 2025](../../previous-papers/sessions/june-2025.md) Q35; [June 2026](../../previous-papers/sessions/june-2026.md) Q56.

## Mathematical induction, a full proof

Show that 1 + 2 + … + n = n(n + 1)/2.

1. **Base step.** n = 1: left side 1, right side 1 × 2/2 = 1. True.
2. **Assume** it is true for n = k: the sum to k is k(k + 1)/2.
3. **Show** it for k + 1: k(k + 1)/2 + (k + 1) = (k + 1)(k + 2)/2. This is the formula with n = k + 1. Done.

**Strong induction** assumes it is true for all numbers up to k, not only k. Use it when the next case depends on several earlier ones.

## Binomial theorem and recurrence

(a + b)ⁿ is the sum of C(n, r) aⁿ⁻ʳ bʳ. So (a + b)³ = a³ + 3a²b + 3ab² + b³. Putting a = b = 1 shows that all the C(n, r) add up to 2ⁿ.

A **recurrence** defines a term from earlier terms, such as Fibonacci: F(n) = F(n−1) + F(n−2).

**Worked example.** Solve a(n) = 5a(n−1) − 6a(n−2). Write r² − 5r + 6 = 0, so r = 2 or 3. The answer has the form a(n) = A·2ⁿ + B·3ⁿ. Find A and B from the first two terms.

## Clock (modular) arithmetic

a mod n is the remainder. a ≡ b (mod n) means that n divides a − b.

**Worked example.** It is 4 o'clock on a 12-hour clock. After 101 hours: 101 mod 12 = 5, so it is **9 o'clock**.

You may take remainders at any step: (a + b) mod n = ((a mod n) + (b mod n)) mod n. The same goes for ×. **Do not** do this with division.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q1.

## Counting multiples in a range

Multiples of k from 1 to N: ⌊N/k⌋. Include 0 and negative numbers if the range has them.

**Worked example.** Multiples of 6 from 0 to 100: 0, 6, …, 96: 17 of them.

**Worked example.** Multiples of 6 from −6 to 34: −6, 0, 6, 12, 18, 24, 30: 7.

**Asked in:** [December 2016](../../previous-papers/december-2016-paper-2.md) Q4; [June 2023](../../previous-papers/sessions/june-2023.md) Q23.

## Arrangements with repeated letters, and poker hands

**Worked example.** BANANA has 6 letters: A three times, N twice. 6!/(3! 2!) = 720/12 = **60**.

**Worked example.** 5 cards from 52: 52C5 = **2,598,960**.

**Circular arrangements:** (n − 1)!, because turning the table changes nothing. Six people round a table: 120. For a necklace that can be turned over: (n − 1)!/2.

**Asked in:** [November 2017](../../previous-papers/november-2017-paper-2.md) Q4; [July 2018](../../previous-papers/july-2018-paper-2.md) Q80.

## Working out a recurrence forwards and backwards

**Worked example.** F(0) = 1, F(1) = 2, F(n) = F(n−1) + 2F(n−2). F(2) = 4, F(3) = 8, F(4) = 16. The pattern is 2ⁿ.

**Backwards:** if h(n) = 2h(n−1) + 4 and h(4) = 92, then h(3) = (92 − 4)/2 = 44, h(2) = 20, h(1) = 8, h(0) = 2.

**Catalan numbers** 1, 1, 2, 5, 14, 42 count brackets, binary trees and stack orders: C(2n, n)/(n + 1).

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q24; [December 2016](../../previous-papers/december-2016-paper-2.md) Q1.

## Stars and bars, worked

How many ways can x + y + z = 7 with whole numbers from 0? Draw 7 stars and 2 bars: ★★|★★★★|★ means 2 + 4 + 1. Choose the places of the bars: C(9, 2) = **36**.

**General:** x₁ + … + xᵣ = n has C(n + r − 1, r − 1) answers.

**If each must be at least 1:** give one to each first, then C(n − 1, r − 1). Example: x + y + z = 7 with all ≥ 1: C(6, 2) = 15.

**Minimum values:** subtract them first. Example: x ≥ 2, y ≥ 1, z ≥ 0, sum 7: spread the other 4: C(6, 2) = 15.

The same formula counts 7 equal balls in 3 different boxes.

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q2; [June 2023](../../previous-papers/sessions/june-2023.md) Q50; [June 2026](../../previous-papers/sessions/june-2026.md) Q52.

## Prime factors and divisors

Every whole number above 1 is a product of primes in only one way.

**Worked example.** 360 = 2³ × 3² × 5. It has 3 **distinct** primes. Number of divisors: (3 + 1)(2 + 1)(1 + 1) = **24**.

**GCD × LCM** = product of the two numbers. Example: 12 and 18: 6 × 36 = 216 = 12 × 18.

**Triangles from dots:** choose 3 dots, then subtract those on one line. Example: 10 dots with 4 on a line: C(10,3) − C(4,3) = 120 − 4 = 116.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q27; [June 2025](../../previous-papers/sessions/june-2025.md) Q87; [June 2026](../../previous-papers/sessions/june-2026.md) Q53.

## Onto functions, equal boxes and climbing stairs

**Every person gets at least one job.** Count all ways, then use inclusion and exclusion.

**Worked example.** 4 different jobs, 3 people: 3⁴ − 3 × 2⁴ + 3 × 1⁴ = 81 − 48 + 3 = **36**.

**Equal books in equal boxes:** only the group sizes matter. Example: 5 equal books in at most 3 equal boxes: 5; 4+1; 3+2; 3+1+1; 2+2+1: **5** ways.

**Stairs, one or two at a time:** the last move was 1 or 2, so ways(n) = ways(n − 1) + ways(n − 2): 1, 2, 3, 5, 8. Example: 5 stairs: 8 ways (Fibonacci numbers).

**Several letters in a power:** the number in front of xᵃyᵇzᶜ in (x + y + z)ⁿ is n!/(a! b! c!). Example: x²yz in the 4th power: 24/2 = **12**.

**Always divisible:** n³ − n = (n − 1)n(n + 1), three neighbours, so 6 divides it.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q2, Q80; [November 2021](../../previous-papers/sessions/november-2021.md) Q23, Q25; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q2, Q3.

## Adding up all numbers made from given digits

Make every 3-digit number from the digits 1, 3 and 5, each used once. What is their sum?

1. There are 3! = 6 numbers.
2. In each place every digit appears 6/3 = 2 times.
3. The digits add up to 9, so each place adds 2 × 9 = 18.
4. Sum = 18 × (100 + 10 + 1) = 18 × 111 = **1998**.

Check: 135 + 153 + 315 + 351 + 513 + 531 = 1998.

**General:** (n − 1)! × (sum of the digits) × 11…1 (n ones), for n different digits.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q70.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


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

## Practise this lesson

[8 original questions with answers](../../practice/most-asked/01-counting-and-induction.md), in the style of the exam.

---

[Previous: Sets and relations](../unit-01/02-sets-and-relations.md) · [Next: Probability](../unit-01/04-probability.md)
