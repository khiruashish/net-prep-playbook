# Graphics basics

[Unit 3: Programming Languages and Computer Graphics](../03-programming-languages-graphics.md)

*Drawing on a screen dot by dot: raster and random scan, line, circle and ellipse drawing, filling*

**Exam weight:** 20 questions in 11 of 19 past papers ([compare topics](../../previous-papers/most-asked-topics.md)).

## Learn

### The basics

A screen is a grid of tiny dots called **pixels**. **Computer graphics** decides which dots to light.

```mermaid
flowchart TD
  N0["Program"] --> N1
  N1["Frame buffer: a number for each pixel"] --> N2
  N2["Display controller"] --> N3
  N3["Screen"]
```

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

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q41; [June 2019](../../previous-papers/2019.md?id=june-2019) Q27.

### Display devices and monitors

- **CRT:** an electron beam hits a phosphor-coated screen. The glow fades, so the picture is redrawn (**refreshed**) many times a second.
- **LCD:** liquid crystals block or pass a back light. **LED** screens use LEDs as that light. **Plasma** and **OLED** pixels make their own light.
- **Shadow mask** CRTs use three beams, red, green and blue, through tiny holes. **Beam penetration** gives only a few colours and is used with random scan.

**Interlacing** draws the odd lines and then the even ones to reduce flicker.

**Worked example.** A 640 × 480 screen refreshed 60 times a second: 640 × 480 × 60 = 18,432,000 pixels per second. Each pixel gets about 54 ns, ignoring the time for the beam to return.

**Asked in:** [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) Q87.

### Input devices

Keyboard, mouse, trackball, joystick, touch panel, **light pen** (senses the glow on a CRT), **digitiser tablet** (traces drawings) and scanner. Graphics software groups them by what they give: **locator** (a position), **stroke** (many positions), **valuator** (a number), **choice**, **pick** (an object) and **string**.

**Asked in:** [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) Q68.

### DDA and Bresenham, step by step

Line from (0, 0) to (5, 3). Δx = 5, Δy = 3.

![Bresenham line from (0, 0) to (5, 3): the chosen pixels against the true line](../../assets/diagrams/bresenham-line.svg)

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

**Asked in:** [December 2018](../../previous-papers/2018.md?id=december-2018) Q43; [November 2021](../../previous-papers/2021.md?id=november-2021) Q7.

### Midpoint circle, step by step

Radius 5, centre at the origin. Start at (0, 5) with p = 1 − 5 = −4. If p &lt; 0: x increases, y stays, and p increases by 2x + 1 (new x). Otherwise y also decreases, and p increases by 2x + 1 − 2y (new values).

| p | Next (x, y) | New p |
|---|---|---|
| −4 | (1, 5) | −4 + 3 = −1 |
| −1 | (2, 5) | −1 + 5 = 4 |
| 4 | (3, 4) | 4 + 7 − 8 = 3 |
| 3 | (4, 3) | Stop, because x ≥ y |

Mirror each dot 8 ways: (2, 5) also gives (5, 2), (−2, 5) and so on. The **midpoint ellipse** works alike but has two regions, because the slope passes −1 on the way.

### Filling shapes

**Scan-line fill:** for each row, find where it crosses the edges, sort the crossings and fill between pairs. At a corner, count carefully, or the wrong side is filled.

![Scan-line fill: crossings on one row are sorted and filled in pairs](../../assets/diagrams/scan-line-fill.svg)

**Inside or outside?** **Odd-even rule:** draw a ray from the point; an odd number of crossings means inside. **Non-zero winding rule:** count direction as well.

**Boundary fill** starts inside and spreads until it meets the border colour. **Flood fill** replaces the old inside colour, so the border may have many colours. Both spread to **4** neighbours (up, down, left, right) or **8** (with diagonals). An 8-connected fill can leak through a thin diagonal border.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q70.

### Refresh rate, aspect ratio and memory

**Worked example.** 800 × 600 pixels with 100 ns for each pixel. One picture: 480,000 × 100 ns = 48 ms, so about **20.8** pictures a second.

**Persistence:** how long the phosphor glows. **Flicker** is seen below about 50 to 60 pictures a second.

