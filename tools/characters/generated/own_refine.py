"""The person's own body refined against their own TRELLIS.2 model (#223 body43): own_body.py's read of the picture
(SAM 3D Body's MHR identity laid on SOMA-X, its posture inverted onto SOMA's joints) is fitted, by gradient through
SOMA-X itself (PyTorch on the processor), to the full-person TRELLIS.2 model made from the same picture, stood beside
it. A front picture cannot show how far the neck and head lean (the made pictures look down on the person, and the
read leant the neck 26 to 31 degrees, the head 8 to 9 cm in front of the chest); the model, which stands upright,
shows it from the side.

What is fitted: the MHR identity (its 45 shape numbers and 6 bone-length numbers: bust, girths and shoulder width are
the shape's; its 68 part scales stay the read's: free, they scaled the head and turned the face 30 degrees down), the trunk's, neck's, head's, shoulders', arms' and legs' turns over the read's
posture (`FREED`; the legs keep the read's), the body's place and the model's size, turn about the up axis and place across the floor (its
size from the picture's box was the read's posture's: a body read bent and leant is shorter than it stands, and the
face held to the model's bent the knees to fit). What it is
fitted to (`loss`):

- the model's skin and close-fitting garments pull the body onto them less their ease (`KINDS`' weights), both ways
  for skin and tight cloth (the model's face pulls SOMA's head onto it, so the head's lean is the model's); hair, a
  hood, collars, a puffer, a coat and sleeves pull nothing and only bound the body from outside (`bounding`);
- the model's face's profile (its nose's tip, and its forehead's and mouth's depth over and under it,
  `model_face`) holds SOMA's (`profile_points`): nearest-point pulls alone slid the face along itself, nose to lip,
  and turned it 14 degrees down;
- the picture's keypoints (SAM 3D Body's 2D keypoints of the person, MHR70's body points) hold where the body
  stands in the picture (`keypoint_attached`): the body may move toward or away from the camera, which the picture
  cannot see, never across it;
- the network's read is the anchor: each identity number and each turn is held to the read's by a prior, and every
  body point the model's skin or a close garment does not pull keeps the read's place about its strongest joint at
  rest (`anchored`, `anchor_weights`): under a puffer, a coat, wide jeans or hair the model's surface says only how
  far out the body may reach, and SAM 3D Body's read already estimates the body under the clothes. MHR's shape
  numbers are global, so with only the weak prior a few hundred points a few mm past an outer bound (her hair on the
  nape, her sneakers round the foot) drew the whole body in: a's waist from the read's 74 cm to 54, her upper arm 30
  to 24, her neck 42 to 32, under MHR's 5th centile for her skeleton (#223 body44).

The height stays the asked one (the body is scaled to `height` at every step). Correspondences are found again each
round (`ROUNDS`), each round minimised by L-BFGS. Returns the refined identity, posture and the model's placement
(`model_matrix`: the raw model's points to the body's stood frame), which body.py uses as it stands."""
import json
import pathlib

import numpy as np
from scipy.spatial import cKDTree

# Each label's fit: (its kind, the fabric's ease under its surface in m, its pull's weight). Skin pulls fully; a
# garment lying on the body pulls to its ease with a weight by how close it lies; a garment standing off the body (a
# puffer, a coat, an overshirt, their sleeves and collars, a hood, a scarf), hair and the beard pull nothing: they
# only bound the body from outside (#223 body43: a puffer's or coat's shape says nothing of the bust or shoulders
# under it). The hands pull nothing (their pose is the clips').
KINDS = {"head and neck": ("skin", 0.002, 1.0), "hands": ("none", 0.0, 0.0), "hair": ("none", 0.0, 0.0),
         "beard": ("none", 0.0, 0.0), "hoodie": ("tight", 0.012, 0.5), "hood": ("loose", 0.03, 0.0),
         "jacket body": ("loose", 0.03, 0.0), "left sleeve": ("loose", 0.025, 0.0),
         "right sleeve": ("loose", 0.025, 0.0), "trousers": ("loose", 0.015, 0.3), "shoes": ("shoe", 0.006, 0.0),
         # the women's (2026-12-01): a down puffer stands well off the body, a roll-neck lies on it, a tee's folds
         # (tight, they grew lumps over the collarbones) only near it, jeans closer than cargo trousers; a coat's
         # collar, a puffer's collar and a scarf say nothing of the neck under them
         "puffer collar": ("loose", 0.04, 0.0), "puffer body": ("loose", 0.05, 0.0), "tee": ("loose", 0.01, 0.3),
         "jeans": ("loose", 0.01, 0.4), "coat collar and lapels": ("loose", 0.03, 0.0),
         "coat body": ("loose", 0.03, 0.0), "scarf": ("loose", 0.03, 0.0), "roll-neck": ("tight", 0.006, 0.5)}
