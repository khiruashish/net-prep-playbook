# Fractions, ratio, percentage, profit, interest and averages

[Unit 5: Mathematical Reasoning and Aptitude](../05-mathematical-reasoning-aptitude.md)

**Syllabus covered:** fraction; ratio; proportion and percentage; profit and loss; interest and discounting; averages.

## Learn

### One idea behind the whole page

A fraction, a ratio and a percentage are three ways to compare a part with a whole.

```mermaid
flowchart LR
  F["Fraction 3/4"] --- D["Decimal 0.75"]
  D --- P["Percentage 75%"]
  P --- R["Ratio part : rest = 3 : 1"]
```

Learn these pairs. They remove most of the calculation in the exam.

| Fraction | % | Fraction | % | Fraction | % |
|---|---|---|---|---|---|
| 1/2 | 50 | 1/6 | 16⅔ | 1/10 | 10 |
| 1/3 | 33⅓ | 1/7 | 14²⁄₇ | 1/11 | 9¹⁄₁₁ |
| 1/4 | 25 | 1/8 | 12½ | 1/12 | 8⅓ |
| 1/5 | 20 | 1/9 | 11¹⁄₉ | 1/20 | 5 |

### Fractions

**Start here.** The denominator says how many equal parts there are. The numerator says how many you took.

- **Add or subtract:** make the denominators equal. 2/3 + 1/4 = 8/12 + 3/12 = 11/12.
- **Multiply:** top × top, bottom × bottom. **Divide:** multiply by the reverse. (3/4) ÷ (9/8) = (3/4) × (8/9) = 2/3.
- **Compare quickly:** cross-multiply. For 5/8 and 7/11: 5 × 11 = 55 and 7 × 8 = 56, so **7/11** is larger.

**Worked example.** A man spends 1/3 of his pay on rent and 1/4 of the **rest** on food. He has ₹15,000 left. After rent 2/3 remains. After food 2/3 × 3/4 = 1/2 remains. So pay is **₹30,000**.

**Trap.** "1/4 of the rest" and "1/4 of the pay" are different.

### Ratio and proportion

**Start here.** 2 : 3 means 2 parts and 3 parts, 5 parts in all. Find the value of one part first.

- **Share ₹600 in 2 : 3.** One part = 600/5 = 120. The shares are ₹240 and ₹360.
- **Join ratios.** A : B = 3 : 4 and B : C = 6 : 5. Make B equal to 12. Then A : B : C = **9 : 12 : 10**.
- **Proportion.** If a : b = c : d, then ad = bc.
- **Mean proportional** of a and b is √(ab). For 4 and 9 it is 6.

| Type | Rule | Example |
|---|---|---|
| Direct | x/y is constant | More books, more cost |
| Inverse | xy is constant | More workers, fewer days |

**Partnership.** Profit is shared by capital × time. ₹4,000 for 12 months and ₹6,000 for 8 months give 48,000 : 48,000 = **1 : 1**.

**Mixtures (alligation).** Mix tea at ₹200/kg and ₹260/kg to get ₹215/kg.

```mermaid
flowchart LR
  A["Cheaper 200"] --> M["Mean 215"]
  B["Dearer 260"] --> M
  M --> X["Cheaper part: 260 − 215 = 45"]
  M --> Y["Dearer part: 215 − 200 = 15"]
```

The ratio cheaper : dearer is 45 : 15 = **3 : 1**.

### Percentage

**Start here.** Per cent means "out of 100". Always ask: *per cent of what?* That base decides everything.

```mermaid
flowchart TD
  F["Fraction 3/4"] -->|"divide"| D["Decimal 0.75"]
  D -->|"times 100"| P["Percentage 75%"]
  P -->|"over 100, simplify"| F
```

