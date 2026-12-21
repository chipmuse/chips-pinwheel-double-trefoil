# Chip's Pinwheel Double-Trefoil

![The canonical figure](images/canonical-figure.png)

A geometric construction by **Chip**, developed on 2026-12-21 in conversation
with Muse (an AI assistant), and named by Chip on the same day. The name is
coined, not an established mathematical term; no prior use of the name or
published definition of this construction was found at the time of writing.
References to earlier appearances are very welcome — please open an issue.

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

## Licence

Text and images: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Code: MIT.