# A label KINDS does not name is refused: read as nothing, a woman's puffer, tee and jeans pulled and bounded nothing
# and the fit came back as SOMA's mean body (2026-12-01).
HAIR_LABELS = ("hair", "beard")
BOTH_WAYS = ("skin", "tight")  # kinds whose surface also pulls the body's nearest point onto it
LEAST_CLEAR = 0.004  # a body point at least this far inside any garment
NORMAL_AGREE = 0.3  # a match counts only where the body's and the model's normals agree this much
MATCH_REACH = 0.08
NORMAL_NEIGHBOURS = 32  # a model point's normal is the mean of this many nearest (some 1.5 cm round): TRELLIS.2's
# surfaces are rough at the millimetre, and a bound read off one face's normal 3 cm away pointed anywhere (a's head
# stood 1 to 3 cm "outside" her bob, read off its fibres' faces turned up, #223 body43)
SAMPLES = 200000  # points spread on the model's surface
# The legs pull nothing and keep the read's turns: the clips play the legs from their own keys (only the trunk, neck
# and head are laid on the rest, body.clips_on_rest), and the model's stance is not the picture's (a's model sets her
# left foot 10 cm behind the read's; fitted, her left knee bent 12 to 19 degrees to stand out of her wide jeans). They
# are still bounded, the feet too (a sole stands on the shoe's): the body's place under the model is theirs.
UNPULLED = ("Hand", "Root", "Leg", "Shin", "Foot", "ToeBase", "ToeEnd")  # points of these (a hand's fingers too)
# pull nothing
UNBOUNDED = ("Hand", "ToeBase", "ToeEnd", "Root")  # nor are these bounded: never the fingers (bounded by a sleeve's
# cuff, they turned the arm) nor the toes (a's sneaker's toe turns out from her foot's: 500 toe points 3.7 cm out of it
# outweighed every other bound and bent her knee)
HEAD_JOINTS = ("Head", "Jaw", "Eye")  # the face's profile is read on their points
# joints turned over the read's posture (the Hips' turn is the whole body's; the legs keep the read's, below)
FREED = ("Hips", "Spine1", "Spine2", "Chest", "Neck1", "Neck2", "Head", "LeftShoulder", "RightShoulder", "LeftArm",
         "RightArm", "LeftForeArm", "RightForeArm")
