# Chip's Pinwheel Double-Trefoil — Definition

*Name and definition created 2026-12-21 in this chat for the rotated two-trefoil figure developed here: an inner trefoil rotated 30° relative to an outer trefoil, constructed so that each inner leaf's side arc OB is part of a single arc AB through the centre. The name "Chip's pinwheel double-trefoil" was coined in this conversation and adopted by Chip on 2026-12-21; it is not an established mathematical term, and no prior use of the name or published definition of this construction was found.*

## Informal definition

A **Chip's pinwheel double-trefoil** is a figure with 120° rotational symmetry made of nine circular arcs, all of the same radius, all passing through one centre point O. Three of the arcs are *shared*: each runs from an outer tip through O to an inner tip, supplying one side of an outer leaf and one side of an inner leaf at once. The outer three leaves form a trefoil, the inner three leaves form a smaller trefoil rotated 30° relative to it, and the whole figure has the swirling, chiral character of a pinwheel.

## Formal construction

Use coordinates with centre **O = (0, 0)**, y up. The figure is determined by one scale parameter, the inner tip distance **L_i** (canonical value 180); every arc then has radius **R = L_i**.

### Points

- Outer tips, at distance **L_o = √3 · L_i** from O (= 311.77 canonically), pointing up, down-right, and down-left:
  - **E′ = (0, L_o)**
  - **D = ( (√3/2)L_o, −L_o/2 )** = (270, −155.88) canonically
  - **A = ( −(√3/2)L_o, −L_o/2 )** = (−270, −155.88) canonically
- Inner tips, at distance **L_i** from O, rotated 30° clockwise from the outer directions:
  - **E = ( L_i/2, (√3/2)L_i )** = (90, 155.88) canonically
  - **B = ( L_i/2, −(√3/2)L_i )** = (90, −155.88) canonically
  - **C = ( −L_i, 0 )** = (−180, 0) canonically

Each outer tip direction is exactly 90° from the inner tip it is paired with below (A with B, D with E, E′ with C). This 90° pairing, with L_o = √3 L_i, is what makes the shared arcs possible.

### Arcs

Nine arcs, every one of radius R = L_i, every one passing through O:

1. **Shared arcs (3, red).** The single circular arcs **A–O–B**, **D–O–E**, and **E′–O–C**, each the minor arc through its three named points. In particular, the inner side arc OB is genuinely part of arc AB. Each shared arc splits at O into:
   - an outer segment (chord L_o, sagitta L_i/2 = 90 canonically), forming one side of an outer leaf, and
   - an inner segment (chord L_i, sagitta L_i(1 − √3/2) ≈ 24.1 canonically), forming one side of an inner leaf.
2. **Inner arcs (3, red).** The arcs **E–O–B**, **B–O–C**, and **C–O–E** through consecutive inner tips and O. Each splits at O into two inner segments, supplying the other side of two inner leaves. Together with the inner segments of the shared arcs, they bound three identical inner leaves, each of width 2·L_i(1 − √3/2) ≈ 48.2 — a true trefoil.
3. **Outer arcs (3, blue).** One arc from O to each outer tip, chord L_o, sagitta L_i/2, bulging to the opposite side of the chord from that tip's shared-arc segment. Together with the outer segments of the shared arcs, they bound three identical outer leaves, each of width L_i (= 180 canonically) — a true trefoil, rotated 30° from the inner one.

Colour (blue outer arcs, red shared and inner arcs) is presentational, not part of the geometry.

### Why every radius equals L_i

- Inner arcs: two inner tips at 120° as seen from O, both at distance L_i, so the circle through them and O has radius L_i.
- Shared arcs: an outer tip at distance √3 L_i and an inner tip at distance L_i, at 90° as seen from O; the circle through them and O also has radius L_i.
- Outer arcs: chord √3 L_i with sagitta L_i/2 gives radius ((√3 L_i/2)² + (L_i/2)²) / (2·L_i/2) = L_i.

