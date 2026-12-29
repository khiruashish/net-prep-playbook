# 2-D geometry and viewing

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Move, turn and resize shapes with matrices; window to viewport; clipping lines and polygons*

**In this lesson:** the basics; Transformation matrices; Reflection and shear; Composite transformations, worked; The viewing pipeline; Line clipping, worked (Cohen-Sutherland); Polygon clipping, worked (Sutherland-Hodgman); Recognising a transformation from its matrix; Pivot point, fixed point and mirror line; Scaling around a point; how many corners after clipping?; Which clipping method is for what?.

**Exam weight:** 21 questions in 14 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

**Transformation** means moving or changing a shape by changing its points.

- **Translation (move):** x′ = x + tx, y′ = y + ty.
- **Scaling (resize):** x′ = x·sx, y′ = y·sy.
- **Rotation by θ, anticlockwise about the origin:** x′ = x cos θ − y sin θ, y′ = x sin θ + y cos θ.
- **Reflection (mirror):** about the x-axis, (x, y) becomes (x, −y).
- **Shear (slant):** x′ = x + shx·y.

**Worked example.** Rotate (1, 0) by 90°: x′ = 0, y′ = 1. The point moves to (0, 1).

**Homogeneous coordinates** write (x, y) as (x, y, 1). Then every change, even a move, becomes a 3 × 3 matrix, and several can be multiplied into one. Order matters: moving and then rotating is not the same as rotating and then moving.

To rotate about any point: move it to the origin, rotate, and move back.

**Window to viewport:** the **window** is the part of the world you choose to see. The **viewport** is where it appears on screen.

**Clipping** cuts away what is outside the window.

- **Cohen-Sutherland (lines):** gives each end a 4-bit code. Both codes 0000: keep. AND of the codes not 0000: throw away. Otherwise cut and check again.
- **Liang-Barsky (lines):** uses line equations and does less work.
- **Sutherland-Hodgman (polygons):** clips against one window edge at a time. It works well for convex shapes. **Weiler-Atherton** also handles concave ones.

**Exam tip.** Two rotations add up: R(30°) then R(60°) is R(90°).

**Quick check.** Both ends of a line are to the left of the window. What happens?

<details>
<summary>Show the answer</summary>

Both codes share the "left" bit, so the AND is not 0000 and the line is rejected.

</details>

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q80.

## Transformation matrices

In homogeneous form a point is the column (x, y, 1).

```text
Move             Scale            Rotate by θ
1  0  tx         sx 0  0          cos θ  -sin θ  0
0  1  ty         0  sy 0          sin θ   cos θ  0
0  0  1          0  0  1          0       0      1
```

Without the extra 1, moving would need addition while the others need multiplication. With it, everything is multiplication, so a list of steps becomes one matrix.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q79.

## Reflection and shear

| Mirror line | (x, y) becomes |
|---|---|
| x-axis | (x, −y) |
| y-axis | (−x, y) |
| Origin | (−x, −y) |
| y = x | (y, x) |
| y = −x | (−y, −x) |

**Shear** slides layers over each other, like pushing a pack of cards. x-shear with 2: (1, 3) becomes (1 + 2 × 3, 3) = (7, 3).

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q28.

## Composite transformations, worked

**Worked example.** Rotate the point (3, 2) by 90° about (1, 1).

1. Move so that (1, 1) becomes the origin: (2, 1).
2. Rotate 90°: (x, y) becomes (−y, x): (−1, 2).
3. Move back: (0, 3).

Read the matrices from right to left: T(1,1) · R(90°) · T(−1,−1).

**Which can be swapped?** Two moves, two scalings, two rotations about the same point, and rotation with **uniform** scaling. A move and a rotation cannot be swapped.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q42.

## The viewing pipeline

```mermaid
flowchart LR
  M[Modelling coordinates] --> W[World coordinates] --> V[Viewing coordinates] --> N[Normalised, 0 to 1] --> D[Device pixels]
```

**Window to viewport formula:** xv = xvmin + (xw − xwmin) × sx, where sx = viewport width ÷ window width. The same goes for y.

**Worked example.** Window 0 to 10, viewport 100 to 300: sx = 20. The point xw = 4 goes to 100 + 80 = 180.

If sx and sy differ, circles look like ellipses.

## Line clipping, worked (Cohen-Sutherland)

Each end gets 4 bits: top, bottom, right, left.

| 1001 | 1000 | 1010 |
|---|---|---|
| 0001 | **0000** window | 0010 |
| 0101 | 0100 | 0110 |

