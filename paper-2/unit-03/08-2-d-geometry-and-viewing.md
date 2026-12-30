# 2-D geometry and viewing

[Unit 3: Programming Languages and Computer Graphics](../03-programming-languages-graphics.md)

*Move, turn and resize shapes with matrices; window to viewport; clipping lines and polygons*

**Exam weight:** 21 questions in 14 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

**Transformation** means moving or changing a shape by changing its points.

```mermaid
flowchart LR
  R["Transformations"] --> N0["Translation: move"]
  R --> N1["Scaling: change size"]
  R --> N2["Rotation: turn"]
  R --> N3["Reflection: mirror"]
  R --> N4["Shear: slant"]
```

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

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q80.

### Transformation matrices

In homogeneous form a point is the column (x, y, 1).

```text
Move             Scale            Rotate by θ
1  0  tx         sx 0  0          cos θ  -sin θ  0
0  1  ty         0  sy 0          sin θ   cos θ  0
0  0  1          0  0  1          0       0      1
```

Without the extra 1, moving would need addition while the others need multiplication. With it, everything is multiplication, so a list of steps becomes one matrix.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q79.

### Recognising a transformation from its matrix

Look at the pattern (points as columns):

```text
1 0 3        2 0 0        0 -1 0       1 0 0        1 2 0
0 1 4        0 3 0        1  0 0       0 -1 0       0 1 0
0 0 1        0 0 1        0  0 1       0 0 1        0 0 1
move 3,4     scale 2,3    turn 90°     mirror x     shear x
```

If points are written as **rows**, the movement numbers stand in the last row and the matrices are multiplied in the other order. Check which way the question writes points.

