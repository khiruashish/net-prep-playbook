# Time, distance and work

[Unit 5: Mathematical Reasoning and Aptitude](../05-mathematical-reasoning-aptitude.md)

**Syllabus covered:** time and distance, with the closely related topics of trains, boats, work and pipes.

## Learn

### Speed, time and distance

**Start here.** Speed is the distance covered in one unit of time. One formula has three forms.

> **Distance = speed × time**

![Distance-time graph of a journey with a stop](../../assets/diagrams/distance-time.svg)

On a distance-time graph a **steeper** line means a higher speed and a **flat** line means a stop.

| Convert | Multiply by | Example |
|---|---|---|
| km/h to m/s | 5/18 | 72 km/h = 20 m/s |
| m/s to km/h | 18/5 | 15 m/s = 54 km/h |

**Worked example.** A man at 3/4 of his usual speed is 20 minutes late. Time becomes 4/3 of usual, so the extra 1/3 is 20 minutes. The usual time is **60 minutes**.

### Average speed

Average speed is **total distance ÷ total time**. It is not the average of the speeds.

| Case | Formula | 40 and 60 km/h |
|---|---|---|
| Equal **distances** | 2ab/(a + b) | 48 |
| Equal **times** | (a + b)/2 | 50 |

The first is lower because you spend more time at the lower speed.

### Relative speed

```mermaid
flowchart LR
  A[Two moving bodies] --> B{Direction?}
  B -->|Opposite| C[Add the speeds]
  B -->|Same| D[Subtract the speeds]
  C --> E[Time = gap ÷ relative speed]
  D --> E
```

**Worked example.** A thief is 300 m ahead and runs at 8 km/h. A policeman follows at 10 km/h. The relative speed is 2 km/h, so he needs 0.3/2 h = **9 minutes**. The thief runs 1.2 km in that time.

### Trains

A train has length, so ask what distance the *whole* train must cover.

| It crosses | Distance |
|---|---|
| A pole or a standing man | Its own length |
| A platform or bridge | Own length + platform |
| Another train | Sum of both lengths, at relative speed |

**Worked example.** Trains of 120 m and 180 m run in opposite directions at 60 and 48 km/h. The relative speed is 108 km/h = 30 m/s. Time = 300/30 = **10 s**.

### Boats and streams

Let b be the boat's speed in still water and s the stream's speed.

```mermaid
flowchart LR
  R["Speeds on a river"] --> N0["Downstream = boat + stream"]
  R --> N1["Upstream = boat − stream"]
  R --> N2["Boat = half of their sum"]
  R --> N3["Stream = half of their difference"]
```

- **Downstream** = b + s. **Upstream** = b − s.
- b = (down + up)/2 and s = (down − up)/2.

**Worked example.** 24 km downstream takes 2 h and 24 km upstream takes 3 h. The speeds are 12 and 8 km/h. So b = **10** and s = **2** km/h.

### Time and work

**Start here.** If a job takes 12 days, one day finishes 1/12 of it. Add the *daily parts*, never the days.

**The LCM method** avoids fractions. A takes 12 days and B takes 18. Let the job be LCM = 36 units.

```mermaid
flowchart LR
  J["Job = 36 units"] --> A["A: 36/12 = 3 a day"]
  J --> B["B: 36/18 = 2 a day"]
  A --> T["Together 5 a day"]
  B --> T
  T --> R["36/5 = 7.2 days"]
```

- **Someone leaves.** A and B work for 4 days (20 units), then A leaves. B does the other 16 units in 8 days. Total **12 days**.
- **Men, days and hours.** M₁D₁H₁/W₁ = M₂D₂H₂/W₂. If 12 men build a wall in 15 days, 20 men need 12 × 15/20 = **9 days**.
- **Efficiency.** If A is twice as fast as B, A needs half the time. Together they take 1/3 of B's time.
- **Wages** are shared in the ratio of work done, not of days alone.

### Pipes and cisterns

It is the same idea, but a leak has a **negative** rate.

```mermaid
flowchart TD
  A["Pipe A fills: + 1/a"] --> T["Tank: add the rates"]
  B["Pipe B fills: + 1/b"] --> T
  C["Leak empties: − 1/c"] --> T
  T --> R["Time = 1 ÷ net rate"]
```

**Worked example.** A fills a tank in 6 h, B in 8 h, and C empties it in 12 h. Tank = 24 units. The rates are 4 + 3 − 2 = 5. Time = **4.8 h**.

### Common traps

- Mixing metres with km/h, or minutes with hours.
- Leaving out the platform length.
- Averaging speeds when the distances are equal.
- Adding days in place of daily work.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. A car goes to a town at 30 km/h and returns at 70 km/h. Find the average speed.
2. A 200 m train at 90 km/h crosses a bridge of 300 m. How long does it take?
3. A and B finish a job in 8 days. A alone takes 12. How long does B alone take?
4. A boat goes 15 km/h in still water and the stream is 3 km/h. How long does it need for 36 km downstream?

<details>
<summary>Show answers</summary>

1. **42 km/h**. 2 × 30 × 70/100.
2. **20 s**. 500 m at 25 m/s.
3. **24 days**. 1/8 − 1/12 = 1/24.
4. **2 h**. The downstream speed is 18 km/h.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Average speed.* A bus goes 60 km at 30 km/h and the next 60 km at 20 km/h. What is its average speed?

- (A) 24 km/h
- (B) 22 km/h
- (C) 25 km/h
- (D) 26 km/h

<details><summary>Show answer</summary>

**(A)** 24 km/h

120 km take 2 + 3 = 5 hours. The plain mean, 25, is the usual trap.

</details>

**Q2.** *Work.* 8 people finish a wall in 15 days. How many days do 10 people need?

- (A) 10
- (B) 13
- (C) 18
- (D) 12

<details><summary>Show answer</summary>

**(D)** 12

8 × 15 = 120 person-days. 120/10 = 12.

</details>

**Q3.** *Two trains.* Two trains, 120 m and 180 m long, run towards each other at 50 and 40 km/h. How long do they need to pass each other?

- (A) 15 s
- (B) 20 s
- (C) 12 s
- (D) 10 s

<details><summary>Show answer</summary>

**(C)** 12 s

Together 90 km/h = 25 m/s and 300 m: 300/25 = 12.

</details>

**Q4.** *Age.* Four years ago a father was 6 times as old as his son. Now he is 4 times as old. How old is the son now?

- (A) 6
- (B) 10
- (C) 12
- (D) 8

<details><summary>Show answer</summary>

**(B)** 10

4s − 4 = 6(s − 4) gives 2s = 20, so s = 10 and the father is 40.

</details>

**Q5.** *Mixture.* 20 litres of milk and water contain 10% water. How much water must be added to make it 20% water?

- (A) 4 litres
- (B) 2 litres
- (C) 3 litres
- (D) 2.5 litres

<details><summary>Show answer</summary>

**(D)** 2.5 litres

There are 18 litres of milk. They must be 80%: 18/0.8 = 22.5 litres.

</details>
