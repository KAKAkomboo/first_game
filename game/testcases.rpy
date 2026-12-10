# M0 smoke tests. Run:
#   renpy.exe <project> test m0

testsuite m0:

    setup:
        # A failed run can leave the game mid-scene or in Spanish. Start clean.
        $ renpy.change_language(None)

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        skip until screen "main_menu" timeout 30
        click id "mainmenu_start"
        advance until screen "day_card"

    testcase happy_path:
        description "Three days, all fragments, report ending."

        # Day 1 — Aelira
        click "Begin the day"
        click "Bond"
        click "Aelira"
        click "Bond"
        click "Aelira"
        click "End the day"
        click "Say something true"
        advance until screen "day_card"
        assert eval fragments == 1

        # Day 2 — Mirelle
        click "Begin the day"
        click "Bond"
        click "Mirelle"
        click "Bond"
        click "Mirelle"
        click "End the day"
        click "Say something true"
        advance until screen "day_card"
        assert eval fragments == 2

        # Day 3 — Karra
        click "Begin the day"
        click "Bond"
        click "Karra"
        click "Bond"
        click "Karra"
        click "End the day"
        click "Say something true"

        # Finale
        advance until screen "choice"
        assert eval fragments == 3
        click "Report to the Order"
        advance until screen "main_menu"

    testcase recon_path:
        description "A night won by intel instead of time."

        click "Begin the day"
        click "Bond"
        click "Aelira"
        click "Recon"
        click "Aelira"
        click "End the day"
        click "Say nothing"
        advance until screen "day_card"
        assert eval fragments == 1

    testcase failure_path:
        description "No actions, no fragments, the bad ending."

        click "Begin the day"
        click "End the day"
        click "Say nothing"
        advance until screen "day_card"

        click "Begin the day"
        click "End the day"
        click "Say nothing"
        advance until screen "day_card"

        click "Begin the day"
        click "End the day"
        click "Say nothing"

        advance until screen "main_menu"

    testcase languages:
        description "Switching EN -> ES -> EN updates the UI."

        click id "hud_language"
        click "Español"
        assert "Día" timeout 5

        click id "hud_language"
        click "English"
        assert "Day" timeout 5
