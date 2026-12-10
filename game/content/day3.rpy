# Day 3 — the last day, the tube, the three conversations, the third midnight.
# From docs/script/day3.md (3.1–3.4, 3.6, 3.7).

label day3_opening:

    scene bg hall with fade

    "The monastery wakes early and badly. The novices move in pairs. The steam smells of iron and something burnt."

    "Brother Otham stands in the hall with the cracked reliquary at his feet like a dead animal."

    otham "The ritual is at midnight. All three fragments must be presented."

    "He looks at you."

    otham "I have been host of this truce for nine days and I have not slept for six. If you know something, Whisper, now is the time to be useful."

    you "I'm working on it."

    otham "Everyone is working on something."

    "He turns away."

    otham "At midnight, we will see what."

    # 3.2 — Aelira and the brass tube

    scene bg corridor with fade

    "She finds you in the corridor, takes your wrist without a word, and pulls you into the linen closet."

    "The linen closet. Of course. The one room in the monastery with no mirrors."

    show sprite aelira unguarded at girl_right

    aelira "I found your colleague."

    you "My what."

    aelira "The novice who cut the ward. He was very good."

    "She holds up a narrow brass tube."

    aelira "He was not good enough. This was in his sleeve."

    "She opens the tube and tips a curl of paper into your palm. The cipher is small and neat and familiar — the Order's hand. You have written in it yourself."

    aelira "I have been carrying that since dawn."

    "She watches your face."

    aelira "I wanted to see what you would do with the priestess. With the orc. With me."

    you "And what did you see?"

    aelira "A man who is very good at being used."

    "She takes the paper back and folds it into her sleeve."

    aelira "You have until midnight to decide whose instrument you are."

    "She opens the door, then pauses."

    aelira "For the record — I am hoping for a selfish answer."

    hide sprite aelira

    return


label bond_day3_aelira:

    scene bg corridor with fade
    show sprite aelira unguarded at girl_right

    "She is waiting where the corridor turns, as if she has been there long enough to deny it."

    aelira "You've been thinking."

    you "I've been working."

    aelira "Same thing, for you."

    "She looks at the window, at the steam, at anything but your face."

    aelira "At midnight I will put a piece of the end of the world on a table and let a room full of people decide what I am."

    you "And what are you?"

    aelira "Tired. (a beat) Curious. Badly in need of a better employer."

    menu:
        "Then let me be the one who asks what you want, for once.":
            $ tag("gallant")
            aelira "Careful. That is almost a kind question."
            "Her mouth curves."
            show sprite aelira amused
            aelira "I might answer it."

        "You could stop performing. Just for one evening.":
            $ tag("bold")
            "A sharp, surprised breath."
            aelira "You first."
            "She says it like a challenge, and does not look away."

        "Whatever I decide, you'll have your answer by midnight. That's more than the Guild ever gave you.":
            $ tag("manipulator")
            "A long pause."
            aelira "... True. And neatly done."
            "She straightens your collar, deliberately, and does not step back."

    return


label bond_day3_karra:

    scene cg karra_day with fade

    "She is not hitting the post. She is sitting on the low wall with the axe across her knees, watching the gate."

    scene bg yard with fade
    show sprite karra at girl_right

    karra "Someone paid the kitchen boys to be elsewhere last night. Two of them. Good coin."

    "She looks at you."

    karra "You know what I do when someone tries to buy my silence? I ask them who else they bought."

    you "And what did they say?"

    karra "A man in a black coat."

    "A beat."

    karra "Funny. You're the only man in a black coat I've seen in nine days."

    menu:
        "I was with Mirelle last night. You can ask her.":
            $ tag("gallant")
            karra "I did."
            "Flat."
            karra "She went very red and said it wasn't her business to say."
            "She stands."
            karra "I'm not accusing you. I'm telling you that I know a bought man when I see one, because I've been one."

        "Then you know I can't answer that.":
            $ tag("bold")
            "A slow nod."
            karra "No. But you can decide not to lie about it."

        "Whoever's buying silence is buying it from everyone. Including you.":
            $ tag("manipulator")
            "Her jaw tightens."
            show sprite karra flat
            karra "... Careful. That's the second time you've implied I'm for sale. There won't be a third."

    return