The **determinant** of the 2 × 2 part is the factor for area: a scale of 2 and 3 makes the area 6 times. A turn has 1 and a mirror −1.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q10; [November 2020](../../previous-papers/2020.md?id=november-2020) Q66; [November 2021](../../previous-papers/2021.md?id=november-2021) Q8; [September 2022](../../previous-papers/2022.md?id=september-2022) Q24; [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q46.

### Reflection and shear

| Mirror line | (x, y) becomes |
|---|---|
| x-axis | (x, −y) |
| y-axis | (−x, y) |
| Origin | (−x, −y) |
| y = x | (y, x) |
| y = −x | (−y, −x) |

**Shear** slides layers over each other, like pushing a pack of cards. x-shear with 2: (1, 3) becomes (1 + 2 × 3, 3) = (7, 3).

**Asked in:** [June 2019](../../previous-papers/2019.md?id=june-2019) Q28.

### Composite transformations, worked

**Worked example.** Rotate the point (3, 2) by 90° about (1, 1).

```mermaid
flowchart TD
  A["Turn around a point P"] --> B["Move P to the origin"]
  B --> C["Rotate"]
  C --> D["Move back"]
```

1. Move so that (1, 1) becomes the origin: (2, 1).
2. Rotate 90°: (x, y) becomes (−y, x): (−1, 2).
3. Move back: (0, 3).

Read the matrices from right to left: T(1,1) · R(90°) · T(−1,−1).

**Which can be swapped?** Two moves, two scalings, two rotations about the same point, and rotation with **uniform** scaling. A move and a rotation cannot be swapped.

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q42.

### Pivot point, fixed point and mirror line

| Term | Belongs to |
|---|---|
| Pivot point | Rotation |
| Fixed point | Scaling |
| Mirror line | Reflection |
| Distortion of shape | Shear |

"Reflection about the **y-axis**" is the same as "about the line **x = 0**".

**Affine transformations** keep straight lines straight and parallel lines parallel: move, scale, turn, mirror, shear, and parallel projection. Perspective is not affine.

**3-D window to viewport, worked:** window from (0, 0, 0) to (4, 5, 2), viewport from (1, 1, 1) to (9, 11, 5). Scale: 8/4 = 2, 10/5 = 2, 4/2 = 2. Shift: 1 − 2 × 0 = 1 on each axis. So x′ = 2x + 1, y′ = 2y + 1, z′ = 2z + 1.

**Asked in:** [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) Q61; [June 2026](../../previous-papers/2026.md?id=june-2026) Q76, Q82.

### Scaling around a point; how many corners after clipping?

**Keep one corner fixed:** new = fixed + s × (old − fixed).

**Worked example.** Double the triangle (0, 0), (2, 0), (4, 6), keeping (4, 6) fixed: (0, 0) → (4 − 8, 6 − 12) = (−4, −6); (2, 0) → (0, −6).

**Clipping a triangle by a rectangle:** each of the 4 edges can add one corner, so at most 3 + 4 = **7** corners.

**2-D viewing, in order:** build the scene in world coordinates → convert to viewing coordinates → normalise the window → map to the device.

**Same shape, new width:** = 1200 × 900 made 800 wide: 900 × 800/1200 = 600 high.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q17, Q19; [November 2021](../../previous-papers/2021.md?id=november-2021) Q10; [December 2023](../../previous-papers/2023.md?id=december-2023) Q9; [December 2024](../../previous-papers/2024.md?id=december-2024) Q21.

### The viewing pipeline

```mermaid
flowchart LR
  M[Modelling coordinates] --> W[World coordinates] --> V[Viewing coordinates] --> N[Normalised, 0 to 1] --> D[Device pixels]
```

**Window to viewport formula:** xv = xvmin + (xw − xwmin) × sx, where sx = viewport width ÷ window width. The same goes for y.

**Worked example.** Window 0 to 10, viewport 100 to 300: sx = 20. The point xw = 4 goes to 100 + 80 = 180.

If sx and sy differ, circles look like ellipses.

### Line clipping, worked (Cohen-Sutherland)

Each end gets 4 bits: top, bottom, right, left.

![Cohen-Sutherland region codes around the window, with one line accepted, one rejected and one to be cut](../../assets/diagrams/cohen-sutherland-regions.svg)

| 1001 | 1000 | 1010 |
|---|---|---|
| 0001 | **0000** window | 0010 |
| 0101 | 0100 | 0110 |

**Worked example.** Window 0 to 10. Line (−5, 5) to (5, 5). Codes 0001 and 0000. The AND is 0000, so it is neither accepted nor rejected. Cut at the left edge x = 0: it becomes (0, 5) to (5, 5), with both codes 0000. Keep it.

**Liang-Barsky** writes the line as x = x₁ + uΔx with u from 0 to 1 and finds the entering and leaving u directly.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q17; [December 2023](../../previous-papers/2023.md?id=december-2023) Q68; [June 2025](../../previous-papers/2025.md?id=june-2025) Q31.

### Polygon clipping, worked (Sutherland-Hodgman)

Take each side of the polygon and one edge of the window. Four cases decide what to output:

| From | To | Output |
|---|---|---|
| Outside | Inside | Crossing point and the end point |
| Inside | Inside | End point |
| Inside | Outside | Crossing point |
| Outside | Outside | Nothing |

Do this for left, right, bottom and top in turn. For a concave polygon that splits in two, it may leave an extra joining line; **Weiler-Atherton** avoids this.

**Asked in:** [June 2023](../../previous-papers/2023.md?id=june-2023) Q65.

### Which clipping method is for what?

| Method | Clips |
|---|---|
| Cohen-Sutherland, Liang-Barsky, Cyrus-Beck, Nicholl-Lee-Nicholl | Lines |
| Sutherland-Hodgman | Polygons, against a **convex** window |
| Weiler-Atherton | Any polygon, also concave ones |

**Nicholl-Lee-Nicholl** makes the fewest calculations, but works only in 2-D.

**Clipping** removes the parts outside the window. It does not zoom, copy or add anything.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q18; [June 2023](../../previous-papers/2023.md?id=june-2023) Q77.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### 2-D transformations

**Start here.** Move, turn, resize. In **homogeneous coordinates** a point is (x, y, 1). Then *every* transformation, even moving, is a matrix multiplication, and many can be joined in one matrix.

With column vectors, P′ = M · P:

| Transformation | x′ | y′ |
|---|---|---|
| Translate (tx, ty) | x + tx | y + ty |
| Scale (sx, sy) | sx·x | sy·y |
| Rotate θ, anticlockwise | x cos θ − y sin θ | x sin θ + y cos θ |
| Reflect in the x-axis | x | −y |
| Reflect in y = x | y | x |
| Reflect in the origin | −x | −y |
| Shear in x | x + sh·y | y |

| Rotation as a matrix | | |
|---|---|---|
| cos θ | −sin θ | 0 |
| sin θ | cos θ | 0 |
| 0 | 0 | 1 |

**Order matters.** With column vectors, the *first* step is the matrix nearest to the point, on the right.

```mermaid
flowchart LR
  A["Move the pivot to the origin"] --> B[Rotate or scale] --> C["Move back"]
```

**Worked example.** Rotate (4, 3) by 90° about (2, 1).

1. Move: (2, 2).
2. Rotate by 90°, (x, y) → (−y, x): (−2, 2).
3. Move back: **(0, 3)**.

**Which can be exchanged?** Two translations; two rotations about the same point; two scalings; rotation with *uniform* scaling. Not translation with rotation.

- Inverse: T(−tx, −ty), S(1/sx, 1/sy), R(−θ). For rotation the inverse is the transpose.
- Reflection in y = −x gives (−y, −x). Two reflections give a rotation by twice the angle between the lines.

### Window to viewport

**Start here.** The *window* is the part of the world that you choose. The *viewport* is where it appears on the screen, like a camera view and the photo in an album.

```mermaid
flowchart LR
  M[Model coordinates] --> W[World] --> V[Viewing] --> N[Normalised] --> D[Device]
```

> xv = xvmin + (xw − xwmin) × sx, with sx = viewport width ÷ window width

**Example.** Window (0, 0) to (100, 50), viewport (200, 100) to (400, 300). Point (25, 10): sx = 2, sy = 4, so **(250, 140)**. Since sx ≠ sy, the picture is stretched.

### Clipping

Remove what is outside the window.

#### Cohen-Sutherland

Each end gets a 4-bit code: **top, bottom, right, left**.

| 1001 | 1000 | 1010 |
|---|---|---|
| **0001** | **0000 (window)** | **0010** |
| **0101** | **0100** | **0110** |

- Both 0000: accept.
- Bitwise **AND not 0000**: reject.
- Otherwise: cut at a border and test again.

*Example.* 0001 AND 1000 = 0000, so it is *not decided*. The line may still miss the window.

| Other methods | |
|---|---|
| Liang-Barsky | Uses the parameter form; fewer cuts, faster |
| Cyrus-Beck | Any **convex** window |
| Midpoint | Halves the line; good for hardware |

#### Polygons

**Sutherland-Hodgman** clips against one border after another. For each edge from S to P:

| S → P | Output |
|---|---|
| In → in | P |
| In → out | The crossing point |
| Out → in | The crossing point **and** P |
| Out → out | Nothing |

For *concave* polygons it may leave extra joining edges. **Weiler-Atherton** solves this.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. Rotate (1, 0) by 90° anticlockwise about the origin.
2. The end codes are 1000 and 1010. Accept, reject or test further?

<details>
<summary>Show answers</summary>

1. **(0, 1)**.
2. **Reject**: AND = 1000.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Matrices.* Match each change with its effect on (x, y).

| | List I | | List II |
|---|---|---|---|
| **A** | Translation | **I** | (x + a, y + b) |
| **B** | Scaling | **II** | (ax, by) |
| **C** | Shear in x | **III** | (y, x) |
| **D** | Reflection in y = x | **IV** | (x + ay, y) |

Options:

- (A) A-II, B-IV, C-I, D-III
- (B) A-I, B-IV, C-III, D-II
- (C) A-I, B-II, C-IV, D-III
- (D) A-IV, B-II, C-III, D-I

<details><summary>Show answer</summary>

**(C)** A-I, B-II, C-IV, D-III

With homogeneous coordinates all of them become a 3 × 3 matrix.

</details>

**Q2.** *Order matters.* The point (1, 0) is first moved by (2, 0) and then turned by 90° anticlockwise about the origin. Where is it?

- (A) (3, 0)
- (B) (−3, 0)
- (C) (2, 1)
- (D) (0, 3)

<details><summary>Show answer</summary>

**(D)** (0, 3)

After the move it is at (3, 0). The turn gives (0, 3). In the other order it would be (2, 1).

</details>

**Q3.** *Window to viewport.* The window goes from 0 to 10 and the viewport from 100 to 300 in x. Where does x = 4 land?

- (A) 180
- (B) 220
- (C) 80
- (D) 140

<details><summary>Show answer</summary>

**(A)** 180

100 + 4 × 200/10 = 180.

</details>

**Q4.** *Homogeneous coordinates.* Read the assertion and the reason, then choose.

- **Assertion A:** In graphics, points are often written with three numbers (x, y, 1).
- **Reason R:** Then translation, too, can be written as a matrix product.

Options:

- (A) Both A and R are true, and R explains A
- (B) Both A and R are true, but R does not explain A
- (C) A is true, but R is false
- (D) A is false, but R is true

<details><summary>Show answer</summary>

**(A)** Both A and R are true, and R explains A

So a whole chain of changes becomes one single matrix.

</details>

**Q5.** *Window to viewport.* A window from (0, 0) to (50, 50) is mapped to a viewport from (100, 100) to (300, 200). The point (20, 30) goes to

- (A) (140, 160)
- (B) (180, 160)
- (C) (180, 130)
- (D) (80, 60)

<details><summary>Show answer</summary>

**(B)** The scale factors are 200/50 = 4 and 100/50 = 2. So x = 100 + 20 × 4 = 180 and y = 100 + 30 × 2 = 160.

</details>

## Past papers

20 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 76, 82 |
| [December 2025 (held January 2026)](../../previous-papers/2025.md?id=december-2025-held-january-2026) | 61 |
| [June 2025](../../previous-papers/2025.md?id=june-2025) | 31 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 21 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 9, 68 |
| [June 2023](../../previous-papers/2023.md?id=june-2023) | 65, 77, 79, 80 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 46 |
| [September 2022](../../previous-papers/2022.md?id=september-2022) | 24 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 8, 10 |
| [November 2020](../../previous-papers/2020.md?id=november-2020) | 66 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 17, 18 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 28 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 42 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q10: What does the given 3 × 3 homogeneous matrix do?
