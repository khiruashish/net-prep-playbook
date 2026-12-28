# Paper 1, Unit 5: Mathematical Reasoning and Aptitude

[Back to index](../README.md)

## 1. Syllabus checklist

- [ ] Types of reasoning
- [ ] Number series, letter series, codes and relationships
- [ ] Fraction, time and distance, ratio, proportion, percentage
- [ ] Profit and loss, interest and discounting, averages

Compared with the official UGC NET syllabus PDF (code 00) on 26 December 2026. It says that five questions are set from each unit.

## 2. Concept notes

### 2.1 Types of reasoning

- **Deductive:** from a general rule to a certain conclusion.
- **Inductive:** from cases to a probable general rule.
- **Abductive:** from an observation to the best explanation ("The road is wet; probably it rained").
- **Analogical:** from similarity.

### 2.2 Number series

Check in this order:

1. **Differences:** constant? rising by a pattern?
2. **Second differences.**
3. **Ratios:** ×2, ×3, or ×2 + 1.
4. **Squares, cubes** and nearby values: n² ± 1, n³ ± 1, n² + n.
5. **Primes:** 2, 3, 5, 7, 11, 13, 17, 19, 23.
6. **Two mixed series** in alternate places.
7. **Sum of previous terms** (Fibonacci).

### 2.3 Letter series

| A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |

| N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 |

Remember **EJOTY** = 5, 10, 15, 20, 25. The reverse of a letter has position **27 − position** (A and Z, B and Y).

### 2.4 Codes

Common rules: shift every letter by k, shift by increasing amounts, reverse the word, use opposite letters, or use position sums. Always test a guessed rule on **all** letters.

### 2.5 Blood relations and directions

- Draw a small family tree. Put generations on different rows. "Only son of my grandfather" (paternal) is the father.
- **Never assume gender from a name.** Use only what is stated.
- For directions, draw a sketch. Right of north is east. Use Pythagoras for the shortest distance.
- Morning sun is in the east, so shadows fall west; in the evening shadows fall east.

### 2.6 Percentages and ratios

- x% means x/100. 12.5% = 1/8, 16⅔% = 1/6, 33⅓% = 1/3.
- **x% of y = y% of x.** So 18% of 50 = 50% of 18 = 9.
- Successive changes *multiply*. +20% then −20% is 1.2 × 0.8 = 0.96, a 4% loss.
- To combine A : B = 2 : 3 and B : C = 4 : 5, make B equal: 8 : 12 : 15.

### 2.7 Averages and mixtures

Total = average × number. When a person joins or leaves, work with **totals**.

### 2.8 Time, speed, distance and work

- km/h to m/s: multiply by **5/18**. m/s to km/h: multiply by **18/5**.
- Same distance at two speeds: average is the **harmonic mean**, 2ab/(a + b).
- A train passes a pole by travelling its own length; it passes a platform by travelling train length + platform length.
- Opposite directions: add speeds. Same direction: subtract.
- If A finishes a work in a days, A does 1/a per day. Add rates, not days.

### 2.9 Squares of two-digit numbers

**One rule covers every number.** Pick a round base close to n. Let d be the gap between them.

> **n² = (n moved away from the base by d) × base + d²**

It works because (B ± d)² = B(B ± 2d) + d², and B ± 2d is n moved by d once more.

| Number | Method | Example |
|---|---|---|
| 11 to 19 | Base 10: (n + d) × 10 + d² | 13² = 16 × 10 + 9 = **169** |
| 30 to 70 | Base 50: (25 ± d), then d² in two digits | 52² = 27, 04 = **2704** |
| 80 to 120 | Base 100: (n ± d), then d² in two digits | 97² = 94, 09 = **9409** |
| Ends in 5 | Tens digit × next number, then 25 | 75² = 7 × 8, 25 = **5625** |
| Any other | Nearest ten as the base | 73² = 76 × 70 + 9 = **5329** |

**Base 50 (30 to 70).** Above 50, add the gap to 25. Below 50, subtract it from 25. This is because (50 ± d)² = (25 ± d) × 100 + d².

| Above 50 | 25 + d | d² | Square | Below 50 | 25 − d | d² | Square |
|---|---|---|---|---|---|---|---|
| 51 | 26 | 01 | **2601** | 49 | 24 | 01 | **2401** |
| 52 | 27 | 04 | **2704** | 48 | 23 | 04 | **2304** |
| 53 | 28 | 09 | **2809** | 47 | 22 | 09 | **2209** |
| 54 | 29 | 16 | **2916** | 46 | 21 | 16 | **2116** |
| 55 | 30 | 25 | **3025** | 45 | 20 | 25 | **2025** |
| 56 | 31 | 36 | **3136** | 44 | 19 | 36 | **1936** |
| 57 | 32 | 49 | **3249** | 43 | 18 | 49 | **1849** |
| 58 | 33 | 64 | **3364** | 42 | 17 | 64 | **1764** |
| 59 | 34 | 81 | **3481** | 41 | 16 | 81 | **1681** |

