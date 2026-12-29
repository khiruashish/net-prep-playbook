# 3-D graphics

[Back to Unit 3 lessons](../unit-03.md) · [Detailed notes for this unit](../../paper-2/03-programming-languages-graphics.md)

*Curves, surfaces, 3-D transforms, projection, and hiding surfaces you cannot see*

**In this lesson:** the basics; Polygon and quadric surfaces; 3-D transformations; Bézier curves, worked; B-spline curves and continuity; Projections; Visible surface detection; Illumination and shading; Painter's algorithm and back faces; Quadric surface equations; The middle of a Bézier curve; what projections keep; Which point hides another?.

**Exam weight:** 18 questions in 11 of 19 past papers ([compare lessons](../../previous-papers/most-asked-topics.md)).

## The basics

3-D graphics adds depth, called z. Points become (x, y, z), and matrices become 4 × 4.

**Projection** turns 3-D into a flat picture:

- **Parallel projection:** lines stay parallel and sizes stay true. Used in engineering drawings. **Orthographic** looks straight on; **oblique** looks at a slant.
- **Perspective projection:** far things look smaller, as with railway tracks that seem to meet at a **vanishing point**. It looks real.

**Worked example.** Eye at the origin, screen at distance d = 2, point (4, 6, 8): x′ = x·d/z = 1, y′ = 6 × 2/8 = 1.5.

**Curves** are drawn from a few **control points**.

- **Bézier curve:** n + 1 points give degree n. It passes through the first and last points, and stays inside the convex hull of the points. Moving one point changes the whole curve.
- **B-spline curve:** the degree does not depend on the number of points. Moving one point changes only a nearby part (**local control**).

**Hidden surface removal** avoids drawing what is behind something else.

- **Z-buffer:** for each pixel, keep the colour of the nearest surface. Simple; needs extra memory.
- **Back-face removal:** skip faces that point away from you.
- **Painter's algorithm:** draw far things first, then nearer ones over them.
- **BSP tree** and **scan-line** methods sort the surfaces.

**Shading:** **Gouraud** blends colours across a face; **Phong** blends directions, giving better shine.

**Exam tip.** Z-buffer is an image-space method. Back-face removal is an object-space method.

**Quick check.** A Bézier curve has 4 control points. What is its degree?

<details>
<summary>Show the answer</summary>

3 (cubic).

</details>

## Polygon and quadric surfaces

Most 3-D objects are stored as a **mesh** of small triangles. We keep a **vertex table**, an **edge table** and a **polygon table**, so that shared corners are stored once.

**Plane equation:** Ax + By + Cz + D = 0. (A, B, C) is the **normal**, the direction the face looks.

**Quadric surfaces** have a second-degree equation: a sphere is x² + y² + z² = r². Ellipsoids and doughnuts (**torus**) are others.

## 3-D transformations

| Turn about | What stays the same |
|---|---|
| z-axis | z: x′ = x cos θ − y sin θ, y′ = x sin θ + y cos θ |
| x-axis | x: y′ = y cos θ − z sin θ, z′ = y sin θ + z cos θ |
| y-axis | y: z′ = z cos θ − x sin θ, x′ = z sin θ + x cos θ |

To turn about any line: move it to pass through the origin, turn it to lie on an axis, rotate, and undo the first steps.

## Bézier curves, worked

A curve with points P₀…Pₙ is the sum of each point × C(n, i) uⁱ (1 − u)ⁿ⁻ⁱ, for u from 0 to 1.

**Worked example.** Points (0,0), (2,4), (4,0) at u = 0.5: weights 0.25, 0.5, 0.25. x = 0 + 1 + 1 = 2, y = 0 + 2 + 0 = 2. The curve passes (2, 2).

The weights always add up to 1, which is why the curve stays inside the shape made by its points. A **Bézier surface** uses a grid of points.

**Asked in:** [November 2020](../../previous-papers/sessions/november-2020.md) Q82; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q12; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q63.

## B-spline curves and continuity

A B-spline of **order k** has degree k − 1. With n + 1 points it uses n + k + 1 **knots**. Each point affects only k pieces, so changes stay local.

**How smoothly do pieces join?** **C⁰:** they meet. **C¹:** the same direction and speed. **C²:** also the same bend. A cubic B-spline gives C².

## Projections

```mermaid
flowchart TD
  P[Projection] --> A[Parallel] --> O[Orthographic]
  A --> B[Oblique]
  P --> R[Perspective: 1, 2 or 3 vanishing points]
  O --> I[Axonometric: isometric, dimetric, trimetric]
  B --> C[Cavalier: true depth]
  B --> D[Cabinet: half depth]
```

**Orthographic** rays meet the screen at 90°. **Oblique** rays meet it at a slant. **Isometric** shows three faces with all axes shortened equally.

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q44; [June 2025](../../previous-papers/sessions/june-2025.md) Q63.

## Visible surface detection

**Worked example.** Z-buffer: at one pixel a red face has depth 5 and a blue face depth 3 (smaller is nearer). Start with infinity. Red: 5 &lt; infinity, store red. Blue: 3 &lt; 5, store blue. The pixel is blue, whatever the order of drawing.

**Worked example.** Z-buffer memory for 1024 × 1024 with 24 bits of depth: 3 MB.