BONE_JOINTS = FREED + ("HeadEnd", "LeftHand", "RightHand", "LeftToeBase", "RightToeBase")  # the model's inside
KEYPOINTS = tuple(range(21))  # MHR70's body points: nose, eyes, ears, shoulders, elbows, hips, knees, ankles, feet
CAMERA_TO_UP = np.array([1.0, -1.0, -1.0])  # SAM 3D Body's camera (y down, z away) to the body's frame (y up, z front)
# the terms are sums over points of squared metres, each point's by its kind's weight; the anchor's priors are in the
# same units, so a prior's weight says how many points a centimetre off one unit of its number is worth (1e-4 a point)
BOTH_WAYS_WEIGHT = 1.0
BOUND_WEIGHT = 4.0
KEYPOINT_WEIGHT = 10.0  # a keypoint a centimetre off the picture weighs as 10 body points a centimetre off: the
# model is the reference, the picture the second term (at 100, where the model's legs stand otherwise than the read's
# in the picture, a's left shin bent 12 degrees to stand 5 cm out of her jeans)
SHAPE_PRIOR = 1e-3  # per squared shape number (in standard deviations): one is worth 10 points a centimetre off
SCALE_PRIOR = 0.3  # per squared bone-length number (some tenths each)
TURN_PRIOR = 0.3  # per squared radian of a joint's turn: ten degrees is worth 90 points a centimetre off
PLACE_PRIOR = 0.01  # per squared metre of the body's move and squared radian of the model's turn
FACE_WEIGHT = 100.0  # the face's three profile points (`face_profile`), each as a keypoint
FACE_LEVELS = (0.04, -0.03)  # m over the nose's tip: the forehead's and the mouth's depth set the face's pitch
FACE_BAND = 0.01  # m either side of the nose's tip across, and half a level's height (0.4 of it)
NOSE_TIP = json.loads((pathlib.Path(__file__).resolve().parents[3] / "data/people/head/soma.json").read_text())[
    "landmarks"]["nose_tip"]  # SOMA's own (data/people/head/soma.json), on its mid points
ANCHOR_WEIGHT = 1.0  # per unpulled body point, per squared metre off the read's place about its strongest joint at
# rest: as a pulled point weighs (a skin point 1), so the read holds where the model's skin does not show
ROUNDS = 10
STEPS = 60


def kinds_of(labels, names):
    """Each label value's (kind, ease, weight) by KINDS (value 0, unlabelled, is nothing); a label KINDS does not
    name is refused."""
    unknown = sorted({str(name) for name in names} - set(KINDS))
    if unknown:
        raise SystemExit(f"labels own_refine.KINDS does not name: {unknown}")
    table = [("none", 0.0, 0.0)] + [KINDS[str(name)] for name in names]
    return [table[value] for value in range(int(labels.max()) + 1)]


def bones(world, names, parents, joints=BONE_JOINTS):
    """The body's bones as segments (starts, ends): each of `joints` from its parent."""
    starts, ends = [], []
    for name in joints:
        number = names.index(name)
        if parents[number] >= 0:
            starts.append(world[parents[number], :3, 3])
            ends.append(world[number, :3, 3])
    return np.array(starts), np.array(ends)


def outward(points, normals, starts, ends):
    """`normals` turned to face away from the nearest bone (a generated model is a two-sided sheet wound either way:
    the way out is away from the skeleton inside it, over the head's top and the shoulders too)."""
    along = ends - starts
    share = np.clip(np.einsum("pbk,bk->pb", points[:, None] - starts[None], along)
                    / np.maximum((along ** 2).sum(1), 1e-12)[None], 0.0, 1.0)
    nearest = starts[None] + share[..., None] * along[None]
    gaps = points[:, None] - nearest
    closest = np.argmin((gaps ** 2).sum(2), axis=1)
    away = gaps[np.arange(len(points)), closest]
    return np.where((np.einsum("ij,ij->i", normals, away) < 0)[:, None], -normals, normals)


def smoothed(tree, normals, count=NORMAL_NEIGHBOURS):
    """Each normal the mean of its `count` nearest points' (`tree`'s), unit length."""
    _, nearest = tree.query(tree.data, k=count)
    mean = normals[nearest].mean(1)
    return mean / np.maximum(np.linalg.norm(mean, axis=1, keepdims=True), 1e-12)


