# M0 — data and constants.
# Everything content-related lives here, so adding a girl later = adding an entry.

init -2 python:
    GIRLS = {
        "aelira": {
            "name": "Aelira",
            "codename": "Vespera Shade",
            "color": "#8fd3d6",
            "night": 1,
        },
        "mirelle": {
            "name": "Mirelle",
            "codename": "Lillith Thorn",
            "color": "#e0c27a",
            "night": 2,
        },
        "karra": {
            "name": "Karra",
            "codename": "Siren of Ash",
            "color": "#d98a6a",
            "night": 3,
        },
    }

    NIGHT_ORDER = ["aelira", "mirelle", "karra"]

    # Action costs in energy.
    ACTION_COST = {
        "bond": 1,
        "recon": 2,
        "alchemy": 2,
        "observe": 1,
        "rest": 0,
    }

    # Starting balance numbers. Tuned during M0.
    MAX_ENERGY = 4
    ACTIONS_PER_DAY = 3

    # Night rule: you need NIGHT_GOAL points, and at least MIN_BOND of them
    # must come from time spent together (intel alone never wins a night).
    NIGHT_GOAL = 3
    MIN_BOND = 1


define aelira = Character("Aelira", color="#8fd3d6")
define mirelle = Character("Mirelle", color="#e0c27a")
define karra = Character("Karra", color="#d98a6a")
define curator = Character("Curator", color="#c9a7ff")
define otham = Character("Brother Otham", color="#b9c2cc")
define you = Character("You", color="#9fb3c8")

define GIRL_CHARS = {
    "aelira": aelira,
    "mirelle": mirelle,
    "karra": karra,
}


# Visuals are defined by game/art/manifest.csv (see game/art.rpy).
# Backgrounds, sprites and CG can be replaced by dropping files into game/art/;
# missing files fall back to coloured placeholders.

transform girl_right:
    xalign 0.78
    yalign 1.0
