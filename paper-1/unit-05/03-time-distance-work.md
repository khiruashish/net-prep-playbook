# Time, distance and work

[Back to Unit 5](../05-mathematical-reasoning-aptitude.md)

**Syllabus covered:** time and distance, with the closely related topics of trains, boats, work and pipes.

## Speed, time and distance

**Start here.** Speed is the distance covered in one unit of time. One formula has three forms.

> **Distance = speed × time**

![Distance-time graph of a journey with a stop](../../assets/diagrams/distance-time.svg)

On a distance-time graph a **steeper** line means a higher speed and a **flat** line means a stop.

| Convert | Multiply by | Example |
|---|---|---|
| km/h to m/s | 5/18 | 72 km/h = 20 m/s |
| m/s to km/h | 18/5 | 15 m/s = 54 km/h |

**Worked example.** A man at 3/4 of his usual speed is 20 minutes late. Time becomes 4/3 of usual, so the extra 1/3 is 20 minutes. The usual time is **60 minutes**.

## Average speed

Average speed is **total distance ÷ total time**. It is not the average of the speeds.

| Case | Formula | 40 and 60 km/h |
|---|---|---|
| Equal **distances** | 2ab/(a + b) | 48 |
| Equal **times** | (a + b)/2 | 50 |

The first is lower because you spend more time at the lower speed.

## Relative speed

```mermaid
flowchart LR
  A[Two moving bodies] --> B{Direction?}
  B -->|Opposite| C[Add the speeds]
  B -->|Same| D[Subtract the speeds]
  C --> E[Time = gap ÷ relative speed]
  D --> E
```

**Worked example.** A thief is 300 m ahead and runs at 8 km/h. A policeman follows at 10 km/h. The relative speed is 2 km/h, so he needs 0.3/2 h = **9 minutes**. The thief runs 1.2 km in that time.

## Trains

A train has length, so ask what distance the *whole* train must cover.

| It crosses | Distance |
|---|---|
| A pole or a standing man | Its own length |
| A platform or bridge | Own length + platform |
| Another train | Sum of both lengths, at relative speed |

**Worked example.** Trains of 120 m and 180 m run in opposite directions at 60 and 48 km/h. The relative speed is 108 km/h = 30 m/s. Time = 300/30 = **10 s**.

## Boats and streams

Let b be the boat's speed in still water and s the stream's speed.

- **Downstream** = b + s. **Upstream** = b − s.
- b = (down + up)/2 and s = (down − up)/2.

**Worked example.** 24 km downstream takes 2 h and 24 km upstream takes 3 h. The speeds are 12 and 8 km/h. So b = **10** and s = **2** km/h.

## Time and work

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

## Pipes and cisterns

It is the same idea, but a leak has a **negative** rate.

**Worked example.** A fills a tank in 6 h, B in 8 h, and C empties it in 12 h. Tank = 24 units. The rates are 4 + 3 − 2 = 5. Time = **4.8 h**.

## Common traps

- Mixing metres with km/h, or minutes with hours.
- Leaving out the platform length.
- Averaging speeds when the distances are equal.
- Adding days in place of daily work.

## Check yourself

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
