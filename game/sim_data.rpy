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


# Placeholder visuals. Real art replaces these files later.
image bg hall = Solid("#1b232b", xsize=1920, ysize=1080)
image bg chapel = Solid("#241f1a", xsize=1920, ysize=1080)
image bg bath = Solid("#16242a", xsize=1920, ysize=1080)
image bg night = Solid("#0f1116", xsize=1920, ysize=1080)
image bg steam = Solid("#22303a", xsize=1920, ysize=1080)
image bg corridor = Solid("#211d22", xsize=1920, ysize=1080)
image bg yard = Solid("#1c2226", xsize=1920, ysize=1080)
image bg room = Solid("#241d24", xsize=1920, ysize=1080)

image sprite aelira = Solid("#2f5d63", xsize=420, ysize=980)
image sprite mirelle = Solid("#5c4b30", xsize=420, ysize=980)
image sprite karra = Solid("#5c3329", xsize=420, ysize=980)

transform girl_right:
    xalign 0.78
    yalign 1.0
