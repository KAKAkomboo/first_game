# Day loop, night dispatch, finale.

label day_loop:

    if day > 3:
        jump finale

    $ start_day()
    $ opening = "day%d_opening" % day
    if renpy.has_label(opening):
        call expression opening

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
    $ pre = "pre_night%d" % day
    if renpy.has_label(pre):
        call expression pre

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

    "The hall of the truce. The reliquary is repaired as well as it can be. Otham stands at the head of the table. The three bearers stand at their banners."

    "Aelira arrives last. She is carrying a brass tube."

    show sprite aelira at girl_right

    aelira "Before the ritual — a correction."

    "She sets the tube on the table and lets the paper uncurl. The Order's cipher. Every eye in the room turns to you."

    aelira "The ward was cut by an agent of the Order of Whisper. I have the man who did it in the wine cellar, and I have his instructions."

    "She looks at you."

    aelira "I am sorry. I would have preferred to be wrong."

    mirelle "(very quietly) ... Whisper."

    karra "(her hand on the axe) Say it isn't true."

    hide sprite aelira

    "The mirror on the wall fogs over."

    curator "(through the mirror, warm and delighted) Ah. The instrument's little hour."

    you "You did this."

    curator "I {i}arranged{/i} this. There is a difference."

    "The fog brightens."

    curator "Did you think the Order wanted peace? Peace is a market with too many sellers. The Seal gives us one buyer and a very long silence."

    otham "(pale) You are confessing."

    curator "I am {i}explaining{/i}."

    curator "(to you) Three fragments, my dear. You have done well. Bring them home, and you will be forgiven for all of this tedious sentiment."

    "The candlelight steadies. The room waits."

    aelira "(to you, quietly) Choose."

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

    "You place the fragments in the reliquary. The runes rise, and the Seal obeys."

    "The Order gets its silence. You get a promotion, a new name, and a room with no mirrors."

    "Some nights you wake with the taste of plum wine and the memory of a woman saying your codename like it was the last word she had. Some nights you don't wake at all."

    "The kingdoms sleep. The war ends. Nobody wins."

    return


label ending_hide:

    "You place the fragments in the reliquary — and then you break it."

    "The Seal cracks like ice on a spring river. The runes go out one by one. Somewhere in the mirror, the Curator is still talking, and then he isn't."

    "The Order will come for you. The Guild will deny everything. The Temple will call it a miracle, and the Clans will call it a good trade."

    "You leave the monastery at dawn with three women who have very different reasons to hate you, and none of them are holding a knife. Yet."

    return


label ending_two:

    "The ritual fails halfway. Two fragments burn out; the third goes dark."

    "One kingdom sleeps. The others wake to a world with a hole in it. The Order disowns you. The Curator's mirror is empty."

    "You spend the rest of your life looking for a way to undo a mercy, and every spring, the steam smells of iron."

    return


label ending_one:

    "The Seal completes without you. The silence comes down like snow."

    "The last thing you see is the candle in the chapel, and three names carved into a niche, and one of them fresh. Then even that is quiet."

    "Somewhere, very far away, a mirror fogs over, and a voice says: “Well. That's disappointing.”"

    return


label ending_zero:

    "The Seal completes without you. The silence comes down like snow."

    "The last thing you see is the candle in the chapel, and three names carved into a niche, and one of them fresh. Then even that is quiet."

    "Somewhere, very far away, a mirror fogs over, and a voice says: “Well. That's disappointing.”"

    return
