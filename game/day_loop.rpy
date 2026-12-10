# Day loop, night dispatch, finale.

label day_loop:

    if day > 3:
        jump finale

    $ start_day()
    scene bg hall with fade
    show screen day_hud
    call screen day_card

    while actions_left > 0:
        call screen action_menu
        $ picked = _return

        if picked == "endday":
            $ actions_left = 0
            $ renpy.notify(_("Day ended early."))

        elif picked == "bond":
            call screen pick_girl("bond")
            $ target = _return
            if target:
                $ do_action("bond", target)
                $ scene_label = "bond_day%d_%s" % (day, target)
                if renpy.has_label(scene_label):
                    call expression scene_label

        elif picked == "recon":
            call screen pick_girl("recon")
            $ target = _return
            if target:
                $ do_action("recon", target)

        else:
            $ do_action(picked)

    hide screen day_hud
    call night_sequence(day)

    $ day += 1
    jump day_loop


label night_sequence(d):

    $ g = NIGHT_ORDER[d - 1]

    call screen night_prep(g)
    $ resolve_prep(g, _return)
    $ ok = night_success(g)

    if config.developer:
        $ renpy.say(None, "[[DEV] %s — time %d, intel %d, need %d (min time %d)" % (GIRLS[g]["name"], affection[g], intel[g], NIGHT_GOAL, MIN_BOND))

    call expression "night%d_%s" % (d, g)

    if ok:
        $ fragments += 1
        $ fragments_by[g] = True

    $ codec = "codec_after_day%d" % d
    if renpy.has_label(codec):
        call expression codec

    return


label finale:

    scene bg hall with fade

    if fragments >= 3:
        "Three fragments. The reliquary is warm under your hand, and the room is very quiet."
        menu:
            "Report to the Order":
                jump ending_report
            "Hide the truth":
                jump ending_hide

    elif fragments == 2:
        jump ending_two

    elif fragments == 1:
        jump ending_one

    else:
        jump ending_zero


label ending_report:
    "The Order gets its silence. You get a promotion, a new name, and a room with no mirrors."
    return

label ending_hide:
    "You break the Seal. The runes go out one by one, and somewhere in the mirror the Curator is still talking, and then he isn't."
    return

label ending_two:
    "The ritual fails halfway. One kingdom sleeps. The others wake to a world with a hole in it."
    return

label ending_one:
    "The Seal completes without you. The silence comes down like snow."
    return

label ending_zero:
    "The Seal completes without you. The last thing you see is the candle in the chapel, and three names carved into a niche, and one of them fresh."
    return