**Carry when d is 10 or more.** Only two digits of d² stay on the right; the rest is added to the left.

- 62²: d = 12, left 25 + 12 = 37, d² = 144. Carry 1: 38, 44 = **3844**.
- 38²: d = 12, left 25 − 12 = 13, d² = 144. Carry 1: 14, 44 = **1444**.

**Base 100 (80 to 120).** Move the number itself, not 25.

- 88²: d = 12, left 88 − 12 = 76, d² = 144. Carry 1: 77, 44 = **7744**.
- 104²: d = 4, left 104 + 4 = 108, d² = 16: **10816**.

**Nearest ten (all remaining numbers).** Move one copy to the ten and the other the opposite way.

- 23² = 20 × 26 + 3² = 520 + 9 = **529**.
- 27² = 30 × 24 + 3² = 720 + 9 = **729**.
- 84² = 80 × 88 + 4² = 7040 + 16 = **7056**.

**Next to a known square.** Add n and n + 1: 71² = 70² + 70 + 71 = 4900 + 141 = **5041**.

**Three-digit numbers use the same rule.**

- 205² = 210 × 200 + 25 = **42025**.
- 298² = 296 × 300 + 4 = **88804**.
- 115² = 11 × 12, then 25 = **13225**.

**Quick check on options.** A perfect square never ends in 2, 3, 7 or 8.

**Table for self-testing** (row = tens digit, column = units digit):

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **1_** | 100 | 121 | 144 | 169 | 196 | 225 | 256 | 289 | 324 | 361 |
| **2_** | 400 | 441 | 484 | 529 | 576 | 625 | 676 | 729 | 784 | 841 |
| **3_** | 900 | 961 | 1024 | 1089 | 1156 | 1225 | 1296 | 1369 | 1444 | 1521 |
| **4_** | 1600 | 1681 | 1764 | 1849 | 1936 | 2025 | 2116 | 2209 | 2304 | 2401 |
| **5_** | 2500 | 2601 | 2704 | 2809 | 2916 | 3025 | 3136 | 3249 | 3364 | 3481 |
| **6_** | 3600 | 3721 | 3844 | 3969 | 4096 | 4225 | 4356 | 4489 | 4624 | 4761 |
| **7_** | 4900 | 5041 | 5184 | 5329 | 5476 | 5625 | 5776 | 5929 | 6084 | 6241 |
| **8_** | 6400 | 6561 | 6724 | 6889 | 7056 | 7225 | 7396 | 7569 | 7744 | 7921 |
| **9_** | 8100 | 8281 | 8464 | 8649 | 8836 | 9025 | 9216 | 9409 | 9604 | 9801 |

## 3. Comparison to remember

| Simple interest | Compound interest | True discount | Banker's discount |
|---|---|---|---|
| On the principal only | On principal plus earlier interest | Interest on the **present worth** | Interest on the **face value** |

Banker's discount is always greater than true discount (for a positive rate and time).

## 4. Formulas

| Topic | Formula | Symbols |
|---|---|---|
| Simple interest | SI = PRT/100 | P principal, R % per year, T years |
| Compound amount | A = P(1 + R/100)ⁿ | n periods |
| CI − SI, 2 years | P(R/100)² | |
| CI − SI, 3 years | P(R/100)²(3 + R/100) | |
| Present worth | PW = 100A/(100 + RT) | A = amount due |
| True discount | TD = A − PW | |
| Profit % | (SP − CP)/CP × 100 | on **cost**, unless told otherwise |
| Discount % | (MP − SP)/MP × 100 | on **marked price** |
| Two successive % | a + b + ab/100 | signs matter |
| Average speed | total distance / total time | |
| Work together | ab/(a + b) | a, b days alone |
| Sum of first n naturals | n(n + 1)/2 | |
| Sum of squares | n(n + 1)(2n + 1)/6 | |
| Sum of first n odd numbers | n² | |
| AP nth term | a + (n − 1)d | |

## 5. Solved examples

**1. Series:** 3, 8, 15, 24, 35, ? Differences 5, 7, 9, 11, next 13. **48**. (Also n² − 1.)

**2. Series:** 5, 11, 23, 47, ? Each is ×2 + 1. **95**.

**3. Letters:** B, E, I, N, ? Positions 2, 5, 9, 14; differences 3, 4, 5, next 6. 20 = **T**.

**4. Code:** CAT is DCW. Shifts are +1, +2, +3. So DOG is D+1, O+2, G+3 = **EQJ**.