class Model:
    """The full-person model's surface where it pulls or bounds, in its own stood frame: points spread on its faces,
    each with its face's normal (turned away from the body's bones), its kind, ease and weight."""

    def __init__(self, points, faces, labels, names, starts, ends, count=SAMPLES, seed=0):
        import trimesh
        mesh = trimesh.Trimesh(points, faces, process=False)
        samples, picked = trimesh.sample.sample_surface_even(mesh, count, seed=seed)
        kinds = kinds_of(labels, names)
        label = labels[picked]
        self.points = np.asarray(samples, float)
        self.tree = cKDTree(self.points)
        self.normals = smoothed(self.tree, outward(self.points, np.asarray(mesh.face_normals, float)[picked],
                                                   starts, ends))
        self.label = label
        self.kind = np.array([kinds[value][0] for value in label])
        self.ease = np.array([kinds[value][1] for value in label])
        self.weight = np.array([kinds[value][2] for value in label])
        hair = [number + 1 for number, name in enumerate(names) if str(name) in HAIR_LABELS]
        self.bounds = np.isin(self.kind, ("tight", "loose", "shoe")) | np.isin(label, hair)
        self.pulling = np.flatnonzero(self.weight > 0)
        self.pulling_tree = cKDTree(self.points[self.pulling])
        self.face = model_face(self)


def pulls(model, points, normals, pulling):
    """Body to model: (body point, model point) pairs where the body point's nearest pulling model point (its weight
    over 0) lies within MATCH_REACH, the normals agreeing, and their weights. The nearest pulling one, never the
    nearest of all: a's tee shows between her open puffer's fronts, and her chest, 5 cm behind it, lay nearer the
    fronts' turned-in edges, so nothing pulled her bust (#223 body43)."""
    distance, nearest = model.pulling_tree.query(points)
    nearest = model.pulling[nearest]
    agree = np.einsum("ij,ij->i", normals, model.normals[nearest]) > NORMAL_AGREE
    weight = model.weight[nearest] * (pulling & agree & (distance < MATCH_REACH))
    chosen = np.flatnonzero(weight > 0)
    return chosen, nearest[chosen], weight[chosen]


def pulls_back(model, points, normals, pulling):
    """Model to body: each skin or tight model point (BOTH_WAYS) paired with its nearest pulling body point (within
    MATCH_REACH, the normals agreeing), and their weights."""
    sources = np.flatnonzero(np.isin(model.kind, BOTH_WAYS) & (model.weight > 0))
    candidates = np.flatnonzero(pulling)
    distance, nearest = cKDTree(points[candidates]).query(model.points[sources])
    body = candidates[nearest]
    agree = np.einsum("ij,ij->i", normals[body], model.normals[sources]) > NORMAL_AGREE
    kept = agree & (distance < MATCH_REACH)
    return body[kept], sources[kept], model.weight[sources[kept]]


def bounding(model, points, normals, bounded):
    """The body points whose nearest model point bounds them (a garment, a shoe or hair) and faces as they do (the
    normals agreeing: an ankle beside a sneaker's opening, whose nearest point is the shoe's collar facing up, is not
    under the shoe), and that model point."""
    _, nearest = model.tree.query(points)
    agree = np.einsum("ij,ij->i", normals, model.normals[nearest]) > NORMAL_AGREE
    chosen = np.flatnonzero(model.bounds[nearest] & bounded & agree)
    return chosen, nearest[chosen]


def profile_points(points, nose, among):
    """The points of `among` (indices into `points`) at the forehead's and the mouth's level (FACE_LEVELS over the
    nose's tip `nose`), each the most forward within FACE_BAND across of the tip's; -1 where none lies there."""
    found = []
    for level in FACE_LEVELS:
        near = among[(np.abs(points[among, 0] - nose[0]) < FACE_BAND)
                     & (np.abs(points[among, 1] - nose[1] - level) < 0.4 * FACE_BAND)]
        found.append(int(near[np.argmax(points[near, 2])]) if len(near) else -1)
    return found


def model_face(model):
    """The model's nose's tip (its skin's most forward point within FACE_BAND of the head's middle across, over its
    shoulders) and its profile points (`profile_points`), as model point numbers; none for a model with no skin."""
    skin = np.flatnonzero(model.kind == "skin")
    if not len(skin):
        return []
    head = skin[model.points[skin, 1] > model.points[skin, 1].max() - 0.2]
    middle = np.median(model.points[head, 0])
    column = head[np.abs(model.points[head, 0] - middle) < FACE_BAND]
    nose = int(column[np.argmax(model.points[column, 2])])
    return [nose] + profile_points(model.points, model.points[nose], skin)


