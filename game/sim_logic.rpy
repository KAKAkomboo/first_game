# M0 — run state and rules.

default day = 1
default actions_left = ACTIONS_PER_DAY
default energy = MAX_ENERGY
default reagents = 0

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

    def can_act(action):
        return store.actions_left > 0 and store.energy >= ACTION_COST[action]

    def do_action(action, target=None):
        store.actions_left -= 1
        store.energy -= ACTION_COST[action]

        if action == "bond":
            store.affection[target] += 1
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
        if key == "truth":
            store.affection[g] += 2
            tag("bold")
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
        return store.affection[g] >= MIN_BOND and night_points(g) >= NIGHT_GOAL

    def dominant_tag():
        best = max(store.tags, key=store.tags.get)
        if store.tags[best] == 0:
            return "unreadable"
        return best