label bond_day3_mirelle:

    scene bg chapel with fade
    show sprite mirelle at girl_right

    "She is in the chapel, but she is not sitting with her hands folded. She is standing at the niche with the three names, and she has brought a candle for each."

    mirelle "I keep waiting to feel guilty about last night."

    "She lights the third candle."

    mirelle "It hasn't come."

    "She looks at you."

    mirelle "That frightens me more than the Seal."

    you "Why?"

    mirelle "Because if I can be happy, then the Seal isn't mercy. It's just — sleep. And I've been telling myself it was mercy for six years."

    "A small, tired smile."
    show sprite mirelle warm

    mirelle "You've ruined a very good story."

    you "I'm sorry."

    mirelle "Don't be."

    "She touches your sleeve, briefly."

    mirelle "Whatever happens at midnight — I'll stand where you stand. Within reason. I'm still a priestess."

    return


label night3_karra:

    scene bg bath with fade
    show sprite karra at girl_right

    "The bath-house is older than the monastery. The springs come up through a crack in the floor and steam the whole room into a shape you can't quite focus on."

    "Karra is already in the water, braid pinned up, axe leaning against the wall where she can reach it."

    karra "You're late."

    you "I was deciding what to bring."

    "A flat look."

    karra "And?"

    "She doesn't move to cover herself. She doesn't need to. She watches you the way she watched the post — looking for the flaw."

    if prep_key == "truth":

        you "The truth. All of it."

        "A long silence. Then she nods once."

        karra "... Get in the water. You're not telling me that standing up."

        # The truth

        you "The Order sent me to take all three fragments. The ward was cut by one of ours. The Temple was the decoy."

        "The steam moves between you. She doesn't look away."

        karra "Say the rest."

        you "I was going to use all three of you. That was the mission."

        karra "And now?"

        you "Now I'm telling you, which wasn't part of the mission."

        "She is silent for a long time. Then she laughs — one short, hard sound, with no humour in it at all."

        karra "You know what the worst thing is? I believe you."

        "She shakes her head."

        karra "I've been bought and sold my whole life, and the first man who tells me the truth about it is the one doing the buying."

        you "I know."

        karra "Do you."

        "She reaches out and takes your jaw in her hand, not gently."

        karra "Then here's my price. You don't get to be sorry at me. You get to be {i}honest{/i} at me. Every time. Even when it costs you."

        you "That's a hard price."

        karra "I'm not a soft woman."

    elif prep_key == "promise":

        you "A promise. After midnight, everything."

        "She considers it."

        karra "... Promises are cheap. But you're not, are you."

        "She jerks her chin at the water."

        karra "Get in."

        "You get in. The water is hot enough to make the truth feel possible."

        karra "After midnight, then. And if the promise turns out to be a story, I'll know."

        you "You will."

        karra "Good. Say it like you mean it."

    elif prep_key == "intel":

        you "The kitchen boys weren't the only ones bought. I know who paid them, and I know who paid the man who cut the ward."

        "The water stills around her."

        karra "Say the name."

        you "The Order of Whisper. My Order. The instructions came in my own hand."

        karra "Why tell me?"

        you "Because you're the only person in this monastery who'd rather have the truth than a comfortable lie."

        "A long, hard look. Then her mouth moves — not quite a smile."

        karra "You're either the worst spy I've ever met or the best one. Get in the water before I decide which."

    else:

        # prep_key == "lie"
        you "A story. A good one."

        "She watches you for a heartbeat too long."

        karra "... Get in the water. And don't use that voice on me."

        "The runes never even surface."

    # Resonance

    if prep_key != "lie":

        "The runes surface along her shoulder — not delicate, like Aelira's, or branching, like Mirelle's. Karra's are broad and brutal, like brands, running from her collarbone down her arm to the wrist that holds the axe."

        "She looks at them and grins, and it is the first wholly unguarded expression you have seen on her."
        show sprite karra grin

        karra "Well. Look at that."

        you "Does it hurt?"

        karra "No. Feels like being {i}seen{/i}."

        "She looks at you."

        karra "I've had worse."

        "She pulls you into the water, and the steam closes over both of you."

    if ok:

        karra "You could have just asked, you know."

        you "Would you have said yes?"

        "A slow grin."

        karra "I'm saying yes now. Don't make me repeat myself."

        if explicit_content:
            call explicit_night3_karra
        else:
            scene cg karra_night with fade
            show overlay runes
            "The runes burn bright along her arm, and the steam takes the rest of the night."
            scene bg bath with fade

    else:

        "The runes flicker at her shoulder — then sink, like a tide going out."
        show sprite karra flat

        "She looks at her arm, then at you."

        karra "... Huh."

        you "I can explain —"

        karra "Don't."

        "She steps back, and the water between you goes cold."

        karra "I know what a man looks like when he's deciding how much to tell me. I've seen it my whole life."

        "She climbs out. Takes the axe. At the door:"

        karra "Karra. That's my name. Remember it the next time you lie to someone who trusted you."

    return
