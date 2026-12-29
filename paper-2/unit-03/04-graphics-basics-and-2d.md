# Computer graphics: display, drawing and 2-D

[Back to Unit 3](../03-programming-languages-graphics.md)

**Syllabus covered:** display devices; raster and random scan; monitors; input devices; points and lines; line, circle and ellipse algorithms; polygon, boundary and flood fill; 2-D transformations; homogeneous coordinates; composite transforms; coordinate systems; viewing pipeline; window to viewport; line and polygon clipping.

## Display

**Start here.** A picture on the screen is a grid of dots, *pixels*. The colours of all dots are kept in a memory called the **frame buffer**.

| | Raster scan | Random (vector) scan |
|---|---|---|
| Draws | Line by line, the whole screen | Only the lines of the picture |
| Memory | Frame buffer of pixels | List of drawing commands |
| Good for | Photos, shading | Sharp line drawings |
| Weak point | Jagged edges (*aliasing*) | No real shading |

**Frame buffer size** = width × height × bits per pixel. 1024 × 768 × 24 bits = 2,359,296 bytes = **2.25 MB**.

**Colours:** n bits give 2ⁿ. With a *lookup table* of 24-bit entries, 8 bits per pixel show 256 colours at once out of 16.7 million.

- **Refresh rate:** times per second that the picture is redrawn. **Interlacing:** odd lines, then even lines.
- **Colour CRT:** *shadow mask* (many colours), *beam penetration* (four colours, for random scan).
- **Flat panels:** LCD (needs a back light), LED and OLED, plasma.
- **Aspect ratio** and **resolution** describe the grid.

**Input devices:** keyboard, mouse, trackball, joystick, light pen, touch panel, digitiser, scanner. *Logical* classes: locator, stroke, string, valuator, choice, pick.

## Drawing a line

**Start here.** The true line passes between pixels. For each step, choose the nearer pixel.

### DDA

Steps = max(∣Δx∣, ∣Δy∣). Add Δx/steps and Δy/steps each time and round. It is simple but uses fractions.

### Bresenham (slope 0 to 1)

Only whole numbers, so it is fast.

> p₀ = 2Δy − Δx. If p < 0: next (x + 1, y), p = p + 2Δy. If not: next (x + 1, y + 1), p = p + 2Δy − 2Δx.

**Worked example.** From (2, 3) to (8, 7): Δx = 6, Δy = 4. p₀ = 2, 2Δy = 8, 2Δy − 2Δx = −4.

| Step | p | Next pixel |
|---|---|---|
| Start | 2 | (2, 3) |
| 1 | 2 | (3, 4) |
| 2 | −2 | (4, 4) |
| 3 | 6 | (5, 5) |
| 4 | 2 | (6, 6) |
| 5 | −2 | (7, 6) |
| 6 | 6 | (8, 7) |

### Midpoint circle

Work out one **eighth** and copy it by symmetry.

> p₀ = 1 − r. If p < 0: next (x + 1, y), p = p + 2x + 1. If not: next (x + 1, y − 1), p = p + 2x + 1 − 2y, with the *new* x and y.

**Worked example.** r = 8, start (0, 8), p₀ = −7.

| p | Next pixel |
|---|---|
| −7 | (1, 8) |
| −4 | (2, 8) |
| 1 | (3, 7) |
| −6 | (4, 7) |
| 3 | (5, 6) |

**Ellipse:** symmetry gives a **quarter**. There are two regions, split where the slope is −1: step in x first, then in y. For region 1, p₀ = b² − a²b + a²/4.

## Filling

| Method | Starts from | Rule |
|---|---|---|
| Scan line | Edges of the polygon | On each line, sort the crossings and fill between pairs |
| Boundary fill | A point inside | Spread until the **boundary colour** |
| Flood fill | A point inside | Replace one **old colour** |

*4-connected* spreads to 4 neighbours; *8-connected* also diagonally, and can leak through a thin diagonal line.

**Inside or outside?** *Odd-even:* draw a ray; an odd number of crossings is inside. *Winding number:* non-zero is inside. They can differ for a star.

## 2-D transformations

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

## Window to viewport

**Start here.** The *window* is the part of the world that you choose. The *viewport* is where it appears on the screen, like a camera view and the photo in an album.

```mermaid
flowchart LR
  M[Model coordinates] --> W[World] --> V[Viewing] --> N[Normalised] --> D[Device]
```

> xv = xvmin + (xw − xwmin) × sx, with sx = viewport width ÷ window width

**Example.** Window (0, 0) to (100, 50), viewport (200, 100) to (400, 300). Point (25, 10): sx = 2, sy = 4, so **(250, 140)**. Since sx ≠ sy, the picture is stretched.

## Clipping

Remove what is outside the window.

### Cohen-Sutherland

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

### Polygons

**Sutherland-Hodgman** clips against one border after another. For each edge from S to P:

| S → P | Output |
|---|---|
| In → in | P |
| In → out | The crossing point |
| Out → in | The crossing point **and** P |
| Out → out | Nothing |

For *concave* polygons it may leave extra joining edges. **Weiler-Atherton** solves this.

## Check yourself

1. How many bytes does a 640 × 480 screen with 256 colours need?
2. Rotate (1, 0) by 90° anticlockwise about the origin.
3. The end codes are 1000 and 1010. Accept, reject or test further?
4. Bresenham from (0, 0) to (5, 2). Find p₀.

<details>
<summary>Show answers</summary>

1. **307,200** (300 KB).
2. **(0, 1)**.
3. **Reject**: AND = 1000.
4. **−1**. 4 − 5.

</details>
