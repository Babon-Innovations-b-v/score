"""The photograph's incident meter (render.py, #223): what a light meter held at the person reads under a library sky,
and the exposure and white balance a photographer sets from it. numpy only, so it is the same inside Blender and in
the test.

    found = metered(radiance, turn)        # {front, ground}: irradiance (linear RGB) on a card facing the camera
                                           # and on the level ground, from an equirectangular panorama
    found = metered(radiance, turn, fill, canopy)  # under the trees' canopy (`canopied`) with a reflector before
                                           # the face: its radiance (`fill`), the front card lit by it too, and
                                           # the light before it (`ambient`)
    exposure_of(found), balance_of(found)  # stops that make an 18% grey card read 18%; the gains that make it neutral

The panorama is in Cycles' equirectangular layout (u = 1/2 - atan2(y, x) / 2 pi, v up from the nadir, the bottom
row first), looked up through a Mapping node turned `turn` degrees about z: a world direction d is looked up at R d, so
a pixel's direction t lights the world from R^-1 t. Measured 2026-11-26 under the park's sky turned -45, 90 and 180
degrees: a white card facing the camera read the meter's front irradiance over pi within 1% each time. The canopy is a
gain by elevation alone (a turn about z leaves it as it is), so it is laid on the panorama's rows before the turn;
the reflector (`fill_seen`) is a disc before and under the face giving back `albedo` of the light on it, `warmth` of
that in the colour the face took from the reflector's way under the open sky (the park's leaf ground and its horizon),
as a striped gold and white reflector does outdoors, the rest in the sky's own.
"""
import math

import numpy as np

GREY_CARD = 0.18
LUMA = np.array([0.2126, 0.7152, 0.0722])  # Rec. 709 luminance of Blender's linear scene colour
CARDS = {"front": (0.0, -1.0, 0.0), "ground": (0.0, 0.0, 1.0)}  # the camera looks along +y; z is up


def directions(width, height):
    """Each panorama pixel's direction (before the turn) and its solid angle."""
    longitude = ((np.arange(width) + 0.5) / width - 0.5) * 2.0 * math.pi
    latitude = ((np.arange(height) + 0.5) / height - 0.5) * math.pi
    lon, lat = np.meshgrid(longitude, latitude)
    way = np.stack([np.cos(lon) * np.cos(lat), -np.sin(lon) * np.cos(lat), np.sin(lat)], axis=-1)
    solid = np.cos(lat) * (2.0 * math.pi / width) * (math.pi / height)
    return way, solid


def turned(degrees):
    """The Mapping node's turn of `degrees` about z as a matrix (a world direction d is looked up at this times d)."""
    angle = math.radians(degrees)
    return np.array([[math.cos(angle), -math.sin(angle), 0.0], [math.sin(angle), math.cos(angle), 0.0],
                     [0.0, 0.0, 1.0]])


def irradiance(radiance, turn, normal):
    """The irradiance (linear RGB) on a card facing `normal` (world, z up) from the panorama `radiance` (rows bottom
    first, RGB) turned `turn` degrees."""
    height, width = radiance.shape[:2]
    way, solid = directions(width, height)
    world = way @ turned(turn)  # as rows: t R is R^-1 t, the world direction a pixel is seen in
    weight = np.clip(world @ np.asarray(normal, np.float64), 0.0, None) * solid
    return (radiance[..., :3].astype(np.float64) * weight[..., None]).sum(axis=(0, 1))


def metered(radiance, turn, fill=None, canopy=None):
    """{card: irradiance (linear RGB)} on each of CARDS from the panorama `radiance` turned `turn` degrees, under
    `canopy` when given (`canopied`); with a `fill` (a reflector before the face, `fill_normal`), also its radiance
    (`fill_radiance`), the front card's light before it (`ambient`) and the front card lit by it too."""
    lit = radiance if canopy is None else canopied(radiance, canopy)
    found = {name: irradiance(lit, turn, normal) for name, normal in CARDS.items()}
    if fill:
        found["fill"] = fill_radiance(radiance, lit, turn, fill)
        found["ambient"] = found["front"]
        found["front"] = found["front"] + found["fill"] * fill_seen(fill, CARDS["front"])
    return found


def fill_radiance(radiance, lit, turn, fill):
    """The reflector's radiance (linear RGB): `albedo` of the light on it from `lit` (the sky as it lights the
    person), `warmth` of that in the colour of the open sky `radiance`'s light on a card at the face facing the
    reflector, the rest in its own."""
    own = fill["albedo"] * irradiance(lit, turn, fill_normal(fill)) / math.pi
    way = irradiance(radiance, turn, -fill_normal(fill))
    tinted = float(own @ LUMA) * way / float(way @ LUMA)
    return (1.0 - fill["warmth"]) * own + fill["warmth"] * tinted


def fill_centre(fill):
    """The reflector's middle from the face (m, world; the camera looks along +y): `ahead` towards the camera and
    `below` under the face."""
    return np.array([0.0, -fill["ahead"], -fill["below"]])


def fill_normal(fill):
    """The reflector's face: turned to the face."""
    centre = fill_centre(fill)
    return -centre / np.linalg.norm(centre)


def fill_seen(fill, normal, rings=48, spokes=96):
    """The reflector's form factor seen by a card at the face facing `normal`: the irradiance there over the
    reflector's radiance (its disc of `radius` summed on equal-area rings, front side lit only)."""
    centre, facing = fill_centre(fill), fill_normal(fill)
    across = np.cross(facing, [1.0, 0.0, 0.0])
    across /= np.linalg.norm(across)
    up = np.cross(facing, across)
    radius = fill["radius"] * np.sqrt((np.arange(rings) + 0.5) / rings)
    angle = 2.0 * math.pi * (np.arange(spokes) + 0.5) / spokes
    ring, spoke = np.meshgrid(radius, angle)
    points = centre + (ring * np.cos(spoke)).reshape(-1, 1) * across + (ring * np.sin(spoke)).reshape(-1, 1) * up
    distance = np.linalg.norm(points, axis=1)
    way = points / distance[:, None]
    area = math.pi * fill["radius"] ** 2 / (rings * spokes)
    seen = np.clip(way @ np.asarray(normal, np.float64), 0.0, None) * np.clip(-(way @ facing), 0.0, None)
    return float((seen * area / distance ** 2).sum())


def canopy_gain(height, canopy):
    """The canopy's gain on sky light arriving from a direction of height `height` (its z, the sine of its elevation):
    1 below `canopy["from_degrees"]`, falling linearly in the height to `canopy["gain"]` at `canopy["to_degrees"]`
    and above (render.py's world draws the same ramp with a clamped Map Range on the direction's z)."""
    low, high = (math.sin(math.radians(canopy[key])) for key in ("from_degrees", "to_degrees"))
    return np.interp(height, [low, high], [1.0, canopy["gain"]])


def canopied(radiance, canopy):
    """The panorama `radiance` (rows bottom first) as it lights a person under `canopy` (`canopy_gain`)."""
    height, width = radiance.shape[:2]
    way, _ = directions(width, height)
    return radiance * canopy_gain(way[..., 2], canopy)[..., None]


def exposure_of(found):
    """Stops that make an 18% grey card at the person read 18% (the incident meter's exposure)."""
    card = GREY_CARD * float(found["front"] @ LUMA) / math.pi
    return math.log2(GREY_CARD / card)


def balance_of(found):
    """Each channel's gain that makes the card at the person neutral (the grey card's white balance) in the light
    before the reflector (`ambient` when metered with one: a gold reflector's warmth is kept, not balanced away)."""
    front = found.get("ambient", found["front"])
    return float(front @ LUMA) / front
