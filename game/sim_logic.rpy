# M0 — run state and rules.

default day = 1
default actions_left = ACTIONS_PER_DAY
default energy = MAX_ENERGY
default reagents = 0

# One conversation with each girl per day. Keeps the scripted scenes from repeating.
default bonded_today = {"aelira": False, "mirelle": False, "karra": False}

# Which night-prep option the player picked, read by the night scenes.
default prep_key = ""
default night_blocked = False

default affection = {"aelira": 0, "mirelle": 0, "karra": 0}
default intel = {"aelira": 0, "mirelle": 0, "karra": 0}

default fragments = 0
default fragments_by = {"aelira": False, "mirelle": False, "karra": False}

default tags = {"gallant": 0, "bold": 0, "manipulator": 0}

default explicit_content = False
default last_result = ""

init -1 python:

    def start_day():
        store.actions_left = ACTIONS_PER_DAY
        store.energy = MAX_ENERGY
        store.bonded_today = {"aelira": False, "mirelle": False, "karra": False}

    def can_act(action):
        if store.actions_left <= 0:
            return False
        if store.energy < ACTION_COST[action]:
            return False
        if action == "bond" and not any(not store.bonded_today[g] for g in NIGHT_ORDER):
            return False
        return True

    def do_action(action, target=None):
        store.actions_left -= 1
        store.energy -= ACTION_COST[action]

        if action == "bond":
            store.affection[target] += 1
            store.bonded_today[target] = True
            store.last_result = "Bond +1: " + GIRLS[target]["name"]

        elif action == "recon":
            store.intel[target] += 2
            store.last_result = "Intel +2: " + GIRLS[target]["name"]

        elif action == "alchemy":
            store.reagents += 1
            store.last_result = "Reagent +1"

        elif action == "observe":
            if renpy.random.random() < 0.5:
                who = renpy.random.choice(NIGHT_ORDER)
                store.intel[who] += 1
                store.last_result = "Overheard something about " + GIRLS[who]["name"]
            else:
                store.reagents += 1
                store.last_result = "Found a reagent"

        elif action == "rest":
            store.energy = min(MAX_ENERGY, store.energy + 1)
            store.last_result = "Energy +1"

        renpy.notify(store.last_result)

    def tag(name):
        if name in store.tags:
            store.tags[name] += 1

    def resolve_prep(g, key):
        """Apply the night's preparation choice to the pools."""
        store.prep_key = key
        store.night_blocked = False

        # Night 1 — Aelira. Charm is cheap; the truth is the key.
        if key == "book":
            store.affection[g] += 1
            tag("gallant")
        elif key == "wine":
            store.affection[g] += 1
            tag("bold")
        elif key in ("name", "letter"):
            store.affection[g] += 2
            tag("manipulator")

        # Night 2 — Mirelle. Kindness, anger, or the cruel truth.
        elif key == "both":
            store.affection[g] += 2
            tag("gallant")
        elif key == "world":
            store.affection[g] += 1
            tag("bold")
        elif key == "brother":
            store.affection[g] += 2
            tag("manipulator")

        # Night 3 — Karra. A lie closes the fragment line outright.
        elif key == "truth":
            store.affection[g] += 2
            tag("bold")
        elif key == "promise":
            store.affection[g] += 1
            tag("gallant")
        elif key == "intel":
            store.affection[g] += 2
            tag("bold")
        elif key == "lie":
            store.night_blocked = True
            tag("manipulator")

        # Legacy / fallback options.
        elif key == "gift":
            store.affection[g] += 1
            tag("gallant")
        elif key == "reagent":
            store.reagents -= 1
            store.intel[g] += 1
        else:
            tag("manipulator")

    def night_points(g):
        return store.affection[g] + store.intel[g]

    def night_success(g):
        if store.night_blocked:
            return False
        return store.affection[g] >= MIN_BOND and night_points(g) >= NIGHT_GOAL

    def dominant_tag():
        best = max(store.tags, key=store.tags.get)
        if store.tags[best] == 0:
            return "unreadable"
        return best