## Properties

- **Symmetry.** The whole figure has 120° rotational symmetry about O and no mirror symmetry: it is chiral, like a pinwheel. Reflecting it gives the mirror figure, with the inner trefoil rotated 30° the other way; both handednesses are Chip's pinwheel double-trefoils.
- **Two true trefoils.** Outer and inner leaves are each three identical leaves at 120°, but at different scales (leaf widths L_i and ≈0.268 L_i) and rotated 30° relative to each other, so the inner trefoil is not nested concentrically inside the outer leaves — its tips point into the gaps between outer leaves.
- **Shared-arc condition.** This rotation is essential. If the two trefoils point the same way, requiring OB to be part of arc AB forces the outer and inner tip distances to be equal and the two trefoils to coincide; no distinct same-orientation pair exists.
- **General family.** The 30° rotation is one member of a family: if δ is the angle at O between a paired outer and inner tip, shared arcs of radius L_i exist whenever L_o / L_i = 2·cos(δ − 60°). The canonical figure uses δ = 90°, giving L_o = √3 L_i; δ = 120° is the degenerate same-orientation case L_o = L_i; δ = 60° gives L_o = 2 L_i, where the outer leaves become full circles.
- **Six distinct circles.** Although the figure has nine arcs, they lie on only six distinct circles: each inner arc shares its circle with a shared arc (E–O–B with D–O–E, B–O–C with A–O–B, C–O–E with E′–O–C). The six centres form a regular hexagon of radius L_i around O; three centres are the inner tips E, B, C themselves (the outer-arc circles), and every circle passes through O. See `images/all-circles-dotted.png`.
- **Four in the six joined circles.** Counting distinct placements inside the fixed six circles, exactly four Chip's pinwheel double-trefoils can be found: the centre must be O (the figure's six distinct circles must be these six, whose centres form a hexagon around O), the rotation φ modulo 120° must be a multiple of 60° for the centres to coincide, leaving φ = 0° or 60°, times two handednesses. See `images/four-in-six-circles.png`.
- **Any number of leaves.** The same sizes (outer tips √3·R, inner tips R, all arcs radius R, shared arcs semicircles) give an n-leaf pinwheel double-figure for every n, rotating the inner figure so an outer–inner tip pair is 90° apart at O. For n = 4 the inner quatrefoil is aligned with the outer (spacing already 90°); 12 arcs on 8 distinct circles. See `images/pinwheel-double-quatrefoil.png`.
- **Five and six leaves.** n = 5: inner rotated 18°, 15 arcs on 15 distinct circles. n = 6: inner rotated 30°, 18 arcs on only 6 distinct circles — the same six joined circles as the trefoil (flower of life), inner arcs coinciding with the lower parts of the outer arcs. See `images/pinwheel-5-and-6-leaves.png`.
- **Not a trifolium.** Neither trefoil is the rose curve r = a·cos 3θ; both are piecewise-circular-arc trefoils, and the combined figure is a coined construction, not a standard named curve.

## How many in the joined circles? 4, 5 and 6 leaves

![4, 5 and 6 leaves, both handednesses](images/pinwheel-count-4-5-6-leaves.png)

Counting placements inside one fixed set of joined circles: the trefoil
gives 4, but **4 leaves give 2, 5 leaves give 1, and 6 leaves give 2**.
A figure in the fixed circles must use all of them, so its centre is forced
to O, and its rotation must map the circle-centre set onto itself. For
n = 3 the centres form a hexagon with 60° symmetry while the figure repeats
every 120°, giving an extra rotation (0° and 60°) × 2 handednesses = 4.
For n = 4, 5, 6 the centre set's rotational symmetry exactly matches the
leaf spacing, so no extra rotation exists; only handedness remains, and for
n = 5 even the mirror image falls outside the set, because those 15 centres
have no reflection symmetry — the mirror needs a different set of 15
circles. For n = 4 and n = 6 the two handednesses draw the same arcs and
differ only in which arcs are the shared semicircles.

