# Day 2 — morning, the incident, Codec 3, the three conversations, the chapel.
# From docs/script/day2.md (2.1–2.4, Codec 3).

label day2_opening:

    scene bg room with fade

    "You wake with the copied runes itching faintly on your forearm, like a word written in a language your skin is still learning."

    "{i}Aelira is already gone. The book is gone too. In its place, on the windowsill, a single silver pin — the kind a diplomat uses to hold a collar closed. No note. The note is the pin.{/i}"

    scene bg corridor with fade

    "In the corridor, the monastery is pretending nothing happened. The novices are pretending harder than anyone."

    "Brother Otham finds you before breakfast."

    otham "The Rite of Keeping is at midday. All three bearers present their fragments to the reliquary. It is a formality."

    "He pauses."

    otham "I dislike formality. It gives people ideas."

    you "You think someone will try something."

    otham "I think three armies are represented in my house by three very tired women, and one of them is not as tired as she looks."

    "He studies you."

    otham "You are the only one here who is not a bearer and not a novice. That makes you either the safest person in this monastery or the most dangerous."

    you "And which do you believe?"

    otham "I believe you will be in the hall at midday. That is enough for now."

    # Midday — the incident

    scene bg hall with fade

    "The hall of the truce has been rearranged. The table is gone; in its place, a low stone reliquary, open like a hand. Three shallow sockets wait for three fragments."

    "The banners have been taken down. That is the first thing that feels wrong."

    otham "The Rite of Keeping. Each bearer will place their fragment in the reliquary. The reliquary will hold it for the space of one breath. Then it will be returned. This is a promise, not a test."

    karra "(under her breath) Everything is a test."

    "Aelira goes first. She moves like a woman walking through a room she has already judged. The fragment leaves her hand — a shard of pale stone, veined with silver — and rests in the socket. The reliquary glows. One breath. She takes it back."

    "Then Mirelle."

    "She is calm in the way of people who have already decided how they will be treated. She sets her fragment down — a shard of warm amber, veined with gold — and folds her hands."

    "The reliquary glows."

    "Then it {i}screams{/i}."

    "The light turns white and wrong. The stone beneath the reliquary cracks in a long, clean line, and the amber fragment leaps — not falls, {i}leaps{/i} — out of the socket and skitters across the floor."

    "Everyone moves at once. Karra's axe is in her hand before the sound stops. Aelira has not moved at all, which is somehow worse."

    "Brother Otham kneels. In the cracked mechanism under the socket, he finds a small disc of blackened metal, stamped with a closed eye."

    "The Temple's seal."

    karra "(flat) Well."

    mirelle "(very quietly) That is not mine."

    karra "It has your god's eye on it."

    mirelle "It has my god's eye on {i}everything{/i}. That is what makes it a god."

    "Aelira picks up the disc with two fingers, turns it over, and looks at you — not at Otham, not at Mirelle. At you."

    aelira "Interesting. The cut is clean. Whoever made it knew exactly where the ward would break."

    otham "(rising) No one leaves the monastery. No one touches the reliquary. We will speak at dusk."

    "The room empties. Mirelle stays where she is, hands folded, amber fragment held against her chest like a child."

    "{i}You stay too.{/i}"

    # CODEC 3 — the slip

    scene bg corridor with fade

    "A mirror in the corridor fogs as you pass."

    curator "Temple steel. Temple seals. Temple manners."

    you "The ward was cut from the inside. A prayer-seal can't do that alone. Someone guided it."

    "A pause."

    curator "... Was it."

    you "You don't sound surprised."

    curator "I sound {i}bored{/i}. Three factions, one relic, a house full of knives. This is not a mystery, my instrument. This is a {i}schedule{/i}."

    you "Whose schedule?"

    curator "Yours, if you stop asking questions and start being useful. Two nights left. The priestess is upset. Upset people are honest. Go and be a comfort."

    "The mirror clears."

    "{i}Temple steel. Temple seals. And he knew the ward was cut before I said it.{/i}"

    return


# 2.3 — the three of them, as bond scenes.