def keypoint_attached(keypoints, world, joints):
    """Each keypoint (in the body's frame) carried by its nearest of `joints`' frames: (joint numbers, its place in
    that joint's frame)."""
    places = world[joints, :3, 3]
    nearest = np.array(joints)[np.argmin(((keypoints[:, None] - places[None]) ** 2).sum(2), axis=1)]
    local = np.einsum("pba,pb->pa", world[nearest, :3, :3], keypoints - world[nearest, :3, 3])
    return nearest, local


def projected(points, camera_t, focal):
    """Points in the body's frame (y up) seen by the read's camera: pixels (about its middle)."""
    seen = points * CAMERA_TO_UP + camera_t
    return focal * seen[..., :2] / seen[..., 2:3]


def affine_of(source, target):
    """The 4x4 affine taking `source` points onto `target` (least squares)."""
    solved = np.linalg.lstsq(np.c_[source, np.ones(len(source))], target, rcond=None)[0]
    matrix = np.eye(4)
    matrix[:3] = solved.T
    return matrix


def yawed(angle):
    """The turn about the up axis by `angle` (radians), a torch 3x3."""
    import torch
    cosine, sine = torch.cos(angle), torch.sin(angle)
    zero, one = torch.zeros_like(angle), torch.ones_like(angle)
    return torch.stack([torch.stack([cosine, zero, sine]), torch.stack([zero, one, zero]),
                        torch.stack([-sine, zero, cosine])])


def rodrigues(vectors):
    """Rotation vectors (n, 3) as matrices (n, 3, 3), torch, smooth at zero."""
    import torch
    angle = torch.sqrt((vectors ** 2).sum(1) + 1e-12)[:, None, None]
    axis = vectors[:, :, None] / angle
    cross = torch.zeros(len(vectors), 3, 3, dtype=vectors.dtype)
    cross[:, 0, 1], cross[:, 0, 2], cross[:, 1, 2] = -axis[:, 2, 0], axis[:, 1, 0], -axis[:, 0, 0]
    cross = cross - cross.transpose(1, 2)
    return torch.eye(3, dtype=vectors.dtype)[None] + torch.sin(angle) * cross \
        + (1.0 - torch.cos(angle)) * cross @ cross


