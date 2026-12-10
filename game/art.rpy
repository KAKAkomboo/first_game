# Art loader.
#
# game/art/manifest.csv is the single source of truth for every visual asset.
# If a file listed there exists, it is used. If it does not, the game registers
# a coloured placeholder instead, so the build always runs.
#
# Asset names the rest of the script uses:
#   bg <id>                 backgrounds
#   sprite <girl> [emotion] sprites; no emotion = neutral pose
#   cg <id>                 illustrations
#   overlay <id>            transparent layers (runes)
#
# See docs/art-guide.md.

init -10 python:
    import csv

init -9 python:

    ART_MANIFEST = "art/manifest.csv"
    ART_ASSETS = []
    ART_MISSING = []

    # Used only when the manifest itself cannot be read.
    ART_BUILTIN = [
        ("bg", "hall", "", "#1b232b", "1920x1080"),
        ("bg", "corridor", "", "#211d22", "1920x1080"),
        ("bg", "room", "", "#241d24", "1920x1080"),
        ("bg", "steam", "", "#22303a", "1920x1080"),
        ("bg", "chapel", "", "#241f1a", "1920x1080"),
        ("bg", "yard", "", "#1c2226", "1920x1080"),
        ("bg", "bath", "", "#16242a", "1920x1080"),
        ("bg", "night", "", "#0f1116", "1920x1080"),
        ("sprite", "aelira", "neutral", "#2f5d63", "420x980"),
        ("sprite", "aelira", "amused", "#2f5d63", "420x980"),
        ("sprite", "aelira", "unguarded", "#2f5d63", "420x980"),
        ("sprite", "mirelle", "neutral", "#5c4b30", "420x980"),
        ("sprite", "mirelle", "warm", "#5c4b30", "420x980"),
        ("sprite", "mirelle", "tired", "#5c4b30", "420x980"),
        ("sprite", "karra", "neutral", "#5c3329", "420x980"),
        ("sprite", "karra", "grin", "#5c3329", "420x980"),
        ("sprite", "karra", "flat", "#5c3329", "420x980"),
        ("cg", "aelira_day", "", "#241d24", "1920x1080"),
        ("cg", "aelira_night", "", "#241d24", "1920x1080"),
        ("cg", "mirelle_day", "", "#241f1a", "1920x1080"),
        ("cg", "mirelle_night", "", "#241f1a", "1920x1080"),
        ("cg", "karra_day", "", "#1c2226", "1920x1080"),
        ("cg", "karra_night", "", "#16242a", "1920x1080"),
        ("overlay", "runes", "", "#00000000", "1920x1080"),
    ]

    def _art_size(value):
        try:
            w, h = value.lower().split("x", 1)
            return int(w), int(h)
        except Exception:
            return 1920, 1080

    def _art_placeholder(name, color, size):
        w, h = size
        layers = [Solid(color, xsize=w, ysize=h)]

        if config.developer:
            layers.append(Text(
                "MISSING ART\n" + name,
                size=20,
                color="#ffffffaa",
                text_align=0.5,
                xalign=0.5,
                yalign=0.5,
            ))

        return Fixed(*layers, xysize=(w, h))

    def _art_rows():
        rows = []

        try:
            f = renpy.open_file(ART_MANIFEST, "utf-8")
        except Exception:
            f = None

        if f is not None:
            try:
                for raw in csv.DictReader(f):
                    row = {}
                    for key, value in raw.items():
                        key = (key or "").lstrip("\ufeff").strip().lower()
                        row[key] = (value or "").strip()
                    if row.get("kind") and not row["kind"].startswith("#"):
                        rows.append(row)
            finally:
                f.close()

        if not rows:
            for kind, ident, emotion, color, size in ART_BUILTIN:
                rows.append({
                    "kind": kind,
                    "id": ident,
                    "emotion": emotion,
                    "file": "",
                    "color": color,
                    "size": size,
                    "scene": "",
                    "notes": "built-in fallback",
                })

        return rows

    def _art_name(row):
        kind = row.get("kind", "").strip().lower()
        ident = row.get("id", "").strip()
        emotion = row.get("emotion", "").strip()

        if kind == "sprite" and emotion and emotion != "neutral":
            return "sprite %s %s" % (ident, emotion)

        return "%s %s" % (kind, ident)

    def _art_register():
        for row in _art_rows():
            kind = row.get("kind", "").strip().lower()
            ident = row.get("id", "").strip()

            if kind not in ("bg", "sprite", "cg", "overlay", "ui") or not ident:
                continue

            name = _art_name(row)
            path = row.get("file", "").replace("\\", "/")
            exists = bool(path) and renpy.loadable(path)
            size = _art_size(row.get("size", ""))

            if exists:
                displayable = path
            else:
                displayable = _art_placeholder(name, row.get("color", "#202020"), size)

            renpy.image(name, displayable)

            ART_ASSETS.append({
                "name": name,
                "path": path,
                "exists": exists,
                "scene": row.get("scene", ""),
                "notes": row.get("notes", ""),
            })

            if not exists:
                ART_MISSING.append(name)

    _art_register()