label bond_day2_aelira:

    scene bg hall with fade
    show sprite aelira at girl_right

    "She is in the library, reading with the particular stillness of someone who has already finished the page."

    aelira "You're wondering whether I did it."

    you "I'm wondering why you looked at me."

    aelira "Because you looked at the cut, not the seal."

    "She turns a page."

    aelira "Amateurs look at the seal."
    show sprite aelira amused

    "She looks up."

    aelira "I am not an amateur, and neither are you. So. Who taught you to read a ward?"

    "{i}She is not accusing. She is measuring.{/i}"

    return


label bond_day2_karra:

    scene bg yard with fade
    show sprite karra at girl_right

    "She is in the yard, not hitting the post. That is the alarming part."

    karra "The priestess didn't do it."

    you "You were the first to accuse her."

    karra "I was the first to say it out loud. There's a difference."

    "She looks at the mountain."

    karra "Whoever cut that ward wanted us at each other's throats before the third night. I've been paid to steal things. You don't break the lock in front of the owner and leave your own sigil in the dust."

    you "Unless you want the owner blamed."

    "A slow look."

    karra "... Then you're not a thief. You're something worse."
    show sprite karra grin

    return


label bond_day2_mirelle:

    scene bg chapel with fade
    show sprite mirelle at girl_right

    "She is in the chapel, which is not a chapel — a round room with a hole in the roof and the sky coming through it."

    "She is not praying. She is sitting with her hands in her lap, watching the light move."

    mirelle "You can come in. God won't mind. He's been very patient with me."
    show sprite mirelle warm

    you "Are you all right?"

    mirelle "No."

    "A small, tired smile."
    show sprite mirelle tired

    mirelle "But I'm used to it."

    return


# 2.4 — the dusk meeting and the niche. Runs before the night prep screen.

label pre_night2:

    scene bg hall with fade

    "The dusk meeting is short and ugly. Otham rules that the Rite is suspended, the fragments remain with their bearers, and the Temple will be watched. Karra calls it a joke. Aelira says nothing and watches you. Mirelle accepts it with a bowed head that makes everyone uncomfortable."

    scene bg corridor with fade

    "Afterwards, she finds you in the corridor."

    show sprite mirelle at girl_right

    mirelle "I would like to show you something. It isn't a trap."

    "She hesitates."

    mirelle "It might be worse."

    scene bg chapel with fade
    show sprite mirelle tired at girl_right

    "{i}She leads you to the chapel. In the corner, behind a curtain, there is a small stone niche with three names carved into it. Two are worn. One is fresh.{/i}"
    scene cg mirelle_day with fade

    mirelle "My brother. He was nineteen. The Guild burned our village for the timber rights."

    "She touches the fresh name."

    mirelle "He took three days to die. I sat with him. I prayed for a miracle, and the Temple sent a mercy-brother instead, and he put my brother to sleep. Quiet. No pain."

    "She looks at you."
    scene bg chapel with fade
    show sprite mirelle tired at girl_right

    mirelle "I have never been able to decide whether that was the kindest thing I have ever seen or the worst."

    return