| Task | Rule | Example |
|---|---|---|
| x% of y | xy/100 | 15% of 240 = 36 |
| Change % | change/**old** × 100 | 80 to 100 is +25% |
| Increase by x% | multiply by (1 + x/100) | +8% is ×1.08 |
| Undo a rise of x% | cut by x/(100 + x) × 100 | after +25%, cut 20% |
| Two changes | a + b + ab/100 | +10%, +20% is +32% |

**Worked example.** A's salary is 25% more than B's. B's is less than A's by 25/125 = **20%**, not 25%. The base has changed.

**Percentage and percentage points.** A rate that goes from 4% to 5% rises by 1 percentage *point*, but by 25 *per cent*.

### Profit and loss

**Start here.** CP is the cost price, SP the selling price and MP the marked price. Profit and loss are on **CP**. Discount is on **MP**.

```mermaid
flowchart LR
  CP["CP ₹500"] -->|mark up 40%| MP["MP ₹700"]
  MP -->|discount 20%| SP["SP ₹560"]
  SP -->|profit 60 on 500| P["12% profit"]
```

- SP = CP × (100 + profit %)/100.
- **Same SP, one at x% profit and one at x% loss:** there is always a loss of x²/100 %. For 20% it is a **4% loss**.
- **False weight:** profit % = (true − false)/false × 100. A 900 g weight sold as 1 kg gives 100/900 = **11¹⁄₉%**.
- **Two discounts** of 20% and 10%: 0.8 × 0.9 = 0.72, a single discount of **28%**.

### Interest

**Start here.** Simple interest is paid on the first amount only. Compound interest is paid on the amount *plus* the interest already earned.

![Growth of 10,000 rupees at 10 per cent under simple and compound interest](../../assets/diagrams/simple-vs-compound.svg)

| | Simple | Compound |
|---|---|---|
| Formula | SI = PRT/100 | A = P(1 + R/100)ᵀ |
| ₹10,000 at 10% for 3 years | 3,000 | 13,310 − 10,000 = 3,310 |
| Growth | Straight line | Curve that gets steeper |

- **Half-yearly:** halve the rate and double the periods. 10% for 1 year half-yearly: (1.05)² = 1.1025, so the **effective rate is 10.25%**.
- **CI − SI for 2 years:** P(R/100)². For ₹10,000 at 10%: ₹100.
- **Doubling time:** simple interest 100/R years. Compound interest about 72/R years. At 8% these are 12.5 and about 9 years.

**Worked example.** A sum becomes ₹1,440 in 2 years and ₹1,728 in 3 years at compound interest. The interest of one year is 288 on 1,440, so the rate is **20%**. The sum is 1440/1.44 = **₹1,000**.

### Discounting

**Start here.** Money due later is worth less today. *Discounting* finds its value now.

| Term | Meaning | ₹1,100 due in 1 year at 10% |
|---|---|---|
| Present worth (PW) | Sum that grows into the bill | 1100/1.1 = 1,000 |
| True discount (TD) | Interest on PW | 100 |
| Banker's discount (BD) | Interest on the face value | 110 |
| Banker's gain | BD − TD, also the interest on TD | 10 |

### Averages

**Start here.** Average = total ÷ number. Turn each average back into a **total** and the question becomes easy.

- **One joins.** 9 people average 30 years; with a new person the average is 32. New age = 320 − 270 = **50**.
- **Combined average.** 20 boys average 60 and 30 girls average 70: (1200 + 2100)/50 = **66**, not 65.
- **Consecutive numbers:** the average is the middle number.
- **Change all values:** adding 5 to each adds 5 to the average. Doubling each doubles it.

### Exam shortcuts and their limits

| Shortcut | Works only when |
|---|---|
| a + b + ab/100 | There are exactly two successive changes; put a minus sign for a fall |
| x²/100 % loss | The two **selling** prices are equal |
| 72/R years to double | R is small, roughly 4 to 12 |

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. The price of sugar rises 60%. By what percentage must use fall to keep the cost the same?
2. ₹900 is shared among A, B and C with A : B = 2 : 3 and B : C = 3 : 4. Find C's share.
3. An article marked ₹800 is sold at 25% discount with 20% profit. Find the cost.
4. Find the compound interest on ₹5,000 at 20% for 2 years.
5. The average of 5 numbers is 18. If one is removed the average is 16. Which number was removed?

<details>
<summary>Show answers</summary>

1. **37.5%**. 60/160 × 100.
2. **₹400**. The ratio is 2 : 3 : 4, so one part is 100.
3. **₹500**. SP is 600 and 600/1.2 = 500.
4. **₹2,200**. 5000 × 1.44 = 7,200.
5. **26**. 90 − 64.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Fractions.* Which fraction is the smallest?

- (A) 3/5
- (B) 7/12
- (C) 4/7
- (D) 5/9

<details><summary>Show answer</summary>

**(D)** 5/9

As decimals: 0.556, 0.571, 0.600 and 0.583.

</details>

**Q2.** *Percentage.* In a town of 40,000 people, 55% can read. 60% of these are men. How many women can read?

- (A) 16,000
- (B) 9,600
- (C) 8,800
- (D) 13,200

<details><summary>Show answer</summary>

**(C)** 8,800

Readers: 22,000. Women are 40% of them: 8,800.

</details>

**Q3.** *Partnership.* Asha puts in ₹6,000 for 12 months and Bina ₹8,000 for 6 months. The profit of ₹5,000 is shared fairly. What does Asha get?

- (A) ₹2,000
- (B) ₹3,200
- (C) ₹2,500
- (D) ₹3,000

<details><summary>Show answer</summary>

**(D)** ₹3,000

6 × 12 = 72 and 8 × 6 = 48, which is 3 : 2. Asha gets 3/5 of ₹5,000.

</details>

**Q4.** *Profit.* A trader buys 12 pens for ₹100 and sells 10 pens for ₹100. What is the profit?

- (A) 20%
- (B) 16⅔%
- (C) 12%
- (D) 10%

<details><summary>Show answer</summary>

**(A)** 20%

For 12 pens the income is ₹120. The profit is ₹20 on ₹100.

</details>

**Q5.** *Compound interest.* ₹10,000 is lent for 2 years at 10% compound interest, added yearly. How much interest is due?

- (A) ₹1,100
- (B) ₹2,100
- (C) ₹2,200
- (D) ₹2,000

<details><summary>Show answer</summary>

**(B)** ₹2,100

10,000 × 1.1 × 1.1 = 12,100.

</details>