In general, the number of placements in one fixed set of joined circles is
**4 if n ≡ 3 (mod 6), 2 if n is even, and 1 if n is coprime to 6**. The
count factors as (extra rotations) × (handednesses available). The centres
sit at angles offset 30°, −30°, 150° from the outer tips, repeated every
360°/n. When n ≡ 3 (mod 6) the 2n centres form a regular 2n-gon, whose
symmetry is finer than the leaf spacing, giving one extra rotation by half
a spacing; otherwise the centre set's rotational symmetry is exactly
n-fold. The mirror figure fits the same circles exactly when the centre set
has reflection symmetry, precisely when n is even or divisible by 3.
Hence n ≡ 3 (mod 6): 2 × 2 = 4; n even: 1 × 2 = 2; n coprime to 6:
1 × 1 = 1.

## Leaves, circles and balls: the counts

Let n be the number of leaves (each leaf an outer + inner pair).

- **Arcs:** always 3n (n shared + n outer + n inner).
- **Distinct circles:** n if 6 divides n; 2n if exactly one of 2, 3
  divides n; 3n if n is coprime to 6. The three centre rings are offset by
  60°, 120°, 180°, and rings merge exactly when those offsets are multiples
  of the leaf spacing 360°/n.
- **Placements** inside one fixed set of joined circles: 4 if n ≡ 3 (mod 6),
  2 if n is even, 1 if n is coprime to 6.
- **Balls, leaves in a plane:** the sphere centres are exactly the circle
  centres, so balls = circles, with 2n solid leaves. If the leaf axes leave
  the plane the count changes with the symmetry chosen: the octahedral
  version has 6 outer + 6 inner solid leaves on 12 spheres, not 6.

| leaves n | arcs | circles = balls (planar) | placements |
|---|---|---|---|
| 1 | 3 | 3 | 1 |
| 2 | 6 | 4 | 2 |
| 3 | 9 | 6 | 4 |
| 4 | 12 | 8 | 2 |
| 5 | 15 | 15 | 1 |
| 6 | 18 | 6 | 2 |
| 7 | 21 | 21 | 1 |
| 8 | 24 | 16 | 2 |
| 100 | 300 | 200 | 2 |

## Theorem: exactly two on a given trefoil

**Claim.** On a given outer arc-trefoil, there are exactly two Chip's
pinwheel double-trefoils: the inner trefoil rotated 30° clockwise, and its
mirror image rotated 30° counterclockwise.

**Proof.** Fix the outer trefoil, centre O, tip distance L_o. Its leaf arcs
have some radius R, and chord L_o with sagitta R/2 forces L_o = √3·R. The
inner trefoil's arcs have radius equal to its tip distance L_i, and since
all nine arcs share radius R, L_i = R: the inner trefoil's size is forced,
and only its rotation is free. Scale so R = 1; outer tips are at distance
√3 from O, inner tips at distance 1.

Take an outer tip A and the inner tip B paired with it, so A–O–B is a
single arc of a unit circle with O in its interior.

- The segment A–O is a side of an outer leaf: chord √3 on a unit circle,
  subtending 120° at that circle's centre.
- The segment O–B is a side of an inner leaf: chord 1 on a unit circle,
  subtending 60°.
- The segments meet only at O and do not overlap, so the arc A–O–B
  subtends 120° + 60° = 180°: it is a semicircle, and AB is a diameter.
  (By Thales, angle AOB = 90°, which is why the inner trefoil is rotated
  30° relative to the outer.)

The shared circle has radius 1 and passes through A and O with |AO| = √3,
so its centre P is at distance 1 from both A and O. There are exactly two
such points P, mirror images across the line AO. Since AB is a diameter,
B is the antipode of A with respect to P, so each choice of P gives one
possible position for B — two positions in total.

