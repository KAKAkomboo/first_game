# Karra Vosk — day 1 meeting.
# From docs/script/day1.md (1.4).

label bond_day1_karra:

    scene bg yard with fade
    show sprite karra at girl_right

    "She is in the training yard, in the rain, hitting a post with an axe because the post deserves it."

    "Tall and broad, one temple shaved, a thick braid down her back, leather and fur that has been repaired more often than replaced. The axe has a name. You can tell by the way she checks it afterwards."

    karra "You're the one in the black coat."

    you "I'm surprised you noticed. You seemed busy with the post."

    karra "The post doesn't lie. (she turns) You do. It's in your walk."

    you "What's wrong with my walk?"

    karra "Nothing. That's the problem. Nobody walks that quiet unless they've practised."

    "She closes the distance without hurrying — the way a big animal moves when it knows it does not need to charge."

    karra "You're standing in the rain to watch me work. Either you want something, or you've never seen a woman hold an axe before."

    you "Which is worse?"

    "A slow, flat smile."
    show sprite karra grin

    karra "The first one."

    "She reaches out and takes the lapel of your coat between two fingers, wipes the rain off it with her thumb — and then, deliberately, drags that thumb along your jaw to the corner of your mouth."

    karra "There. Now you look less like a rumour."

    menu:
        "Then I'll try to be transparent.":
            $ tag("gallant")
            "She snorts."
            karra "Transparent. You. Right."
            show sprite karra grin

        "You could always try hitting me instead of the post. See if I lie.":
            $ tag("bold")
            "A slow grin. Her hand is still at your jaw."
            karra "... I like that. Don't do it again."
            show sprite karra grin

        "Whoever paid you — did they tell you what happens to hired hands when the job is done?":
            $ tag("manipulator")
            "The grin is gone. She steps back, and the cold comes in where she was standing."
            karra "... Now why would you go and say a thing like that."
            show sprite karra flat

    "She turns away. Then, without looking at you:"

    karra "I'm here because someone paid me. Not because I believe in peace, or sleep, or whatever the banners are selling. You want to know what I believe? I believe a person should be able to look at what they're buying before they pay for it."

    return