**Worked example.** Window 0 to 10. Line (−5, 5) to (5, 5). Codes 0001 and 0000. The AND is 0000, so it is neither accepted nor rejected. Cut at the left edge x = 0: it becomes (0, 5) to (5, 5), with both codes 0000. Keep it.

**Liang-Barsky** writes the line as x = x₁ + uΔx with u from 0 to 1 and finds the entering and leaving u directly.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q17; [December 2023](../../previous-papers/sessions/december-2023.md) Q68; [June 2025](../../previous-papers/sessions/june-2025.md) Q31.

## Polygon clipping, worked (Sutherland-Hodgman)

Take each side of the polygon and one edge of the window. Four cases decide what to output:

| From | To | Output |
|---|---|---|
| Outside | Inside | Crossing point and the end point |
| Inside | Inside | End point |
| Inside | Outside | Crossing point |
| Outside | Outside | Nothing |

Do this for left, right, bottom and top in turn. For a concave polygon that splits in two, it may leave an extra joining line; **Weiler-Atherton** avoids this.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q65.

## Recognising a transformation from its matrix

Look at the pattern (points as columns):

```text
1 0 3        2 0 0        0 -1 0       1 0 0        1 2 0
0 1 4        0 3 0        1  0 0       0 -1 0       0 1 0
0 0 1        0 0 1        0  0 1       0 0 1        0 0 1
move 3,4     scale 2,3    turn 90°     mirror x     shear x
```

If points are written as **rows**, the movement numbers stand in the last row and the matrices are multiplied in the other order. Check which way the question writes points.

The **determinant** of the 2 × 2 part is the factor for area: a scale of 2 and 3 makes the area 6 times. A turn has 1 and a mirror −1.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q10; [November 2020](../../previous-papers/sessions/november-2020.md) Q66; [November 2021](../../previous-papers/sessions/november-2021.md) Q8; [September 2022](../../previous-papers/sessions/september-2022.md) Q24; [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q46.

## Pivot point, fixed point and mirror line

| Term | Belongs to |
|---|---|
| Pivot point | Rotation |
| Fixed point | Scaling |
| Mirror line | Reflection |
| Distortion of shape | Shear |

"Reflection about the **y-axis**" is the same as "about the line **x = 0**".

**Affine transformations** keep straight lines straight and parallel lines parallel: move, scale, turn, mirror, shear, and parallel projection. Perspective is not affine.

**3-D window to viewport, worked:** window from (0, 0, 0) to (4, 5, 2), viewport from (1, 1, 1) to (9, 11, 5). Scale: 8/4 = 2, 10/5 = 2, 4/2 = 2. Shift: 1 − 2 × 0 = 1 on each axis. So x′ = 2x + 1, y′ = 2y + 1, z′ = 2z + 1.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q61; [June 2026](../../previous-papers/sessions/june-2026.md) Q76, Q82.

## Scaling around a point; how many corners after clipping?

**Keep one corner fixed:** new = fixed + s × (old − fixed).

**Worked example.** Double the triangle (0, 0), (2, 0), (4, 6), keeping (4, 6) fixed: (0, 0) → (4 − 8, 6 − 12) = (−4, −6); (2, 0) → (0, −6).

**Clipping a triangle by a rectangle:** each of the 4 edges can add one corner, so at most 3 + 4 = **7** corners.

**2-D viewing, in order:** build the scene in world coordinates → convert to viewing coordinates → normalise the window → map to the device.

**Same shape, new width:** = 1200 × 900 made 800 wide: 900 × 800/1200 = 600 high.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q17, Q19; [November 2021](../../previous-papers/sessions/november-2021.md) Q10; [December 2023](../../previous-papers/sessions/december-2023.md) Q9; [December 2024](../../previous-papers/sessions/december-2024.md) Q21.

## Which clipping method is for what?

| Method | Clips |
|---|---|
| Cohen-Sutherland, Liang-Barsky, Cyrus-Beck, Nicholl-Lee-Nicholl | Lines |
| Sutherland-Hodgman | Polygons, against a **convex** window |
| Weiler-Atherton | Any polygon, also concave ones |

**Nicholl-Lee-Nicholl** makes the fewest calculations, but works only in 2-D.

**Clipping** removes the parts outside the window. It does not zoom, copy or add anything.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q18; [June 2023](../../previous-papers/sessions/june-2023.md) Q77.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q10: What does the given 3 × 3 homogeneous matrix do?

---

[Previous: Graphics basics](../unit-03/07-graphics-basics.md) · [Next: 3-D graphics](../unit-03/09-3-d-graphics.md)
