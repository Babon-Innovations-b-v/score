"""Level 1's case set (#70), as a recipe: what is asked of Kimodo and SOMA-X, and how the bodies are split. A case set
nobody can remake is a case set nobody can change (people/clips.py's rule): the set of 2026-11-01 (41 SOMA bodies x 15
clips, l1g to l1n) was made by scratch scripts on the owner's PC and lost with them; these are their sentences, seeds,
body targets and split rule, kept, so the same set is made again (on_machine.py up there, cloud.py here).

- Clips: SENTENCES (Kimodo-SOMA-RP-v1.1 with people/clips.py's fixed seed), the standing and walking clips of
  people/clips.py's own SENTENCES, and FLAT_WALK, a walker's scene-made clip on flat ground (score/stages/scene_clips
  plan_of on a 20 m floor at y = 0: a straight 6 m route). CASE_CLIPS names each case's clip as the old set did:
  `kimodo` the flat walk, `rigwalk` people-clips-made's walking.
- Bodies: SAMPLE_DRAWS SOMA-shape coefficient vectors (128, sd units) drawn with SAMPLE_SEED and measured, a linear fit
  of the measures over them, and each body of TARGETS the least-norm coefficients whose body measures its target
  (stature m, leg ratio = hip joint height over stature, volume BMI = mesh volume x 1000 kg/m3 over stature squared),
  by NEWTON_STEPS steps on the model itself; `mean` is all zero. `walker` (WALKER) is no build: the clips rig's own
  template bind, as SCORE's test walkers.
- Split by body, every clip of a body on one side (`split`): the 21 bodies of the first sets where they stood
  (FIRST_SPLIT), and the 20 Latin-hypercube bodies (seed 70) ranked by their measured stature, every other one from the
  second to tuning (9) and the rest to check (11): 19 tuning, 22 check.

Standard library only: the machine's motion environment and this PC's both import it.
"""

