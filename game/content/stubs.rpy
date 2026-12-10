# Placeholders for days 2–3 and nights 2–3.
# The written script exists in docs/script/day2.md and day3.md ; wiring it is M2.
# Keep every label here so the day loop can call them uniformly.

label bond_day2_aelira:
    "{i}(stub) Day 2, Aelira. The scene is written in docs/script/day2.md and is not wired yet.{/i}"
    return

label bond_day2_mirelle:
    "{i}(stub) Day 2, Mirelle. The scene is written in docs/script/day2.md and is not wired yet.{/i}"
    return

label bond_day2_karra:
    "{i}(stub) Day 2, Karra. The scene is written in docs/script/day2.md and is not wired yet.{/i}"
    return

label bond_day3_aelira:
    "{i}(stub) Day 3, Aelira. The scene is written in docs/script/day3.md and is not wired yet.{/i}"
    return

label bond_day3_mirelle:
    "{i}(stub) Day 3, Mirelle. The scene is written in docs/script/day3.md and is not wired yet.{/i}"
    return

label bond_day3_karra:
    "{i}(stub) Day 3, Karra. The scene is written in docs/script/day3.md and is not wired yet.{/i}"
    return


label night2_mirelle:

    scene bg night with fade
    show sprite mirelle at girl_right

    if ok:
        mirelle "(stub) The runes surface. The fragment is copied."
    else:
        mirelle "(stub) The runes fade. It wasn't enough."

    mirelle "(stub) Mirelle. That's my name."

    return


label night3_karra:

    scene bg night with fade
    show sprite karra at girl_right

    if ok:
        karra "(stub) The runes surface. The fragment is copied."
    else:
        karra "(stub) The runes fade. It wasn't enough."

    karra "(stub) Karra. That's my name."

    return


label codec_after_day2:

    if fragments_by["mirelle"]:
        curator "(stub) One fragment. Good. Do try not to enjoy it."
    else:
        curator "(stub) Empty hands. How disappointing. For both of us."

    return


label codec_after_day3:

    if fragments_by["karra"]:
        curator "(stub) The last one. I am almost proud."
    else:
        curator "(stub) Empty hands at the last hour. How very like you."

    return
