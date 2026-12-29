# Graphics basics

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Drawing on a screen dot by dot: raster and random scan, line, circle and ellipse drawing, filling*

**In this lesson:** the basics; Display devices and monitors; Input devices; DDA and Bresenham, step by step; Midpoint circle, step by step; Filling shapes.

## The basics

A screen is a grid of tiny dots called **pixels**. **Computer graphics** decides which dots to light.

- **Raster scan:** draws row by row from the top, like reading a page. Used in normal screens.
- **Random (vector) scan:** draws only the lines needed, like a pen.

**Frame buffer** is the memory holding the colour of each pixel.

**Worked example.** A 1024 × 768 screen with 24 bits per pixel: 1024 × 768 × 3 bytes = 2,359,296 bytes = 2.25 MB.

**Drawing a line:** a true line passes between dots, so we choose the nearest ones.

- **DDA:** steps along and adds the slope each time. It uses decimals and rounding.
- **Bresenham:** uses only whole numbers, so it is faster. It keeps a decision value: for a gentle slope, p₀ = 2Δy − Δx.

**Worked example.** Line from (2,2) to (6,4), DDA: Δx = 4, Δy = 2, slope 0.5. Before rounding: (2,2), (3,2.5), (4,3), (5,3.5), (6,4).

**Circle:** the **midpoint algorithm** finds only one eighth of the circle, then mirrors it 8 ways. Starting value: p₀ = 1 − r. An **ellipse** is mirrored 4 ways.

**Filling shapes:** **scan-line fill** fills between edges, row by row. **Boundary fill** spreads until it meets the border colour. **Flood fill** replaces one old colour.

**Anti-aliasing** softens the jagged edges ("staircase" look) by using in-between shades.

**Exam tip.** Resolution is the number of pixels. Aspect ratio is width to height.

**Quick check.** Why is Bresenham preferred to DDA?

<details>
<summary>Show the answer</summary>

It uses only whole-number addition, so it is faster and has no rounding error build-up.

</details>

## Display devices and monitors

- **CRT:** an electron beam hits a phosphor-coated screen. The glow fades, so the picture is redrawn (**refreshed**) many times a second.
- **LCD:** liquid crystals block or pass a back light. **LED** screens use LEDs as that light. **Plasma** and **OLED** pixels make their own light.
- **Shadow mask** CRTs use three beams, red, green and blue, through tiny holes. **Beam penetration** gives only a few colours and is used with random scan.

**Interlacing** draws the odd lines and then the even ones to reduce flicker.

**Worked example.** A 640 × 480 screen refreshed 60 times a second: 640 × 480 × 60 = 18,432,000 pixels per second. Each pixel gets about 54 ns, ignoring the time for the beam to return.

## Input devices

Keyboard, mouse, trackball, joystick, touch panel, **light pen** (senses the glow on a CRT), **digitiser tablet** (traces drawings) and scanner. Graphics software groups them by what they give: **locator** (a position), **stroke** (many positions), **valuator** (a number), **choice**, **pick** (an object) and **string**.

## DDA and Bresenham, step by step

Line from (0, 0) to (5, 3). Δx = 5, Δy = 3.

**DDA:** slope 0.6. The y values are 0, 0.6, 1.2, 1.8, 2.4, 3.0. Rounded: 0, 1, 1, 2, 2, 3.

**Bresenham:** p₀ = 2Δy − Δx = 1. If p ≥ 0, go up and add 2Δy − 2Δx = −4. If p &lt; 0, stay level and add 2Δy = 6.

| Step | p | Next point |
|---|---|---|
| 0 | 1 | (1, 1) |
| 1 | −3 | (2, 1) |
| 2 | 3 | (3, 2) |
| 3 | −1 | (4, 2) |
| 4 | 5 | (5, 3) |

Both choose the same dots, but Bresenham used only whole numbers.

## Midpoint circle, step by step

Radius 5, centre at the origin. Start at (0, 5) with p = 1 − 5 = −4. If p &lt; 0: x increases, y stays, and p increases by 2x + 1 (new x). Otherwise y also decreases, and p increases by 2x + 1 − 2y (new values).

| p | Next (x, y) | New p |
|---|---|---|
| −4 | (1, 5) | −4 + 3 = −1 |
| −1 | (2, 5) | −1 + 5 = 4 |
| 4 | (3, 4) | 4 + 7 − 8 = 3 |
| 3 | (4, 3) | Stop, because x ≥ y |

Mirror each dot 8 ways: (2, 5) also gives (5, 2), (−2, 5) and so on. The **midpoint ellipse** works alike but has two regions, because the slope passes −1 on the way.

## Filling shapes

**Scan-line fill:** for each row, find where it crosses the edges, sort the crossings and fill between pairs. At a corner, count carefully, or the wrong side is filled.

**Inside or outside?** **Odd-even rule:** draw a ray from the point; an odd number of crossings means inside. **Non-zero winding rule:** count direction as well.

**Boundary fill** starts inside and spreads until it meets the border colour. **Flood fill** replaces the old inside colour, so the border may have many colours. Both spread to **4** neighbours (up, down, left, right) or **8** (with diagonals). An 8-connected fill can leak through a thin diagonal border.

---

[Previous: Web programming](../unit-03/06-web-programming.md) · [Next: 2-D geometry and viewing](../unit-03/08-2-d-geometry-and-viewing.md)