**5. Average speed:** Go at 40 km/h, return at 60 km/h. 2 × 40 × 60 / 100 = **48 km/h**, not 50.

**6. Work:** A takes 12 days, B takes 18. 12 × 18 / 30 = **7.2 days**.

**7. Profit:** Marked 40% above cost, 25% discount. SP = 1.4 × 0.75 = 1.05 of CP. **5% profit**.

**8. CI minus SI:** ₹5,000 at 8% for 2 years. 5000 × 0.0064 = **₹32**.

**9. Average:** Average of 10 numbers is 20. One number 12 is replaced by 32. Total rises by 20, average by 2, to **22**.

**10. Train:** A 150 m train at 54 km/h (15 m/s) crosses a 300 m platform. 450/15 = **30 s**.

**11. True discount:** ₹1,100 due in 1 year at 10%. PW = 110000/110 = 1000. TD = **₹100**. Banker's discount = 10% of 1100 = **₹110**.

**12. Direction:** Walk 6 km north, then 8 km east. Distance from start = √(36 + 64) = **10 km**, to the north-east.

**13. Relation:** "She is the daughter of my grandfather's only child." The only child is my parent, so she is my **sister**.

## 6. Common traps

- Averaging two speeds directly.
- Taking discount on cost price rather than marked price.
- A price rise of 25% needs a **20%** cut to return, not 25%. In general, cut = R/(100 + R) × 100.
- "Four times as many" and "four times more" may be used differently; follow the options.
- Mixing metres with km/h.
- Writing d² as one digit in the base 50 or 100 method. 52² is 27, **04** = 2704, not 274.

## 7. Memory aids

- EJOTY for letter positions.
- 5/18 when going to the **smaller** unit m/s (the number gets smaller).

## 8. Quick revision

- Series: check differences, then ratios, then squares, then two mixed series.
- Successive changes multiply.
- Average speed is total distance over total time.
- Work: add daily rates.
- CI − SI for 2 years: P(R/100)².
- TD on present worth, BD on face value.
- Squares to 25 and cubes to 12 save time.
- Squares near 50: 25 ± d, then d². Near 100: n ± d, then d². See 2.9.

## 9. Practice MCQs

Original NET-style questions. Try all 25 in 30 minutes before opening the key.

**Q1.** Find the next number: 4, 9, 19, 39, 79, ?

- (A) 159
- (B) 149
- (C) 158
- (D) 119

**Q2.** Find the missing number: 2, 6, 12, 20, 30, ?, 56

- (A) 42
- (B) 44
- (C) 40
- (D) 48

**Q3.** Find the wrong number: 1, 8, 27, 64, 124, 216

- (A) 64
- (B) 216
- (C) 27
- (D) 124

**Q4.** Next term in the letter series: A, C, F, J, O, ?

- (A) V
- (B) S
- (C) T
- (D) U

**Q5.** If MANGO is coded as NCQKT, then APPLE is coded as

- (A) CRSPJ
- (B) BRSPI
- (C) BQQMF
- (D) BRSPJ

**Q6.** Using opposite letters (A-Z, B-Y), the code for DOG is

- (A) XLT
- (B) WMT
- (C) WLT
- (D) WLS

**Q7.** A price first rises by 20% and then falls by 20%. The net change is

- (A) A fall of 4%
- (B) A fall of 2%
- (C) No change
- (D) A rise of 4%

**Q8.** A car covers a distance at 30 km/h and returns at 60 km/h. The average speed is

- (A) 45 km/h
- (B) 42 km/h
- (C) 50 km/h
- (D) 40 km/h

**Q9.** A can finish a job in 10 days and B in 15 days. Together they take

- (A) 5 days
- (B) 25 days
- (C) 6 days
- (D) 12.5 days

**Q10.** The difference between compound and simple interest on ₹8,000 for 2 years at 5% per year is

- (A) ₹40
- (B) ₹20
- (C) ₹200
- (D) ₹25

**Q11.** An article marked ₹800 is sold at a 15% discount, giving 36% profit. The cost price is

- (A) ₹500
- (B) ₹435
- (C) ₹512
- (D) ₹588

**Q12.** The average age of 5 people is 24. When a sixth person joins, the average becomes 26. The age of the sixth person is

- (A) 34
- (B) 28
- (C) 26
- (D) 36

**Q13.** If A : B = 3 : 4 and B : C = 6 : 7, then A : C is

- (A) 3 : 7
- (B) 9 : 14
- (C) 9 : 12
- (D) 18 : 14

**Q14.** A 200 m train passes a pole in 10 seconds. Its speed is

- (A) 20 km/h
- (B) 72 km/h
- (C) 36 km/h
- (D) 54 km/h