class Fit:
    """The refine's state (module docstring): the read's identity and posture, the camera, the stand into the
    model's frame; `body()` poses it differentiably."""

    def __init__(self, layer, read, rotations, translation, stand, height, names):
        import torch
        self.torch, self.layer, self.names, self.height = torch, layer, names, height
        numbers = torch.from_numpy(np.asarray(read["mhr_model_params"], np.float32))[None]
        self.shape0 = torch.from_numpy(np.asarray(read["shape_params"], np.float32))[None]
        self.scales0, self.flexibles0 = numbers[:, -68:], numbers[:, 130:136]
        self.rotations0, self.translation0 = rotations.detach(), translation.detach()
        self.stand = torch.from_numpy(stand.astype(np.float32))  # the read's frame to the stood frame (turn, shift)
        self.freed = [names.index(name) for name in FREED]
        self.camera_t = torch.from_numpy(np.asarray(read["pred_cam_t"], np.float32))
        self.focal = float(read["focal_length"])
        self.up = torch.from_numpy(CAMERA_TO_UP.astype(np.float32))
        self.strongest = torch.from_numpy(layer.public_skinning_weights().detach().numpy().argmax(1))
        self.numbers = {"shape": torch.zeros(1, 45), "flexibles": torch.zeros(1, 6),
                        "turns": torch.zeros(len(FREED), 3), "move": torch.zeros(3), "yaw": torch.zeros(()),
                        "across": torch.zeros(2), "size": torch.zeros(())}
        for value in self.numbers.values():
            value.requires_grad_(True)
        with torch.no_grad():
            self.body()
            self.offsets0 = self.rest_offsets()

    def body(self):
        """(points in the stood frame, joint transforms in the read's frame, the body's rest height in the read)."""
        torch, numbers = self.torch, self.numbers
        self.layer.prepare_identity(self.shape0 + numbers["shape"], scale_params=self.scales0,
                                    kwargs={"bone_length_flexibles": self.flexibles0 + numbers["flexibles"]})
        rest = self.layer._cached_rest_shape[0]
        rest_height = rest[:, 1].max() - rest[:, 1].min()
        rotations = self.rotations0.clone()
        rotations[0, self.freed] = rotations[0, self.freed] @ rodrigues(numbers["turns"])
        out = self.layer.pose(rotations[:, 1:], transl=self.translation0 + numbers["move"][None], pose2rot=False,
                              absolute_pose=True)
        scale = self.height / rest_height
        points = scale * (out["vertices"][0] @ self.stand[:3, :3].T + self.stand[:3, 3])
        return points, out["transforms"][0], rest_height

    def rest_offsets(self):
        """Each rest point's place about its strongest joint at rest, at the asked height, as the last `body()` laid
        the identity (torch, (points, 3))."""
        rest = self.layer._cached_rest_shape[0]
        joints = self.layer.public_bind_transforms_world()[0, :, :3, 3]
        scale = self.height / (rest[:, 1].max() - rest[:, 1].min())
        return scale * (rest - joints[self.strongest])

    def model_move(self):
        """The model's own size (a factor about the floor's middle), turn (yaw) and shift (across the floor) as torch
        (scalar, 3x3, 3)."""
        torch = self.torch
        return torch.exp(self.numbers["size"]), yawed(self.numbers["yaw"]), torch.stack(
            [self.numbers["across"][0], torch.zeros(()), self.numbers["across"][1]])

    def priors(self):
        numbers = self.numbers
        return (SHAPE_PRIOR * (numbers["shape"] ** 2).sum()
                + SCALE_PRIOR * (numbers["flexibles"] ** 2).sum()
                + TURN_PRIOR * (numbers["turns"] ** 2).sum()
                + PLACE_PRIOR * ((numbers["move"] ** 2).sum() + numbers["yaw"] ** 2 + numbers["size"] ** 2))


def vertex_normals(points, faces):
    corners = points[faces]
    face_normals = np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    found = np.zeros_like(points)
    for corner in range(3):
        np.add.at(found, faces[:, corner], face_normals)
    return found / np.maximum(np.linalg.norm(found, axis=1, keepdims=True), 1e-12)


def anchor_weights(count, pairs):
    """Each of `count` body points' hold on the read's place (`anchored`): ANCHOR_WEIGHT times what the most its
    pulls (`pairs`' pull and back) weigh on it leaves of 1: a skin point is free, a tee's (0.3) held 0.7."""
    pulled = np.zeros(count)
    for name in ("pull", "back"):
        body_ids, _, weight = pairs[name]
        np.maximum.at(pulled, np.asarray(body_ids, int), np.asarray(weight, float))
    return ANCHOR_WEIGHT * np.clip(1.0 - pulled, 0.0, 1.0)


def anchored(offsets, offsets0, weights):
    """The anchor term: the weighted squared distance of each point's place about its joint from the read's."""
    return (weights * ((offsets - offsets0) ** 2).sum(-1)).sum()


