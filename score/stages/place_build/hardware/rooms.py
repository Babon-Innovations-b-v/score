"""A flat's furnishings built as products (2099's prologue, 2026-11-29: the flat's stove counter, folded quilt, oil can
and the neighbours' phones each failed TRELLIS.2 twice: a four-burner oven for a plain counter, a quilt's top torn
into flaps, a can and a phone leaning in their frames as their close-ups lean), from the hardware vocabulary
(`hardware`: plates, blocks, turned pieces, bent bars), each part a closed solid under its own name for its library
surface.

    counter(size)       an enamel steel counter cabinet facing +z: a plinth set back under it, its body, a door
                        panel standing proud on its front, a worktop slab overhanging all round (the hob is laid on it)
    folded_quilt(size, layers, squares)  a quilt folded in `layers`: puffed layers stacked, each one's folded
                        front edge a roll along x, the top layer quilted into `squares` (across, back) puffed squares
    oil_can(size)       a milk-churn shaped tin standing up y: a base band, the body, a shoulder, the neck and its
                        rolled rim round an open mouth, two lugs on the neck and a wire bail hanging down its front
    phone(size)         a slab phone facing +z: a rounded body, its screen glass, the earpiece slot over it, two
                        side keys

`size` is the row's (wide, deep, tall); each kind is drawn at its close-up's proportions and held to the row's box
(structures.filled), as every hardware product is laid.
"""
import numpy as np
import trimesh

from score.stages.place_build import hardware as kit
from score.stages.place_build.hardware import structures


def counter(size):
    """An enamel steel counter cabinet: a plinth set back 4 cm under its body, the body, a door panel proud of the
    front between the plinth and the worktop, a worktop slab 4% of the height thick overhanging 1.5 cm all round."""
    wide, deep, tall = size
    plinth, top, lip, setback = tall * 0.09, tall * 0.045, 0.015, 0.04
    body_high = tall - plinth - top
    body = kit.block(wide - 2 * lip, body_high, deep - 2 * lip, (0, plinth + body_high / 2, 0))
    base = kit.block(wide - 2 * lip - 2 * setback, plinth, deep - 2 * lip - setback,
                     (0, plinth / 2, -setback / 2))
    worktop = structures.turned_up(kit.plate(wide, deep, top, radius=0.006, bevel=top * 0.15))
    worktop.apply_translation([0, tall - top, 0])
    door_high = body_high * 0.86
    door = kit.plate(wide - 2 * lip - 0.03, door_high, 0.012, radius=0.004, bevel=0.003,
                     back=deep / 2 - lip - 0.001)
    door.apply_translation([0, plinth + 0.012 + door_high / 2, 0])
    return structures.filled({"body": body, "plinth": base, "top": worktop, "door": door}, size)


def pillow(wide, deep, thick, puff, low):
    """A puffed slab `wide` (x) x `deep` (z), `thick` up from y `low`: its faces swell `puff` past its edges, its
    corners rounded; one convex solid."""
    rings = []
    for share, inset in ((0.0, puff), (0.3, 0.0), (0.7, 0.0), (1.0, puff)):
        outline = kit.rounded_rect(wide - 2 * inset, deep - 2 * inset, min(wide, deep) * 0.12)
        rings.append(np.column_stack([outline[:, 0], np.full(len(outline), low + thick * share), outline[:, 1]]))
    return structures.hull(np.vstack(rings))


