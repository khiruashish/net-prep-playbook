# Graphics basics

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Drawing on a screen dot by dot: raster and random scan, line, circle and ellipse drawing, filling*

**In this lesson:** the basics; Display devices and monitors; Input devices; DDA and Bresenham, step by step; Midpoint circle, step by step; Filling shapes; Refresh rate, aspect ratio and memory; Side effects of scan conversion; Segments and GKS; Aspect ratio, bitmap and pixmap; Colour and screen words.

**Exam weight:** 20 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q41; [June 2019](../../previous-papers/sessions/june-2019.md) Q27.

## Display devices and monitors

- **CRT:** an electron beam hits a phosphor-coated screen. The glow fades, so the picture is redrawn (**refreshed**) many times a second.
- **LCD:** liquid crystals block or pass a back light. **LED** screens use LEDs as that light. **Plasma** and **OLED** pixels make their own light.
- **Shadow mask** CRTs use three beams, red, green and blue, through tiny holes. **Beam penetration** gives only a few colours and is used with random scan.

**Interlacing** draws the odd lines and then the even ones to reduce flicker.

**Worked example.** A 640 × 480 screen refreshed 60 times a second: 640 × 480 × 60 = 18,432,000 pixels per second. Each pixel gets about 54 ns, ignoring the time for the beam to return.

**Asked in:** [December 2022, Shift II](../../previous-papers/sessions/december-2022-shift-ii.md) Q87.

## Input devices

Keyboard, mouse, trackball, joystick, touch panel, **light pen** (senses the glow on a CRT), **digitiser tablet** (traces drawings) and scanner. Graphics software groups them by what they give: **locator** (a position), **stroke** (many positions), **valuator** (a number), **choice**, **pick** (an object) and **string**.

**Asked in:** [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q68.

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

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q43; [November 2021](../../previous-papers/sessions/november-2021.md) Q7.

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

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q70.

## Refresh rate, aspect ratio and memory

**Worked example.** 800 × 600 pixels with 100 ns for each pixel. One picture: 480,000 × 100 ns = 48 ms, so about **20.8** pictures a second.

**Persistence:** how long the phosphor glows. **Flicker** is seen below about 50 to 60 pictures a second.

**Parts of a CRT:** electron gun, control grid (brightness), focusing system, deflection plates or coils, phosphor screen.

**Layers of an LCD:** polarising film, glass, transparent conductor, liquid crystal, and the same again. The crystal turns the light; the film lets only one direction through.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q13, Q15; [July 2018](../../previous-papers/july-2018-paper-2.md) Q8.

## Side effects of scan conversion

- **Staircase (jaggies):** a slanting line looks like steps.
- **Unequal intensity:** a diagonal line has the same number of dots over a longer length, so it looks fainter: by a factor of √2 at 45°.
- **Overstrike:** a dot drawn twice looks brighter.
- **Picket fence problem:** evenly spaced bars do not fall on whole pixels. **Global aliasing** moves the bars unevenly; **local aliasing** keeps the distance but changes the total length.

**Anti-aliasing:** **supersampling** (work at a higher resolution, then average) and **area sampling** (brightness = part of the pixel covered).

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q17; [December 2024](../../previous-papers/sessions/december-2024.md) Q51.

## Segments and GKS

A **segment** is a named group of drawing commands. You can move, turn, resize, hide, highlight or delete it as a unit. **GKS** was the first international graphics standard; **PHIGS** added 3-D and nested structures.

**DDA, worked:** from (0, 0) to (10, 5): slope 0.5, so (0, 0), (1, 0.5), (2, 1), (3, 1.5) before rounding.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q14, Q16, Q18.

## Aspect ratio, bitmap and pixmap

**Aspect ratio** = pixel columns ÷ scan lines, such as 1920/1080 = 16:9. **Bitmap:** 1 bit for each pixel (black and white). **Pixmap:** several bits for each pixel. **Depth:** bits for each pixel.

**Asked in:** [December 2019](../../previous-papers/sessions/december-2019.md) Q19; [June 2026](../../previous-papers/sessions/june-2026.md) Q83.

## Colour and screen words

- **Hue:** the colour itself (its main **wavelength**). **Saturation:** how pure. **Brightness:** how strong.
- **Fluorescence:** light while the beam hits the phosphor. **Phosphorescence:** light afterwards. **Persistence:** how long it glows.
- **Side effects of drawing with dots:** staircase lines (jaggies), slanted lines that look fainter, uneven gaps (picket fence). **Anti-aliasing** softens them.

**Worked example.** A 12-megapixel picture with 24-bit colour needs 12 × 3 = 36 MB; black and white at 1 bit needs 1.5 MB.

**Asked in:** [November 2021](../../previous-papers/sessions/november-2021.md) Q6; [December 2023](../../previous-papers/sessions/december-2023.md) Q12; [December 2024](../../previous-papers/sessions/december-2024.md) Q51, Q80.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q13: Statements on a CRT.
- Q14: Operations on GKS segments.
- Q15: Match parts of an LCD.
- Q16: Which step of Bresenham's circle algorithm is wrong?
- Q17: Side effects of scan conversion.
- Q18: First four DDA points from (0,0) to (8,4).

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q8: 640 × 480 pixels, 200 ns each. Refresh rate?

---

[Previous: Web programming](../unit-03/06-web-programming.md) · [Next: 2-D geometry and viewing](../unit-03/08-2-d-geometry-and-viewing.md)