**Back-face test:** if the viewer's direction and the face normal point the same way (V · N ≥ 0), the face looks away and is skipped. It removes about half the faces.

## Illumination and shading

Light on a surface has three parts:

- **Ambient:** light from everywhere: Ka × Ia.
- **Diffuse:** a matt surface; brightest when it faces the lamp: Kd × Il × (N · L).
- **Specular:** the shiny spot: Ks × Il × (R · V)ⁿ. A bigger n makes a smaller, sharper spot.

| Shading | Works out light | Look |
|---|---|---|
| Flat | Once for each face | Faces visible |
| Gouraud | At corners, then blends colours | Smooth, may miss bright spots |
| Phong | Blends normals, light at every pixel | Best, slowest |

**Asked in:** [June 2019](../../previous-papers/sessions/june-2019.md) Q30; [November 2020](../../previous-papers/sessions/november-2020.md) Q47.

## Painter's algorithm and back faces

**Painter's algorithm:** sort faces by depth and paint from far to near, as an artist paints the sky first. It fails when faces overlap in a ring (A over B, B over C, C over A) or pass through each other; then a face must be cut.

**Back-face culling** alone is enough only for a single convex solid. For other scenes it just reduces the work.

**Asked in:** [July 2018](../../previous-papers/july-2018-paper-2.md) Q9; [September 2022](../../previous-papers/sessions/september-2022.md) Q17; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q68.

## Quadric surface equations

| Surface | Equation | Looks like |
|---|---|---|
| Ellipsoid | x²/a² + y²/b² + z²/c² = 1 | Egg |
| One-sheet hyperboloid | x²/a² + y²/b² − z²/c² = 1 | Cooling tower |
| Two-sheet hyperboloid | z²/c² − x²/a² − y²/b² = 1 | Two bowls facing away |
| Elliptic cone | x²/a² + y²/b² − z²/c² = 0 | Two cones, tip to tip |
| Elliptic paraboloid | x²/a² + y²/b² = cz | Satellite dish |
| Hyperbolic paraboloid | x²/a² − y²/b² = cz | Saddle, potato crisp |

**Quick way:** one minus sign with = 1 is one sheet; two minus signs are two sheets.

**Other ways to make shapes:** **sweep** (move or turn a flat shape), **CSG** (join, cut and intersect solids), **octree** (small cubes), **fractals** (self-similar shapes for mountains and clouds).

**Shading:** Gouraud **interpolates** colours. **Painter's** is also called **depth sort**. A Z-buffer keeps the **nearest** depth.

**Asked in:** [June 2023](../../previous-papers/sessions/june-2023.md) Q11; [December 2025 (held January 2026)](../../previous-papers/sessions/december-2025-held-january-2026.md) Q63, Q68, Q69.

## The middle of a Bézier curve; what projections keep

For four control points, at t = ½: P = (P₀ + 3P₁ + 3P₂ + P₃)/8.

**Worked example.** (0, 0), (0, 4), (4, 4), (4, 0): x = (0 + 0 + 12 + 4)/8 = 2, y = (0 + 12 + 12 + 0)/8 = 3. The point is **(2, 3)**.

The curve touches only the **first and last** control points, and stays inside the shape around all four.

| Property | Perspective | Orthographic |
|---|---|---|
| Straight lines stay straight | Yes | Yes |
| Parallel lines stay parallel | No, unless parallel to the screen | Yes |
| Far things look smaller | Yes | No |

**Back-face culling** works on the object (object precision). **Z-buffer** works on pixels (image precision).

**Asked in:** [December 2018](../../previous-papers/sessions/december-2018.md) Q44, Q45; [June 2019](../../previous-papers/sessions/june-2019.md) Q29; [November 2020](../../previous-papers/sessions/november-2020.md) Q46, Q76; [November 2021](../../previous-papers/sessions/november-2021.md) Q9; [December 2022, Shift I](../../previous-papers/sessions/december-2022-shift-i.md) Q12.

## Which point hides another?

You stand at C and look at points P and Q. P hides Q when both lie on the **same ray** from C and P is nearer.

**Worked example.** C = (0, 0, −10), P = (1, 1, 0), Q = (2, 2, 10), R = (2, 1, 10).

1. Subtract C: P gives (1, 1, 10), Q gives (2, 2, 20), R gives (2, 1, 20).
2. Q's direction is exactly 2 × P's direction: the same ray. P is nearer, so **P hides Q**.
3. R's direction is not a multiple of P's, so P does not hide R.

**Foreshortening:** in an oblique projection, lines that go away from you can be drawn shorter. **Cavalier** keeps their full length. **Cabinet** draws them at **half** length, which looks more natural.

**Asked in:** [December 2023](../../previous-papers/sessions/december-2023.md) Q47.

## Previous-year questions on this lesson

Try these in the official papers. The explained answers are on the linked pages.


[July 2018, Paper 2](../../previous-papers/july-2018-paper-2.md)

- Q9: Painter's algorithm and back-face culling.

---

[Previous: 2-D geometry and viewing](../unit-03/08-2-d-geometry-and-viewing.md) · [Next: Database concepts and architecture](../unit-04/01-database-concepts-and-architecture.md)