**Parts of a CRT:** electron gun, control grid (brightness), focusing system, deflection plates or coils, phosphor screen.

**Layers of an LCD:** polarising film, glass, transparent conductor, liquid crystal, and the same again. The crystal turns the light; the film lets only one direction through.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q13, Q15; [July 2018](../../previous-papers/july-2018-paper-2.md) Q8.

### Side effects of scan conversion

- **Staircase (jaggies):** a slanting line looks like steps.
- **Unequal intensity:** a diagonal line has the same number of dots over a longer length, so it looks fainter: by a factor of √2 at 45°.
- **Overstrike:** a dot drawn twice looks brighter.
- **Picket fence problem:** evenly spaced bars do not fall on whole pixels. **Global aliasing** moves the bars unevenly; **local aliasing** keeps the distance but changes the total length.

**Anti-aliasing:** **supersampling** (work at a higher resolution, then average) and **area sampling** (brightness = part of the pixel covered).

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q17; [December 2024](../../previous-papers/2024.md?id=december-2024) Q51.

### Segments and GKS

A **segment** is a named group of drawing commands. You can move, turn, resize, hide, highlight or delete it as a unit. **GKS** was the first international graphics standard; **PHIGS** added 3-D and nested structures.

**DDA, worked:** from (0, 0) to (10, 5): slope 0.5, so (0, 0), (1, 0.5), (2, 1), (3, 1.5) before rounding.

**Asked in:** [December 2016 Paper 3](../../previous-papers/december-2016-paper-3.md) Q14, Q16, Q18.

### Aspect ratio, bitmap and pixmap

**Aspect ratio** = pixel columns ÷ scan lines, such as 1920/1080 = 16:9. **Bitmap:** 1 bit for each pixel (black and white). **Pixmap:** several bits for each pixel. **Depth:** bits for each pixel.

**Asked in:** [December 2019](../../previous-papers/2019.md?id=december-2019) Q19; [June 2026](../../previous-papers/2026.md?id=june-2026) Q83.

### Colour and screen words

- **Hue:** the colour itself (its main **wavelength**). **Saturation:** how pure. **Brightness:** how strong.
- **Fluorescence:** light while the beam hits the phosphor. **Phosphorescence:** light afterwards. **Persistence:** how long it glows.
- **Side effects of drawing with dots:** staircase lines (jaggies), slanted lines that look fainter, uneven gaps (picket fence). **Anti-aliasing** softens them.

**Worked example.** A 12-megapixel picture with 24-bit colour needs 12 × 3 = 36 MB; black and white at 1 bit needs 1.5 MB.

**Asked in:** [November 2021](../../previous-papers/2021.md?id=november-2021) Q6; [December 2023](../../previous-papers/2023.md?id=december-2023) Q12; [December 2024](../../previous-papers/2024.md?id=december-2024) Q51, Q80.

## Exam notes

A shorter, denser version of the topic with rules, tables and traps. Read it after the lesson, and again when you revise.

### Display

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

### Drawing a line

**Start here.** The true line passes between pixels. For each step, choose the nearer pixel.

#### DDA

Steps = max(∣Δx∣, ∣Δy∣). Add Δx/steps and Δy/steps each time and round. It is simple but uses fractions.

#### Bresenham (slope 0 to 1)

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

#### Midpoint circle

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

### Filling

| Method | Starts from | Rule |
|---|---|---|
| Scan line | Edges of the polygon | On each line, sort the crossings and fill between pairs |
| Boundary fill | A point inside | Spread until the **boundary colour** |
| Flood fill | A point inside | Replace one **old colour** |

*4-connected* spreads to 4 neighbours; *8-connected* also diagonally, and can leak through a thin diagonal line.

**Inside or outside?** *Odd-even:* draw a ray; an odd number of crossings is inside. *Winding number:* non-zero is inside. They can differ for a star.

## Practice

### Quick check

Answer aloud or on paper, then open the answers.

1. How many bytes does a 640 × 480 screen with 256 colours need?
2. Bresenham from (0, 0) to (5, 2). Find p₀.

<details>
<summary>Show answers</summary>

1. **307,200** (300 KB).
2. **−1**. 4 − 5.