**Q15.** The price of a book rises by 25%. By what percentage must it be cut to return to the original?

- (A) 20%
- (B) 30%
- (C) 25%
- (D) 22.5%

**Q16.** Pointing to a photograph, Rina says, "He is the only son of my father's father." How is he related to Rina?

- (A) Uncle
- (B) Grandfather
- (C) Father
- (D) Brother

**Q17.** Starting at P, Amit walks 5 km south, turns left and walks 12 km. How far is he from P?

- (A) 17 km
- (B) 15 km
- (C) 13 km
- (D) 7 km

**Q18.** A sum becomes ₹2,300 in 3 years at 5% simple interest. The sum is

- (A) ₹2,000
- (B) ₹2,100
- (C) ₹1,955
- (D) ₹1,985

**Q19.** The true discount on ₹1,150 due after 3 years at 5% per year is

- (A) ₹115
- (B) ₹150
- (C) ₹172.50
- (D) ₹130

**Q20.** "All observed metals expand on heating, so probably all metals expand." This reasoning is

- (A) Circular
- (B) Inductive
- (C) Deductive
- (D) Abductive

**Q21.** Find the next term: 3, 5, 6, 10, 12, 20, 24, ?

- (A) 36
- (B) 40
- (C) 30
- (D) 48

**Q22.** Which fraction is the largest?

- (A) 3/4
- (B) 7/9
- (C) 2/3
- (D) 5/7

**Q23.** 30% of a number is 48. What is 45% of the number?

- (A) 64
- (B) 63
- (C) 160
- (D) 72

**Q24.** The sum of the first 20 odd natural numbers is

- (A) 210
- (B) 400
- (C) 420
- (D) 380

**Q25.** A pipe fills a tank in 6 hours and another empties it in 9 hours. If both are open, an empty tank is filled in

- (A) 3.6 hours
- (B) 15 hours
- (C) 18 hours
- (D) 3 hours

## 10. Answer key with explanations

<details>
<summary>Show answers</summary>

1. **(A)** Each term is twice the previous plus 1: 79×2+1 = 159. Simple doubling gives 158.
2. **(A)** The terms are n(n+1); 6×7 = 42. Differences 4, 6, 8, 10, 12, 14 confirm it.
3. **(D)** These are cubes and 5³ is 125. The other listed numbers are exact cubes.
4. **(D)** Positions 1, 3, 6, 10, 15, then 21 = U. The gap grows by one; T would repeat a gap of five.
5. **(D)** Shifts are +1, +2, +3, +4, +5: A-B, P-R, P-S, L-P, E-J. BQQMF uses a constant +1.
6. **(C)** Positions 4, 15, 7 become 23, 12, 20, which are W, L, T.
7. **(A)** 1.2×0.8 = 0.96. The percentages act on different bases, so they do not cancel.
8. **(D)** 2×30×60/90 = 40. The value 45 is the wrong simple average.
9. **(C)** 1/10 + 1/15 = 1/6. Averaging the days gives 12.5, which is longer than A alone and impossible.
10. **(B)** 8000×(0.05)² = 20. The interest for a year is 400, and 5% of it is 20.
11. **(A)** SP = 680 and CP = 680/1.36 = 500. Profit is on the cost, so 36% must not be subtracted from SP.
12. **(D)** 6×26 - 5×24 = 156 - 120 = 36. The new person adds 2 years for each of the six positions above 24.
13. **(B)** (3/4)×(6/7) = 18/28 = 9/14. The ratio 9:12 is A:B only.
14. **(B)** 20 m/s × 18/5 = 72 km/h. The value 20 is in m/s.
15. **(A)** 25/125 = 20%. The cut acts on the larger price.
16. **(C)** The only son of her paternal grandfather must be her father. An uncle would need a second son.
17. **(C)** √(25+144) = 13. The figure 17 is the distance walked.
18. **(A)** 2300/1.15 = 2000. Subtracting 15% from 2300 wrongly gives 1955.
19. **(B)** PW = 1150/1.15 = 1000, so TD is 150. The value 172.50 is the banker's discount.
20. **(B)** It moves from cases to a probable general rule. Abduction seeks the best explanation of an observation.
21. **(B)** Two mixed series: 3, 6, 12, 24 and 5, 10, 20, 40. The next place belongs to the second.
22. **(B)** The values are 0.778, 0.75, 0.714 and 0.667.
23. **(D)** 48×45/30 = 72. The value 160 is the number itself.
24. **(B)** It equals n² = 400. The value 210 is the sum of the first 20 natural numbers and 420 of the first 20 even numbers.
25. **(C)** 1/6 - 1/9 = 1/18. Adding the rates gives 3.6, which would mean both pipes fill.

</details>