# The Kimodo sentences and seconds level 1 adds (motions.py of 2026-10-31, motions2.py of 2026-11-01), unchanged.
SENTENCES = {
    "arms_raise": ("a person standing still, slowly raising both arms straight up above their head, then lowering "
                   "them back down to their sides, twice", 7.0),
    "reach": ("a person standing in place, reaching forward with both arms, then reaching out to the right side with "
              "the right arm, then out to the left side with the left arm", 7.0),
    "squat": ("a person doing two deep squats with their arms held out in front, standing back up fully each time",
              6.0),
    "running": ("a person running forward at a steady pace", 5.0),
    "sit_stand": ("a person sitting down on the ground, then standing back up", 8.0),
    # l1g (2026-11-01): eight more, so level 1 sees more of the body's range
    "jump": ("a person jumping up and down in place with both feet together, three times", 6.0),
    "lunge": ("a person doing a forward lunge with the right leg, standing back up, then a forward lunge with the "
              "left leg and standing back up", 7.0),
    "sidestep": ("a person stepping sideways to the right four steps, then sideways back to the left four steps", 7.0),
    "circle": ("a person walking slowly in a small circle", 7.0),
    "pickup": ("a person bending down to pick up a box from the floor with both hands, then standing up straight "
               "holding it", 6.0),
    "kneel": ("a person kneeling down on one knee, then standing back up", 7.0),
    "backward": ("a person walking backwards slowly", 5.0),
    "twist": ("a person standing still, twisting their upper body to the left and then to the right, arms bent", 6.0),
}
# people/clips.py's own clips the set plays (walking) or every build's lift reads (standing: played.floor_lift).
OWN_CLIPS = ("standing", "walking")
# The flat walk (plan_flat.py of 2026-10-30): its walker and floor, asked of score/stages/scene_clips.plan_of.
FLAT_WALK = {"name": "walker_flat", "doing": "walking", "path": [[0.0, 0.0, 0.0], [0.0, 0.0, -6.0]]}
FLAT_FLOOR = ((-10.0, -0.2, -10.0), (10.0, 0.0, 10.0))  # a box's bounds, metres; its top at y = 0
FLAT_CLIP = "scene_walker_flat"  # scene_clips' name for FLAT_WALK's clip
# Each case's clip name (`<body>_<clip>`) and the rig clip it plays.
CASE_CLIPS = {"kimodo": FLAT_CLIP, "rigwalk": "walking", **{name: name for name in SENTENCES}}
# DIAL's range-of-motion set (babon, 2026-12-04, Joey: "very extreme range of motion movement in the calibration
# data"): the same 41 bodies, each sentence taking one joint group to the ends of its range, so a calibration fitted
# on these cases has seen every plane well past everyday movement. One word a name, so a case's body is its name
# less its last word. `use("range")` makes them the recipe's SENTENCES and CASE_CLIPS.
RANGE_SENTENCES = {
    "deepsquat": ("a person doing two very deep squats, sitting all the way down with the heels flat on the floor and "
                  "the arms reaching forward, then standing up fully each time", 7.0),
    "toetouch": ("a person bending forward at the waist with straight legs to touch their toes, then standing up and "
                 "leaning back as far as they can with their hands on their lower back, twice", 8.0),
    "sidebend": ("a person standing with feet apart and both arms straight overhead, bending sideways at the waist "
                 "as far as possible to the left, then as far as possible to the right, twice", 8.0),
    "trunktwist": ("a person standing with feet planted, twisting the upper body as far as possible to the left and "
                   "then as far as possible to the right, arms held out to the sides, twice", 7.0),
    "highkick": ("a person kicking the right leg straight up in front as high as possible, then the left leg, "
                 "twice each", 7.0),
    "legraise": ("a person standing on the left leg lifting the right leg straight out to the side as high as "
                 "possible, then standing on the right leg lifting the left leg out to the side", 8.0),
    "legswing": ("a person holding on to nothing, swinging the right leg across in front of the body and out to the "
                 "side several times, then the left leg", 8.0),
    "hiprotation": ("a person standing on one leg with the other knee lifted to hip height, turning the lifted knee "
                    "inward across the body and then outward to the side, then switching legs", 8.0),
    "sidelunge": ("a person doing a wide side lunge to the right, bending the right knee deeply, then a wide side "
                  "lunge to the left", 7.0),
    "kneellunge": ("a person doing a very deep forward lunge with the back knee touching the floor, on the right leg "
                   "and then on the left leg", 8.0),
    "heelsit": ("a person kneeling on both knees, sitting all the way back onto their heels, then rising up tall on "
                "their knees, twice", 7.0),
    "tiptoes": ("a person rising up onto their toes as high as possible, then rocking back onto their heels and "
                "lifting their toes off the floor, several times", 6.0),
    "footroll": ("a person standing and rolling their weight onto the outer edges of both feet, then onto the inner "
                 "edges, several times", 6.0),
    "armraise": ("a person raising both straight arms forward and all the way up overhead, then swinging them down "
                 "and as far back behind the body as possible, twice", 7.0),
    "armabduct": ("a person raising both straight arms out to the sides and all the way up until the hands meet above "
                  "the head, then bringing them down and across in front of the body, twice", 7.0),
    "armcircles": ("a person making big slow circles with both straight arms, forwards and then backwards", 7.0),
    "armrotation": ("a person standing with the elbows bent at right angles against their sides, turning the forearms "
                    "out to the sides as far as possible and then in across the stomach, several times", 6.0),
    "goalpost": ("a person holding both upper arms out to the sides at shoulder height with the elbows bent, turning "
                 "the forearms up to point at the sky and then down to point at the floor, several times", 6.0),
    "curls": ("a person bending both elbows fully to bring the hands to the shoulders, then straightening the arms "
              "completely, several times", 6.0),
    "jacks": ("a person doing jumping jacks, arms going all the way up overhead and legs jumping wide apart", 6.0),
}
# The ground every case stands on: two triangles of a 60 m floor at y = 0 (jobs.py's FLOOR).
FLOOR = [[[-30.0, 0.0, -30.0], [30.0, 0.0, 30.0], [30.0, 0.0, -30.0]],
         [[-30.0, 0.0, -30.0], [-30.0, 0.0, 30.0], [30.0, 0.0, 30.0]]]

