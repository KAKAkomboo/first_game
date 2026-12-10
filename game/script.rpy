# M0 — entry point. Placeholder scenes only.
# The real script lives in docs/script/ and is wired in during M1.

label start:

    $ quick_menu = True
    scene bg hall with fade

    $ renpy.say(None, _("M0 build. Placeholder text only. Real scenes are in docs/script."))

    otham "(stub) Seventy-two hours. Three fragments. No blood in this house."

    show sprite aelira at girl_right
    aelira "(stub) You're the one they sent to steal from us."
    hide sprite aelira

    show sprite mirelle at girl_right
    mirelle "(stub) Your pulse is fast."
    hide sprite mirelle

    show sprite karra at girl_right
    karra "(stub) You walk too quiet. Nobody walks that quiet unless they've practised."
    hide sprite karra

    jump day_loop