def folded_quilt(size, layers=3, squares=(3, 2)):
    """A quilt folded in `layers` (its close-up's): puffed layers stacked, each layer's folded front edge a roll
    along x half its thickness round, so the front shows the stacked folds and a crease between each two; the top
    layer quilted into a grid of `squares` puffed squares meeting in deep creases."""
    wide, deep, tall = size
    thick = tall / layers
    radius = thick / 2
    body = deep - radius
    found = []
    for layer in range(layers):
        low = thick * layer
        if layer < layers - 1:
            found.append(pillow(wide, body, thick * 0.97, thick * 0.2, low))
        roll = trimesh.creation.cylinder(radius * 0.97, wide - thick * 0.2, sections=24)
        roll.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
        roll.apply_translation([0, low + radius, deep / 2 - radius])
        found.append(roll)
    across, back = squares
    cell_x, cell_z = wide / across, body / back
    for column in range(across):
        for row in range(back):
            square = pillow(cell_x, cell_z, thick, thick * 0.32, thick * (layers - 1))
            square.apply_translation([-wide / 2 + cell_x * (column + 0.5), 0,
                                      -deep / 2 + cell_z * (row + 0.5)])
            found.append(square)
    return structures.filled({"cloth": trimesh.util.concatenate(found)}, size)


def oil_can(size):
    """A milk-churn shaped tin standing up y (the flat's, its close-up's proportions): a base band, the body, a
    sloping shoulder, the neck and a rolled rim round an open mouth 0.12 of its height deep; two round lugs on the
    neck's sides carrying a wire bail that hangs down its front."""
    wide, deep, tall = size
    radius = min(wide, deep) / 2
    profile = [(0.0, 0.0), (radius, 0.0), (radius, tall * 0.07), (radius * 0.93, tall * 0.08),
               (radius * 0.93, tall * 0.6), (radius * 0.64, tall * 0.76), (radius * 0.62, tall * 0.95),
               (radius * 0.7, tall * 0.965), (radius * 0.7, tall), (radius * 0.58, tall), (radius * 0.57, tall * 0.88),
               (0.0, tall * 0.88)]
    tin = kit.turned(profile, axis="y", sections=32)
    lug_y = tall * 0.86
    lugs = [kit.turned([(0.0, 0.0), (radius * 0.16, 0.0), (radius * 0.16, radius * 0.1), (0.0, radius * 0.1)],
                       at=(side * radius * 0.6, lug_y, 0), axis=(side, 0, 0), sections=16) for side in (-1, 1)]
    wire, hang = radius * 0.035, tall * 0.5
    front = radius * 0.93 + wire * 1.6
    path = [(radius * 0.69, lug_y, 0.0)]
    path += [(radius * 0.69 + radius * 0.1 * np.sin(np.pi * step / 6), lug_y - (lug_y - hang) * step / 6,
              front * step / 6) for step in range(1, 7)]
    path += [(-x, y, z) for x, y, z in reversed(path)]
    bail = kit.bent(path, wire, sides=10)
    return structures.filled({"tin": tin, "lug": trimesh.util.concatenate(lugs), "handle": bail}, size)


def phone(size):
    """A slab phone facing +z (the neighbours' lit phones): a rounded body with softened front edges, its screen
    glass standing just proud of the front, a slot earpiece over the screen and two keys on its right side."""
    wide, deep, tall = size
    body = kit.plate(wide, tall, deep * 0.92, radius=wide * 0.13, bevel=deep * 0.2, back=-deep / 2)
    body.apply_translation([0, tall / 2, 0])
    screen = kit.plate(wide * 0.86, tall * 0.78, deep * 0.1, radius=wide * 0.02, back=deep * 0.4)
    screen.apply_translation([0, tall * 0.49, 0])
    speaker = kit.plate(wide * 0.22, tall * 0.012, deep * 0.1, radius=tall * 0.005, back=deep * 0.4)
    speaker.apply_translation([0, tall * 0.93, 0])
    keys = [kit.block(deep * 0.3, tall * length, deep * 0.4, (wide / 2 + deep * 0.1, tall * height, 0))
            for height, length in ((0.72, 0.1), (0.58, 0.06))]
    return structures.filled({"body": body, "screen": screen, "speaker": speaker,
                              "button": trimesh.util.concatenate(keys)}, size)


KINDS = {"counter": counter, "folded_quilt": folded_quilt, "oil_can": oil_can, "phone": phone}
