# Chip's Pinwheel Double-Trefoil

![The canonical figure](images/canonical-figure.png)

A geometric construction by **Chip**, developed on 2026-12-21 in conversation
with Muse (an AI assistant), and named by Chip on the same day. The name is
coined, not an established mathematical term; no prior use of the name or
published definition of this construction was found at the time of writing.
References to earlier appearances are very welcome — please open an issue.

## Background: reinventing the wheel

This started while I was waiting for a meeting to begin. I hand-drew a
shape and started wondering whether such a thing already existed, so I
defined the requirements precisely and asked Muse to draw it. Muse drew it,
refined the shape with me step by step, and searched for any existing
documentation of this type of shape — but found none. So I gave the finding
a name, Chip's pinwheel double-trefoil, and published it here in the hope of
discovering whether the same research has been done before. If you know of
earlier work on this construction, please open an issue; I would genuinely
like to know.

## The construction

Take an outer trefoil made of circular arcs, with its three tips at distance
√3 from the centre O. Inside it, place a second, smaller trefoil with tips at
distance 1 from O, rotated 30° relative to the outer one. Then a neat thing
happens:

- each inner leaf side OB lies on the same circle as the outer arc AB — the
  arc A–O–B is a single circular arc;
- **all nine arcs of the whole figure have exactly the same radius, 1**;
- the figure is chiral: on a given outer trefoil there are exactly two such
  figures, mirror images of each other.

![The two handednesses](images/two-handednesses.png)

## Why all nine arcs have radius 1

- **Inner arcs** (e.g. E–O–B): the two inner tips are at distance 1 from O
  and 120° apart, so the circle through E, O, B has radius 1.
- **Shared arcs** (e.g. A–O–B): A is at distance √3 from O, B at distance 1,
  and they are 90° apart as seen from O, so the circle through A, O, B also
  has radius 1. Hence OB is genuinely part of the single arc AB.
- **Outer arcs** (O to an outer tip, bulging opposite the shared segment):
  chord √3 with sagitta 1/2 gives radius ((√3/2)² + (1/2)²) / (2·1/2) = 1.

The figure has 120° rotational symmetry about O and no mirror symmetry.

## All the circles

![All circles in dotted lines, each radius 180](images/all-circles-dotted.png)

Drawing the full circle behind every arc (dotted) shows there are only
**six distinct circles**, not nine: the three inner arcs lie on the same
circles as the three shared arcs. The six centres sit on a regular hexagon
around O — three of them are exactly the inner tips E, B, C — and every
circle passes through O, so each dashed spoke from a centre to O is a
radius, r = 180 in the canonical figure.

## Four in the six joined circles

![The four pinwheel double-trefoils in the six joined circles](images/four-in-six-circles.png)

Counting distinct placements inside the fixed six circles, there are
exactly **four** Chip's pinwheel double-trefoils. The centre is forced:
the figure uses six distinct circles, so drawn from these circles it must
use all of them, and their centres form a hexagon centred at O. The figure
is then determined by its handedness (clockwise or counterclockwise) and a
rotation φ modulo 120°; its circle-centres at angles φ, φ+60°, … must
coincide with the hexagon's centres at multiples of 60°, so φ = 0° or 60°.
Hence 2 handednesses × 2 rotations = 4: two on one outer trefoil, and the
same pair rotated 60° on the other outer trefoil the circles contain.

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

## Exactly two on a given trefoil

On a given outer trefoil there are exactly two Chip's pinwheel
double-trefoils, mirror images of each other. Sketch: the inner size is
forced (tip distance = arc radius = outer tip distance / √3). A shared arc
A–O–B joins an outer leaf side (chord √3, subtending 120° on the unit
shared circle) to an inner leaf side (chord 1, subtending 60°), so it is a
semicircle and AB is a diameter. The shared circle's centre is at distance
1 from both A and O — exactly two such points, mirror images across line
AO — and B is the antipode of A, giving exactly two possible inner
trefoils. Full proof in [`DEFINITION.md`](DEFINITION.md).

## The general family

Let δ be the angle at O between a paired outer tip and inner tip. Shared
arcs exist whenever the outer/inner tip-distance ratio is

    L_outer / L_inner = 2 · cos(δ − 60°)

The canonical figure above is δ = 90° (ratio √3). At δ = 60° the ratio is 2
and the outer leaves become full circles; at δ = 120° the ratio is 1 and the
two trefoils coincide — which is why two *distinct* same-orientation
trefoils can never share an arc this way.

## Files

- [`DEFINITION.md`](DEFINITION.md) — the full formal definition, coordinates,
  and properties.
- [`index.html`](index.html) — interactive version: drag δ, flip the
  handedness, toggle labels.
- [`generate.py`](generate.py) — regenerates the SVG figures in `images/`
  (pure Python 3, no dependencies).
- `images/` — the canonical figure and the two handednesses, PNG and SVG.

## The four-leaf version, and any number of leaves

![Four-leaf pinwheel double-quatrefoil](images/pinwheel-double-quatrefoil.png)

The construction is not special to three leaves. Keep the same sizes —
outer tips at √3·R, inner tips at R, every arc radius R, each shared arc a
semicircle — and it works for any number of leaves n, provided the inner
figure is rotated so that some outer–inner tip pair is exactly 90° apart
as seen from O (the semicircle condition). For n = 3 that rotation is 30°;
for n = 4 the leaf spacing is already 90°, so the inner quatrefoil points
the same way as the outer one and each outer tip pairs with a neighbouring
inner tip. The four-leaf figure has 12 arcs (4 shared + 4 outer + 4 inner)
on 8 distinct circles.

![Pinwheel double-figures with 5 and 6 leaves](images/pinwheel-5-and-6-leaves.png)

For n = 5 the inner figure is rotated 18° and the 15 arcs lie on 15
distinct circles. For n = 6 the inner figure is rotated 30° and the 18 arcs
collapse onto just 6 distinct circles — the same six joined circles as the
trefoil, the flower-of-life pattern, with the inner arcs coinciding with
the lower parts of the outer arcs. Circle counts so far: 3 leaves → 6,
4 → 8, 5 → 15, 6 → 6.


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

## Licence

Text and images: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Code: MIT.