SAMPLE_DRAWS = 300
SAMPLE_SEED = 0
COEFFICIENTS = 128  # SOMA-X's identity_model_type "soma": its shape PCA's coefficients
NEWTON_STEPS = 8
MEASURED = ("stature", "leg_ratio", "bmi_vol")
WALKER = "walker"
# Stature m, leg ratio, volume BMI; None: all coefficients zero. The sample's 5th..95th percentiles were 1.54..1.85,
# 0.493..0.531 and 17.5..34.7 (2026-10-29).
NAMED = {  # design.py (2026-10-29)
    "mean": None,
    "tall": (1.93, 0.511, 24.5), "short": (1.50, 0.511, 24.5),
    "heavy": (1.69, 0.511, 35.0), "slim": (1.69, 0.511, 18.0),
    "long_legged": (1.69, 0.536, 24.5), "short_legged": (1.69, 0.487, 24.5),
    "tall_slim": (1.90, 0.522, 19.0), "short_heavy": (1.52, 0.498, 33.0),
    "tall_heavy": (1.88, 0.508, 32.0), "short_slim_long_legged": (1.55, 0.530, 19.0),
}
ADDED = {  # design_added.py (2026-10-31): nine more for level 1
    "mid_tall": (1.80, 0.511, 22.0), "mid_short": (1.60, 0.505, 27.0),
    "tall_short_legged": (1.85, 0.492, 25.0), "short_long_legged": (1.56, 0.528, 23.0),
    "tall_long_legged_heavy": (1.86, 0.530, 30.0), "heavy_short_legged": (1.70, 0.490, 33.0),
    "slim_long_legged": (1.75, 0.533, 18.5), "short_slim": (1.53, 0.511, 18.5),
    "heavy_long_legged": (1.65, 0.526, 31.0),
}
HYPERCUBE = {  # design2.py (2026-11-01): a Latin hypercube (seed 70) over stature 1.50..1.93, leg ratio 0.487..0.536
    # and volume BMI 18..35, the bodies above's span
    "g01": (1.720, 0.4983, 32.0), "g02": (1.679, 0.5322, 33.7), "g03": (1.702, 0.4888, 26.3),
    "g04": (1.557, 0.5352, 30.1), "g05": (1.592, 0.4934, 27.8), "g06": (1.634, 0.5124, 24.3),
    "g07": (1.763, 0.5170, 31.4), "g08": (1.915, 0.5074, 28.7), "g09": (1.788, 0.5056, 29.4),
    "g10": (1.876, 0.5011, 23.8), "g11": (1.894, 0.5150, 34.6), "g12": (1.507, 0.5222, 22.8),
    "g13": (1.536, 0.5292, 20.2), "g14": (1.571, 0.4911, 19.4), "g15": (1.857, 0.5245, 18.6),
    "g16": (1.813, 0.4954, 21.2), "g17": (1.836, 0.5200, 25.2), "g18": (1.745, 0.5104, 22.1),
    "g19": (1.613, 0.5023, 33.0), "g20": (1.661, 0.5279, 27.1),
}
TARGETS = {**NAMED, **ADDED, **HYPERCUBE}

# The first sets' split (wfl1's split.json, l1f), kept as it stood.
FIRST_SPLIT = {
    "rule": "by body, every clip of a body on one side; wfl1/harness/split.json's 12 kept where they were; the template "
            "walker body on the check side; each side spans tall, short, heavy, slim, long and short legs (designs: "
            "stature m, leg ratio, volume BMI). tuning: stature 1.52..1.93, leg ratio 0.490..0.536, BMI 18.0..33.0; "
            "check: 1.50..1.90 (+ walker), 0.487..0.533, 18.5..35.0",
    "tuning": ["tall", "short_heavy", "slim", "long_legged", "mean", "tall_heavy", "heavy_short_legged", "short_slim",
               "mid_tall", "short_long_legged"],
    "check": ["walker", "short", "heavy", "short_legged", "tall_slim", "short_slim_long_legged", "mid_short",
              "tall_short_legged", "tall_long_legged_heavy", "slim_long_legged", "heavy_long_legged"],
}
HYPERCUBE_TUNING = 9
HYPERCUBE_RULE = ("; l1g (2026-11-01): the 20 Latin-hypercube bodies g01..g20 split by stature rank, every other one "
                  "to tuning (9) and the rest to check (11), so the check side keeps over half the bodies (22 of 41, "
                  "54 %; 11 of 21 before)")


# Each set: its added sentences and each case's clip. level 1's is the recipe's own and the default.
SETS = {"level1": (SENTENCES, CASE_CLIPS), "range": (RANGE_SENTENCES, {name: name for name in RANGE_SENTENCES})}


def use(name):
    """Make set `name`'s sentences and case clips the recipe's SENTENCES and CASE_CLIPS, before anything reads them
    (cloud.py from --set, on_machine.py from the make spec's "set")."""
    global SENTENCES, CASE_CLIPS
    SENTENCES, CASE_CLIPS = SETS[name]


def bodies():
    """Every body of the set, the template walker first."""
    return [WALKER, *TARGETS]


def split(statures):
    """The set's split.json ({"rule", "tuning", "check"}) from the hypercube bodies' measured statures ({body: m})."""
    ranked = sorted(HYPERCUBE, key=lambda name: statures[name])
    tuning = ranked[1::2][:HYPERCUBE_TUNING]
    return {"rule": FIRST_SPLIT["rule"] + HYPERCUBE_RULE, "tuning": FIRST_SPLIT["tuning"] + tuning,
            "check": FIRST_SPLIT["check"] + [name for name in ranked if name not in tuning]}


def rig_clips():
    """Every clip the set's rig holds, in its order: people/clips.py's own, the added sentences, the flat walk."""
    return [*OWN_CLIPS, *SENTENCES, FLAT_CLIP]
