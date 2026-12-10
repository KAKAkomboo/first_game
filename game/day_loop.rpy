# M0 — day loop and nights.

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

        elif picked in ("bond", "recon"):
            call screen pick_girl(picked)
            $ target = _return
            if target:
                $ do_action(picked, target)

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

    scene bg night with fade
    $ renpy.show("sprite " + g, at_list=[girl_right], tag="girl")

    if config.developer:
        $ renpy.say(None, "[[DEV] %s — time %d, intel %d, need %d (min time %d)" % (GIRLS[g]["name"], affection[g], intel[g], NIGHT_GOAL, MIN_BOND))

    $ ok = night_success(g)

    if ok:
        $ fragments += 1
        $ fragments_by[g] = True
        $ renpy.say(GIRL_CHARS[g], _("(stub) The runes surface. The fragment is copied."))
    else:
        $ renpy.say(GIRL_CHARS[g], _("(stub) The runes fade. It wasn't enough."))

    $ renpy.say(GIRL_CHARS[g], _("(stub) %s. That's my name.") % GIRLS[g]["name"])

    $ renpy.hide("girl")
    call codec_stub(g, ok)

    return


label codec_stub(g, ok):

    if ok:
        curator "(stub) One fragment. Good. Do try not to enjoy it."
    else:
        curator "(stub) Empty hands. How disappointing. For both of us."

    return


label finale:

    scene bg hall with fade

    $ d = dominant_tag()
    $ renpy.say(None, _("(stub) Fragments collected: %d. Style: %s.") % (fragments, d))

    if fragments >= 3:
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
    $ renpy.say(None, _("(stub) Ending A: the Order gets its silence."))
    return

label ending_hide:
    $ renpy.say(None, _("(stub) Ending B: you break the Seal and run."))
    return

label ending_two:
    $ renpy.say(None, _("(stub) Ending C: one kingdom sleeps."))
    return

label ending_one:
    $ renpy.say(None, _("(stub) Ending D: the silence comes down like snow."))
    return

label ending_zero:
    $ renpy.say(None, _("(stub) Ending D: nobody wakes."))
    return