def loss(fit, model, pairs, keypoints):
    """The refine's objective for fixed pairs (`pairs`: pulls, pulls back, bounds) and keypoints; (total, terms)."""
    torch = fit.torch
    points, world, _ = fit.body()
    size, turn, shift = fit.model_move()
    model_points = torch.from_numpy(model.points.astype(np.float32))
    model_normals = torch.from_numpy(model.normals.astype(np.float32))
    terms = {}
    for name in ("pull", "back"):
        body_ids, model_ids, weight = pairs[name]
        normals = model_normals[model_ids] @ turn.T
        target = (size * model_points[model_ids] @ turn.T + shift) - normals * torch.from_numpy(
            model.ease[model_ids].astype(np.float32))[:, None]
        gap = ((points[body_ids] - target) * normals).sum(1)
        weight = torch.from_numpy(weight.astype(np.float32))
        terms[name] = (weight * gap ** 2).sum()
    body_ids, model_ids = pairs["bound"]
    normals = model_normals[model_ids] @ turn.T
    depth = ((points[body_ids] - (size * model_points[model_ids] @ turn.T + shift)) * normals).sum(1) + LEAST_CLEAR
    terms["bound"] = BOUND_WEIGHT * (torch.relu(depth) ** 2).sum()
    gaps = []
    for number, (body, found) in enumerate(pairs["face"]):
        gap = points[body] - (size * model_points[found] @ turn.T + shift)
        gaps.append((gap ** 2).sum() if body == NOSE_TIP else (gap @ turn[:, 2]) ** 2)
    terms["face"] = FACE_WEIGHT * sum(gaps)
    joints, local, wanted = keypoints
    places = torch.einsum("pab,pb->pa", world[joints, :3, :3], local) + world[joints, :3, 3]
    seen = places * fit.up + fit.camera_t
    pixels = fit.focal * seen[:, :2] / seen[:, 2:3]
    terms["keypoints"] = KEYPOINT_WEIGHT * (((pixels - wanted) * seen[:, 2:3] / fit.focal) ** 2).sum()
    terms["prior"] = fit.priors()
    terms["anchor"] = anchored(fit.rest_offsets(), fit.offsets0, torch.from_numpy(pairs["anchor"].astype(np.float32)))
    terms["pull"] = terms["pull"] + BOTH_WAYS_WEIGHT * terms.pop("back")
    return sum(terms.values()), terms


def of_joints(strongest, joints):
    """Whether each point's strongest joint is one of `joints` (by name, either side: "Hand" holds the fingers)."""
    return np.any([np.char.find(strongest.astype(str), joint) >= 0 for joint in joints], axis=0)


def paired(fit, model, faces, strongest):
    """This round's pairs, the body as it stands now carried into the model's own frame (`strongest`: each body
    point's strongest joint), and each body point's anchor weight."""
    import torch
    with torch.no_grad():
        points = fit.body()[0].numpy().astype(float)
        size, turn, shift = (value.numpy().astype(float) for value in fit.model_move())
    in_model = (points - shift) @ turn / size  # the inverse of the model's move
    normals = vertex_normals(in_model, faces)
    pulling, bounded = (~of_joints(strongest, joints) for joints in (UNPULLED, UNBOUNDED))
    head = np.flatnonzero(of_joints(strongest, HEAD_JOINTS))
    face = [NOSE_TIP] + profile_points(in_model, in_model[NOSE_TIP], head)
    pairs = {"pull": pulls(model, in_model, normals, pulling), "back": pulls_back(model, in_model, normals, pulling),
             "bound": bounding(model, in_model, normals, bounded),
             "face": [(body, found) for body, found in zip(face, model.face) if body >= 0 and found >= 0]}
    return pairs | {"anchor": anchor_weights(len(points), pairs)}


def refined(fit, model, faces, strongest, keypoints, rounds=ROUNDS, steps=STEPS):
    """The fit minimised (module docstring): rounds of pairing and L-BFGS; the record of each round's terms."""
    torch = fit.torch
    record = []
    variables = list(fit.numbers.values())
    for _ in range(rounds):
        pairs = paired(fit, model, faces, strongest)
        optimiser = torch.optim.LBFGS(variables, lr=1.0, max_iter=steps, line_search_fn="strong_wolfe")

        def closure():
            optimiser.zero_grad()
            total, _ = loss(fit, model, pairs, keypoints)
            total.backward()
            return total
        optimiser.step(closure)
        with torch.no_grad():
            _, terms = loss(fit, model, pairs, keypoints)
        record.append({name: round(float(value) * 1e4, 2) for name, value in terms.items()}
                      | {"pulled": int(len(pairs["pull"][0])), "bounded": int(len(pairs["bound"][0]))})
    return record
