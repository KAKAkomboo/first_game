# M0 — functional UI. Real redesign (M3) replaces these skins, not the logic.

screen day_hud():
    zorder 100

    frame:
        xalign 0.0
        yalign 0.0
        padding (18, 12)
        background "#0d1117cc"

        hbox:
            spacing 22
            text ("%s %d" % (_("Day"), day)) size 22
            text ("%s: %d" % (_("Actions"), actions_left)) size 22
            text ("%s: %d" % (_("Energy"), energy)) size 22
            text ("%s: %d" % (_("Reagents"), reagents)) size 22
            text ("%s: %d" % (_("Fragments"), fragments)) size 22

    frame:
        xalign 1.0
        yalign 0.0
        padding (14, 10)
        background "#0d1117cc"

        hbox:
            spacing 16
            textbutton _("Save") action ShowMenu("save") id "hud_save"
            textbutton _("Load") action ShowMenu("load") id "hud_load"
            textbutton _("Language") action Show("language_select") id "hud_language"
            textbutton _("Menu") action ShowMenu("preferences") id "hud_menu"

    if config.developer:
        frame:
            xalign 0.5
            yalign 1.0
            padding (12, 6)
            background "#0d111799"

            hbox:
                spacing 12
                textbutton ("Explicit: %s" % ("ON" if explicit_content else "OFF")) action ToggleVariable("explicit_content") id "dev_explicit"
                text ("DEV" + "  |  " + "%s: %s" % ("Style", dominant_tag())) size 18


screen day_card():
    frame:
        xalign 0.5
        yalign 0.42
        padding (44, 34)
        background "#0d1117ee"

        vbox:
            spacing 12
            text ("%s %d" % (_("Day"), day)) size 44
            text _("72 hours. Three fragments. Choose your three actions.") size 22
            null height 8
            text ("%s: %d / %d" % (_("Energy"), energy, MAX_ENERGY)) size 22
            text ("%s: %d" % (_("Reagents"), reagents)) size 22
            null height 12
            textbutton _("Begin the day") action Return()


screen action_menu():
    frame:
        xalign 0.5
        yalign 0.5
        padding (40, 30)
        background "#0d1117ee"

        vbox:
            spacing 10
            text ("%s (%d)" % (_("Choose an action"), actions_left)) size 34
            null height 6

            textbutton ("%s  - %d %s" % (_("Bond"), ACTION_COST["bond"], _("energy"))) action Return("bond") sensitive can_act("bond")
            textbutton ("%s  - %d %s" % (_("Recon"), ACTION_COST["recon"], _("energy"))) action Return("recon") sensitive can_act("recon")
            textbutton ("%s  - %d %s" % (_("Alchemy"), ACTION_COST["alchemy"], _("energy"))) action Return("alchemy") sensitive can_act("alchemy")
            textbutton ("%s  - %d %s" % (_("Observe"), ACTION_COST["observe"], _("energy"))) action Return("observe") sensitive can_act("observe")
            textbutton ("%s  - %d %s" % (_("Rest"), ACTION_COST["rest"], _("energy"))) action Return("rest") sensitive can_act("rest")

            null height 12
            textbutton _("End the day") action Return("endday")
            text _("Unused actions are lost.") size 18


screen pick_girl(mode):
    frame:
        xalign 0.5
        yalign 0.5
        padding (40, 30)
        background "#0d1117ee"

        vbox:
            spacing 10
            if mode == "bond":
                text _("Spend time with...") size 34
            else:
                text _("Gather intel on...") size 34

            null height 6

            for key in NIGHT_ORDER:
                if mode != "bond" or not bonded_today[key]:
                    textbutton ("%s   -   %s %d / %s %d" % (GIRLS[key]["name"], _("Time"), affection[key], _("Intel"), intel[key])) action Return(key)

            null height 12
            textbutton _("Back") action Return(None)


screen night_prep(g):
    $ gn = GIRLS[g]["name"]

    frame:
        xalign 0.5
        yalign 0.5
        padding (40, 30)
        background "#0d1117ee"

        vbox:
            spacing 10
            text ("%s: %s" % (_("Night"), gn)) size 36
            text _("One choice before midnight.") size 20
            null height 6

            if day == 1:
                text _("The first night belongs to the Guild. She has taken the eastern room, the one that looks at the mountain.") size 18
            elif day == 2:
                text _("She showed you the niche and the fresh name. The question is what you do with it.") size 18
            else:
                text _("The third night belongs to the Clans. The bath-house, where there are no weapons in reach.") size 18

            text ("%s %d  ·  %s %d" % (_("Time"), affection[g], _("Intel"), intel[g])) size 22
            text (_("Need %d points. At least one must come from time together.") % NIGHT_GOAL) size 18
            null height 10

            if day == 1:
                textbutton ("%s  +1" % _("A book of old poetry")) action Return("book")
                textbutton ("%s  +1" % _("A bottle of plum wine")) action Return("wine")
                textbutton ("%s  +2" % _("The truth — you know her real name")) action Return("name")
                if intel[g] >= 2:
                    textbutton ("%s  +2" % _("Mention the letter she burned this morning")) action Return("letter")

            elif day == 2:
                textbutton ("%s  +2" % _("It was both. The mercy and the crime.")) action Return("both")
                textbutton ("%s  +1" % _("And now you want to do it to the whole world.")) action Return("world")
                textbutton ("%s  +2" % _("You're trying to apologise to your brother.")) action Return("brother")

            else:
                textbutton ("%s  +2" % _("Your honesty — the whole truth about the Order")) action Return("truth")
                textbutton ("%s  +1" % _("A promise to tell her everything after midnight")) action Return("promise")
                if intel[g] >= 2:
                    textbutton ("%s  +2" % _("Tell her who paid the kitchen boys")) action Return("intel")
                textbutton ("%s  +0" % _("A lie that sounds like the truth")) action Return("lie")


screen language_select():
    modal True

    frame:
        xalign 0.5
        yalign 0.5
        padding (40, 30)
        background "#0d1117ee"

        vbox:
            spacing 10
            text _("Language") size 34
            null height 6
            textbutton "English" action [Function(renpy.change_language, None), Hide("language_select")]
            textbutton "Español" action [Function(renpy.change_language, "spanish"), Hide("language_select")]
            textbutton "Português (BR)" action [Function(renpy.change_language, "portuguese"), Hide("language_select")]
            null height 10
            textbutton _("Back") action Hide("language_select")
