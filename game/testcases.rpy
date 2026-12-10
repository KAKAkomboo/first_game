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
        click "you know her real name"
        advance until screen "day_card"
        assert eval fragments == 1

        # Day 2 — Mirelle (placeholder scene).
        click "Begin the day"
        click "Bond"
        click "Mirelle"
        advance until screen "action_menu"
        click "End the day"
        click "Say something true"
        advance until screen "day_card"
        assert eval fragments == 2

        # Day 3 — Karra (placeholder scene).
        click "Begin the day"
        click "Bond"
        click "Karra"
        advance until screen "action_menu"
        click "End the day"
        click "Say something true"

        # Finale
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
        assert "Mention the letter"

        click "Mention the letter"
        advance until screen "day_card"
        assert eval fragments == 1

    testcase failure_path:
        description "No bond, no fragments, the bad ending."

        click "Begin the day"
        click "End the day"
        click "A book of old poetry"
        advance until screen "choice"
        click "Skip the etiquette."
        advance until screen "day_card"

        click "Begin the day"
        click "End the day"
        click "Say nothing"
        advance until screen "day_card"

        click "Begin the day"
        click "End the day"
        click "Say nothing"
        advance until screen "main_menu"

    testcase explicit_build:
        description "The paid build continues after the fade."

        assert eval not explicit_content
        click id "dev_explicit"
        assert eval explicit_content

        click "Begin the day"
        click "Bond"
        click "Aelira"
        advance until screen "choice"
        click "Then I'll try to be worth reading."
        advance until screen "action_menu"
        click "End the day"
        click "you know her real name"
        advance until "This is a terrible idea."
        advance until screen "day_card"
        assert eval fragments == 1

    testcase languages:
        description "Switching EN -> ES -> EN updates the UI."

        click id "hud_language"
        click "Español"
        assert "Día" timeout 5

        click id "hud_language"
        click "English"
        assert "Day" timeout 5