label night2_mirelle:

    scene bg chapel with fade
    show sprite mirelle at girl_right

    if prep_key == "both":
        you "I think it was both."
        mirelle "(soft) ... Yes. I think so too."

    elif prep_key == "world":
        you "And now you want to do it to the whole world."
        "A flare of anger, quickly mastered."
        show sprite mirelle tired
        mirelle "... You say it like a sin. It is a {i}choice{/i}. The Seal does not kill. It {i}rests{/i}. It gives people the quiet I could not give him."

    else:
        # prep_key == "brother"
        you "You're not trying to save the world. You're trying to apologise to your brother."
        "She goes very still."
        mirelle "... That was cruel."
        you "It was true."
        "A long breath."
        mirelle "... Yes. It was."

    "She looks at the niche for a while. Then she looks at you, and there is something new in her face — not anger. Hunger. The hunger of someone who has been certain for a very long time and is suddenly, terrifyingly, allowed to be tired."

    mirelle "I have been awake for six years. Did you know that? Not sleepless. {i}Awake{/i}. Afraid that if I close my eyes, I'll see him."

    "She steps closer."

    mirelle "Do you know what it is like to be touched by someone who is not afraid of you?"

    you "No."

    mirelle "(a shaky laugh) ... Liar."

    # Her room

    scene bg room with fade
    show sprite mirelle at girl_right

    "Her room is small and warm and smells of candle wax and dried herbs. There is a bed, a chair, a basin, and a great deal of nothing. She has not made herself at home because she does not expect to stay."

    "She closes the door and stands with her back to it."

    mirelle "I'm not good at this."

    you "At what?"

    mirelle "At wanting something for myself."

    "She looks down at her hands."

    mirelle "I'm very good at wanting things for other people. It's a professional skill."

    you "Then let's make an exception."

    mirelle "(she looks up) You're going to be gentle with me, aren't you."

    you "Would you prefer I wasn't?"

    mirelle "(a breath) ... No. God help me. No."

    "She crosses the room and takes your face in both hands, and kisses you like a woman setting down something heavy she has been carrying for years."

    # Resonance

    "Her habit is tied with a simple cord. It comes loose easily. Underneath, on her back, the runes are waiting — a long gold line down her spine, branching like a tree, like a wing, like something that grew in the dark and has never seen the sun."

    "She feels your hand there and shivers."

    mirelle "... Oh."

    you "Did you know?"

    mirelle "No. (her voice small) I've never — no one has ever —"

    "{i}She turns her head, trying to see, and you describe it to her: the line, the branches, the way it brightens when she breathes.{/i}"

    mirelle "(a broken little laugh) It's beautiful."

    you "So are you."

    mirelle "Don't."

    "She turns in your arms, eyes bright."

    mirelle "Don't say things you don't mean. I've had enough of pretty words from men who wanted something."

    menu:
        "Then I'll say something true instead.":
            $ tag("gallant")
            "She searches your face."
            mirelle "... Go on."

        "I want you. That's as true as I get.":
            $ tag("bold")
            "A sharp breath."
            mirelle "... At least it's honest."

        "I want the fragment. And I want you. I'm not going to pretend those are separate.":
            $ tag("manipulator")
            "She stares at you."
            mirelle "... That is the most honest thing anyone has said to me in six years."
            "She pulls you closer."
            mirelle "God forgive me."

    if ok:

        if explicit_content:
            call explicit_night2_mirelle
        else:
            scene cg mirelle_night with fade
            show overlay runes
            "The gold light climbs her spine and spills over her shoulders. She gasps against your mouth and holds on."

            mirelle "(breathless) It's — it's answering —"

            you "It answers to truth. Your truth."

            mirelle "(a shaky laugh) Then it's going to be very disappointed in me."

            "Later, when the light has settled and she is lying against you with her hair across your chest, she says it quietly, to the ceiling:"

            mirelle "I don't know if the Seal is mercy anymore. I don't know if I want to sleep."

            "She turns her head."

            mirelle "I don't know anything. You've made me not know anything."

            you "Good."

            mirelle "(a tired, real smile) ... Yes. Good."

            "{i}She traces the copied runes on your arm with one finger.{/i}"

            mirelle "Mirelle. That's my name. Not \"the priestess,\" not \"Sister Thorne.\" Mirelle."

            "The candle goes out. Somewhere outside, the mountain keeps breathing."
            scene bg room with fade

    else:

        "The light rises — then falters, like a candle in a draft, and sinks back into her skin."

        mirelle "(very quietly) ... It doesn't believe me."

        you "It believes you. That's the problem."

        "She sits up, drawing the sheet around herself, and her voice is steady in a way that is worse than crying."

        mirelle "I meant it. Every word. And it still wasn't enough."

        "She looks at you."

        mirelle "What does that make me?"

        you "Human."

        mirelle "(a small, broken laugh) ... That's not a comfort."

        "She reaches for her habit, and then stops, and says, almost angrily:"

        mirelle "Mirelle. My name is Mirelle. If you're going to carry something of mine out of this room, carry that."

    return


label codec_after_day2:

    curator "Two nights. One fragment and a broken reliquary. You're behind schedule."

    you "The ward that broke today was cut with a whisper-cut."

    "Silence."

    you "That's an Order technique. So either we have a second agent in this monastery, or —"

    curator "(smoothly) Or the Temple has learned things it should not have. Which is why you are there, my instrument. To find out."

    "A pause."

    curator "Two nights. Don't disappoint me."

    "The mirror clears."

    "{i}He didn't deny it. He didn't deny any of it.{/i}"

    return