By 120° rotational symmetry the other inner tips are B rotated by 120° and
240°, so each choice determines the whole inner trefoil: one gives the
30° clockwise figure, the other its mirror image. Both occur, so there are
exactly two. ∎

In one line: the shared arc must be a semicircle (120° + 60°), and a unit
circle through A and O can sit on only two sides of the line AO — those
two sides are the two handednesses.

## Theorem: every number of leaves works

![Pinwheel double-figures with 7 and 8 leaves](images/pinwheel-7-and-8-leaves.png)

For every n there is an n-leaf pinwheel double-figure with the same sizes:
outer tips at √3·R, inner tips at R, every arc radius R, shared arcs
semicircles.

*Proof.* Put n outer tips at distance √3·R from O, equally spaced by
360°/n, and n inner tips at distance R, equally spaced and rotated so each
outer tip T has an inner tip S exactly 90° away as seen from O (rotate the
inner set by 90° modulo the spacing). Then |T − S|² = 3R² + R² = 4R², so
TS is a diameter of a radius-R circle, and angle TOS = 90° puts O on that
circle: the arc T–O–S is a semicircle, the shared arc. The outer leaf's
other side is the radius-R arc O–T bulging the opposite way, the inner
leaf's other side the radius-R arc O–S bulging the opposite way; both exist
since the chords √3·R and R are shorter than 2R. Rotation by 360°/n maps
the figure to itself, so all leaves are identical (outer width R, inner
width (2−√3)R). Pairing S at +90° or −90° gives the two handednesses. ∎

The arc centres form three rings of n points, offset 30°, −30° and 150°
from the outer tips; the rings coincide exactly when their offset
differences (60°, 120°, 180°) are multiples of 360°/n. Hence the number of
distinct circles is n if 6 divides n, 2n if exactly one of 2, 3 divides n,
and 3n otherwise (1 leaf → 3, 2 → 4, 3 → 6, 4 → 8, 5 → 15, 6 → 6, 7 → 21, 8 → 16).

![Pinwheel double-figures with 1 and 2 leaves](images/pinwheel-1-and-2-leaves.png)

The smallest cases work too: n = 1 is a single outer leaf with a single
inner leaf at 90° to it (3 arcs, 3 circles), and n = 2 has outer leaves
up/down with inner leaves left/right (6 arcs, 4 circles).

![Pinwheel double-figure with 100 leaves](images/pinwheel-100-leaves.png)

At n = 100 the figure is a woven rosette: 300 arcs on 200 distinct
circles (2n, since 100 is even but not divisible by 3), the full circles
filling a disc of radius 2R. Individual leaves are no longer readable —
spacing 3.6° against an outer leaf width of R — but every arc still has
radius R and every shared arc is still a semicircle.

## The 3D balls version (3 leaves)

![3D solid trefoil, 3 outer and 3 inner leaves](images/pinwheel-3d-3-balls.png)

The trefoil also exists with balls instead of circles. Each leaf becomes a
solid lens: the intersection of two balls of radius R, pointed at O and at
its tip (outer tips √3·R, inner tips R). Arcs become spherical cap
surfaces, and each shared arc T–O–S is still a semicircle of radius R lying
on a shared sphere that caps both an outer and an inner leaf. The 3-leaf
figure uses the same six centres as the 2D joined circles, hence **6
distinct spheres**. An interactive version you can rotate is in
[`pinwheel-3d-3-balls-interactive.html`](pinwheel-3d-3-balls-interactive.html)
(open it in a browser; drag to rotate, flip handedness, toggle the spheres).

## Canonical instance

L_i = 180, L_o = 180√3 ≈ 311.77, all nine arcs of radius 180.
Outer tips E′ = (0, 311.77), D = (270, −155.88), A = (−270, −155.88);
inner tips E = (90, 155.88), B = (90, −155.88), C = (−180, 0).
