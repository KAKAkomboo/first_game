# Smoke tests. Run:
#   renpy.exe <project> test m0

testsuite m0:

    setup:
        # A failed run can leave the game mid-scene, in Spanish, or in the paid build.
        $ renpy.change_language(None)
        $ explicit_content = False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        skip until screen "main_menu" timeout 30
        click id "mainmenu_start"
        advance until screen "day_card"

    testcase happy_path:
        description "Three days, all fragments, report ending."

        # Day 1 — Aelira, scripted scene, then the truth at night.
        click "Begin the day"
        click "Bond"
        click "Aelira"
        advance until screen "choice"
        click "Then I'll try to be worth reading."
        advance until screen "action_menu"
        click "End the day"
        advance until screen "night_prep"
        click "you know her real name"
        advance until screen "day_card"
        assert eval fragments == 1

        # Day 2 — Mirelle, the incident, the chapel.
        click "Begin the day"
        click "Bond"
        click "Mirelle"
        advance until screen "action_menu"
        click "End the day"
        advance until screen "night_prep"
        click "It was both"
        advance until screen "choice"
        click "Then I'll say something true instead."
        advance until screen "day_card"
        assert eval fragments == 2

        # Day 3 — Karra, the tube, the bath-house.
        click "Begin the day"
        click "Bond"
        click "Karra"
        advance until screen "choice"
        click "Then you know I can't answer that."
        advance until screen "action_menu"
        click "End the day"
        advance until screen "night_prep"
        click "Your honesty"
        advance until screen "choice"
        click "Report to the Order"
        advance until screen "main_menu"

    testcase recon_path:
        description "Intel unlocks the letter option, and the letter wins the night."

        click "Begin the day"
        click "Recon"
        click "Aelira"
        click "Recon"
        click "Aelira"
        click "End the day"
        advance until screen "night_prep"
        assert "Mention the letter"

        click "Mention the letter"
        advance until screen "day_card"
        assert eval fragments == 1

    testcase failure_path:
        description "No bond, no fragments, the bad ending."

        click "Begin the day"
        click "End the day"
        advance until screen "night_prep"
        click "A book of old poetry"
        advance until screen "choice"
        click "Skip the etiquette."
        advance until screen "day_card"

        click "Begin the day"
        click "End the day"
        advance until screen "night_prep"
        click "And now you want to do it to the whole world."
        advance until screen "choice"
        click "Then I'll say something true instead."
        advance until screen "day_card"

        click "Begin the day"
        click "End the day"
        advance until screen "night_prep"
        click "A lie that sounds like the truth"
        advance until screen "main_menu"

    testcase explicit_build:
        description "The paid build continues after the fade on all three nights."

        assert eval not explicit_content
        click id "dev_explicit"
        assert eval explicit_content

        # Night 1
        click "Begin the day"
        click "Bond"
        click "Aelira"
        advance until screen "choice"
        click "Then I'll try to be worth reading."
        advance until screen "action_menu"
        click "End the day"
        advance until screen "night_prep"
        click "you know her real name"
        advance until "This is a terrible idea."
        advance until screen "day_card"
        assert eval fragments == 1

        # Night 2
        click "Begin the day"
        click "Bond"
        click "Mirelle"
        advance until screen "action_menu"
        click "End the day"
        advance until screen "night_prep"
        click "It was both"
        advance until screen "choice"
        click "Then I'll say something true instead."
        advance until "The silence is worse than the cold."
        advance until screen "day_card"
        assert eval fragments == 2

        # Night 3
        click "Begin the day"
        click "Bond"
        click "Karra"
        advance until screen "choice"
        click "Then you know I can't answer that."
        advance until screen "action_menu"
        click "End the day"
        advance until screen "night_prep"
        click "Your honesty"
        advance until "They had a good life."
        advance until screen "choice"
        click "Hide the truth"
        advance until screen "main_menu"

    testcase languages:
        description "Switching EN -> ES -> EN updates the UI."

        click id "hud_language"
        click "Español"
        assert "Día" timeout 5

        click id "hud_language"
        click "English"
        assert "Day" timeout 5

    testcase art_manifest:
        description "Every asset in art/manifest.csv is registered (or safely falls back to a placeholder)."

        assert eval len(ART_ASSETS) == 27
        assert eval renpy.has_image("bg hall")
        assert eval renpy.has_image("sprite aelira amused")
        assert eval renpy.has_image("cg mirelle_explicit")
        assert eval renpy.has_image("overlay runes")