</details>

### Questions

Original practice questions, not previous-year questions.

**Q1.** *Frame buffer.* How much memory does a screen of 1024 × 1024 pixels with 256 colours need?

- (A) 8 MB
- (B) 1 MB
- (C) 3 MB
- (D) 256 KB

<details><summary>Show answer</summary>

**(B)** 1 MB

256 colours need 8 bits = 1 byte. 1024 × 1024 bytes = 1 MB.

</details>

**Q2.** *Bresenham start.* A line goes from (1, 1) to (8, 5). What is the first decision value 2Δy − Δx?

- (A) −1
- (B) 8
- (C) 3
- (D) 1

<details><summary>Show answer</summary>

**(D)** 1

Δx = 7 and Δy = 4: 8 − 7 = 1.

</details>

**Q3.** *Display words.* Match each word with its meaning.

| | List I | | List II |
|---|---|---|---|
| **A** | Raster scan | **I** | The beam draws only the lines of the picture |
| **B** | Random scan | **II** | The beam goes over all rows |
| **C** | Resolution | **III** | Number of pixels |
| **D** | Refresh rate | **IV** | Pictures drawn in a second |

Options:

- (A) A-II, B-I, C-III, D-IV
- (B) A-II, B-III, C-I, D-IV
- (C) A-II, B-IV, C-III, D-I
- (D) A-IV, B-I, C-III, D-II

<details><summary>Show answer</summary>

**(A)** A-II, B-I, C-III, D-IV

Random scan is also called vector scan.

</details>

**Q4.** *Filling.* Which filling method starts from one inside point and paints until it meets a given **border colour**?

- (A) Edge fill
- (B) Boundary fill
- (C) Flood fill
- (D) Scan-line fill

<details><summary>Show answer</summary>

**(B)** Boundary fill

Flood fill instead replaces one **old colour** by a new one.

</details>

**Q5.** *Midpoint ellipse.* For an ellipse with rx = 8 and ry = 6, centred at the origin, the initial decision parameter of region 1 in the midpoint algorithm is

- (A) 52
- (B) −400
- (C) −348
- (D) −332

<details><summary>Show answer</summary>

**(D)** p₀ = ry² − rx²·ry + rx²/4 = 36 − 384 + 16 = −332.

</details>

**Q6.** *Logical input devices.* Which logical input device is used to select an existing part of a picture?

- (A) Valuator
- (B) Stroke
- (C) Pick
- (D) Locator

<details><summary>Show answer</summary>

**(C)** A locator gives one position, a stroke gives a series of positions and a valuator gives a number.

</details>

## Past papers

13 questions on this topic since December 2018. The numbers follow the copies named on the [past papers page](../../previous-papers/README.md); open a session to see the matching sub-topic.

| Session | Question numbers |
|---|---|
| [June 2026](../../previous-papers/2026.md?id=june-2026) | 83 |
| [December 2024](../../previous-papers/2024.md?id=december-2024) | 51, 80 |
| [December 2023](../../previous-papers/2023.md?id=december-2023) | 12 |
| [December 2022, Shift II](../../previous-papers/2022.md?id=december-2022-shift-ii) | 87 |
| [December 2022, Shift I](../../previous-papers/2022.md?id=december-2022-shift-i) | 68 |
| [November 2021](../../previous-papers/2021.md?id=november-2021) | 6, 7 |
| [December 2019](../../previous-papers/2019.md?id=december-2019) | 19, 70 |
| [June 2019](../../previous-papers/2019.md?id=june-2019) | 27 |
| [December 2018](../../previous-papers/2018.md?id=december-2018) | 41, 43 |

### Official papers, 2016 to 2018

These have explained answers on this site.

[December 2016, Paper 3](../../previous-papers/december-2016-paper-3.md)

- Q13: Statements on a CRT.
- Q14: Operations on GKS segments.
- Q15: Match parts of an LCD.
- Q16: Which step of Bresenham's circle algorithm is wrong?
- Q17: Side effects of scan conversion.
- Q18: First four DDA points from (0,0) to (8,4).

[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q8: 640 × 480 pixels, 200 ns each. Refresh rate?
