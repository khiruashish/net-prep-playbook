# Computer graphics: 3-D

[Back to Unit 3](../03-programming-languages-graphics.md)

**Syllabus covered:** polygon and quadric surfaces; splines; Bezier and B-spline curves and surfaces; illumination models; polygon rendering; 3-D viewing pipeline; projections; clipping.

## Describing a solid

**Start here.** A computer knows only points and numbers. The commonest trick is to cover a surface with many small flat polygons, mostly triangles.

- **Polygon mesh:** tables of vertices, edges and faces. The plane is Ax + By + Cz + D = 0, and (A, B, C) is its *normal*.
- **Quadric surfaces:** sphere, ellipsoid, torus (strictly, a torus is of degree 4).
- **Others:** sweep, constructive solid geometry (union, intersection, difference), octree, fractals.

A point with Ax + By + Cz + D < 0 is behind the face; > 0 is in front.

## Curves

**Start here.** A designer places a few *control points* and the computer draws a smooth curve near them.

*Interpolation* passes **through** the points. *Approximation* passes **near** them.

| Joining of two pieces | Same at the joint |
|---|---|
| C⁰ | Position |
| C¹ | Also the first derivative |
| C² | Also the second derivative |

### Bezier

> P(u) = Σ C(n, i) uⁱ (1 − u)ⁿ⁻ⁱ Pᵢ, for u from 0 to 1

![Cubic Bezier curve with its four control points](../../assets/diagrams/bezier-curve.svg)

- n + 1 points give degree **n**. A cubic has 4 points.
- It passes through the **first and last** points only.
- It touches P₀P₁ at the start and the last leg at the end.
- It stays inside the **convex hull** of its points.
- **Global control:** moving one point changes the whole curve.

**Worked example.** (0, 0), (2, 4), (6, 4), (8, 0) at u = ½. The weights are 1/8, 3/8, 3/8, 1/8. x = (0 + 6 + 18 + 8)/8 = **4**; y = (0 + 12 + 12 + 0)/8 = **3**.

### B-spline

| | Bezier | B-spline |
|---|---|---|
| Degree | Fixed by the number of points | **Chosen freely** |
| Control | Global | **Local** |
| Through the end points | Yes | Only with repeated knots |

With n + 1 points and order k (degree k − 1): **n + k + 1** knots, n − k + 2 pieces, and C^(k − 2) smoothness. For 6 points and order 4: 10 knots, 3 pieces.

**NURBS** adds weights, so it can also draw exact circles.

**Surfaces** use a grid of control points: P(u, v) = ΣΣ Pᵢⱼ Bᵢ(u) Bⱼ(v). A bicubic Bezier patch has **16** points.

## 3-D transformations

Matrices are **4 × 4**. Translation and scaling simply add z. Rotation about the z-axis leaves z, about x leaves x, about y leaves y.

**Rotation about any axis:** move the axis through the origin → turn it to the z-axis → rotate → undo both. That is R = T⁻¹ Rx⁻¹ Ry⁻¹ Rz Ry Rx T.

## Projection

**Start here.** The world is 3-D, the screen is flat. *Parallel* projection keeps sizes, as in a building plan. *Perspective* makes far things smaller, as the eye does.

```mermaid
flowchart TD
  P[Projection] --> A[Parallel]
  P --> B[Perspective]
  A --> A1["Orthographic: rays at 90° to the plane"]
  A --> A2[Oblique]
  A1 --> A3[Front, top, side]
  A1 --> A4["Axonometric: isometric, dimetric, trimetric"]
  A2 --> A5["Cavalier: depth at full length"]
  A2 --> A6["Cabinet: depth at half length"]
  B --> B1["1, 2 or 3 vanishing points"]
```

**Perspective formula** with the eye at the origin and the plane at distance d: x′ = xd/z, y′ = yd/z. For (6, 3, 12) and d = 4: **(2, 1)**.

Lines that are parallel, but not parallel to the plane, meet at a *vanishing point*.

**Viewing pipeline:** model → world → view → projection → clip → viewport. The **view volume** is a box (parallel) or a cut pyramid, the *frustum* (perspective). 3-D Cohen-Sutherland needs **6** bits.

## Hidden surfaces

| Method | Works on | Idea |
|---|---|---|
| Back-face removal | Object | Drop faces that look away |
| **Z-buffer** | Image | Keep the nearest depth for each pixel |
| Painter's | Both | Draw far to near |
| Scan line | Image | One line at a time |
| BSP tree | Object | Splits space once, for any viewpoint |
| Warnock | Image | Divide the screen until simple |

Z-buffer needs memory for one depth per pixel. It needs no sorting, but handles transparent things badly.

## Light

> I = kₐIₐ + k_d I_l (N·L) + k_s I_l (R·V)ⁿ

| Part | Depends on | Looks like |
|---|---|---|
| Ambient | Nothing | Even background light |
| Diffuse (Lambert) | Angle of light and normal | Matt, like chalk |
| Specular (**Phong**) | Also the viewer | A shiny spot; larger n = smaller, sharper spot |

*Example.* Light at 60° from the normal: cos 60° = 0.5, so half the diffuse light.

### Shading polygons

| Method | Calculates light | Interpolates | Result |
|---|---|---|---|
| Flat | Once for each face | Nothing | Faces are visible |
| **Gouraud** | At each vertex | **Colours** | Smooth; may miss highlights; Mach bands |
| **Phong** | At each pixel | **Normals** | Best highlights, slower |

**Trap.** The Phong *illumination* model and Phong *shading* are different things.

**Ray tracing** follows light backwards from the eye: good mirrors, glass and shadows. **Radiosity** computes light exchanged between matt surfaces: soft, and independent of the viewer.

**Texture mapping** puts a picture on a surface. **Anti-aliasing** softens jagged edges by supersampling or area sampling.

## Check yourself

1. How many control points does a Bezier curve of degree 4 have?
2. Which shading interpolates normals?
3. How many bits has the region code in 3-D?
4. What happens to a B-spline curve far away when one control point moves?

<details>
<summary>Show answers</summary>

1. **5**.
2. **Phong shading**.
3. **6**.
4. **Nothing**; the control is local.

</details>
