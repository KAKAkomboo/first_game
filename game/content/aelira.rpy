# Aelira Vane — day 1 meeting, night 1, codec.
# From docs/script/day1.md (1.2, 1.6, Codec 2).

label bond_day1_aelira:

    scene bg steam with fade
    show sprite aelira at girl_right

    "She is standing where the steam is thickest, as if she arranged the mist herself and is waiting to see whether you notice."

    "Tall. Silver hair pinned so tightly that not one strand escapes the discipline of it. A high collar of teal and silver, runes stitched small enough to be a secret."

    "She does not offer her hand. She takes yours."

    "Her fingers are cool and certain. She turns your palm up, studies it like a page she has been asked to translate, and holds it a moment longer than reading requires."

    aelira "You're the one they sent to steal from us."

    "{i}Not a question. Not even an accusation. A fact, placed on the table like a knife at dinner.{/i}"

    you "That's a strange way to say hello."

    aelira "It's the efficient way. You'll find I'm rarely anything else."

    "She lets go of your hand — slowly, fingertip by fingertip, and the cool of her touch stays on your skin after she does."

    you "And what do they call you, when they're being efficient?"

    aelira "Vespera Shade. Though I suspect you already knew that, and I suspect you know it isn't my name."

    "She steps closer, close enough that you can see the silver thread of a repaired seam at her collar, close enough that the steam between you has nowhere to go."
    scene cg aelira_day with fade

    aelira "Don't look so alarmed. I read people the way you read a room. It's the same skill. Only I don't have to touch anyone."

    "{i}A lie. She touched you on purpose.{/i}"
    scene bg steam with fade
    show sprite aelira at girl_right

    menu:
        "Then I'll try to be worth reading.":
            $ tag("gallant")
            aelira "Flattery. Cheap, but honest in its way."
            "Her gaze drops to your mouth and returns."
            aelira "I'll allow it."
            show sprite aelira amused

        "You could just tell me what you want and save us both the theatre.":
            $ tag("bold")
            aelira "I could. But then you'd stop performing —"
            "She tilts her head."
            aelira "— and I'd have nothing to watch."
            show sprite aelira amused

        "What I want is to know what the Guild is afraid of. You're afraid of something. It's in your shoulders.":
            $ tag("manipulator")
            "A pause, one heartbeat too long."
            aelira "(softer) ... Careful. That was almost clever."
            "She straightens your collar, deliberately, and does not step back."
            aelira "Almost."
            show sprite aelira unguarded

    return


label night1_aelira:

    scene bg room with fade
    show sprite aelira at girl_right

    "The door is already open."

    "She is sitting by the window, candle unlit, silver hair down for the first time. Without the collar she looks younger and considerably more dangerous. Her robe is thin, belted once, and she has not bothered to pretend it is for warmth."

    aelira "You took your time."

    you "I was deciding what to bring."

    aelira "And what did you decide?"

    "{i}She doesn't look at what's in your hands. She looks at your face, the way a duelist looks at a wrist.{/i}"

    if prep_key == "book":
        aelira "You brought poetry. To a spy."
        "She takes it, opens it at random, reads a line, and her mouth curves."
        aelira "... You have read this one."

    elif prep_key == "wine":
        aelira "Wine. How mercenary of you."
        "She pulls the cork with her teeth, drinks, and holds the bottle out to you."
        aelira "I'm almost touched."

    elif prep_key == "name":
        aelira "... You know my name."
        "A long pause. Her voice drops."
        aelira "Say it."
        you "Aelira."
        "The mountain breathes outside the window. She closes her eyes for one second — just one — and when she opens them something behind the discipline has moved."
        aelira "Nobody has said it in eleven years. They say \"Shade,\" or \"the Guild's voice,\" or \"that elf.\""
        "She sets the book down without looking at it."
        aelira "Say it again and I'll have to kill you. Or kiss you. The Guild's etiquette is unclear on the order."

    else:
        # prep_key == "letter"
        aelira "... The letter you burned this morning."
        "She goes very still."
        aelira "Who told you that."
        you "Nobody. You did. Just now."

    if prep_key == "book" or prep_key == "wine":
        menu:
            "Then I'll say it once more and let you decide.":
                $ tag("gallant")
                aelira "(soft) ... You're better at this than they told me."

            "Skip the etiquette.":
                $ tag("bold")
                "A sharp breath. She rises."
                aelira "... You are {i}impossible{/i}."

            "You didn't burn that letter because it was harmless. You burned it because it was from your own Guild, and it told you to let me win." if intel["aelira"] >= 2:
                $ tag("manipulator")
                "She is very still."
                aelira "... Who told you that."
                you "Nobody. You did. Just now."

    "She laughs — one short, surprised sound, like a glass cracking."

    aelira "Eleven years of masks, and a man in a black coat reads me in a corridor."

    "She crosses the room. Not fast. Fast would be a retreat. She stops close enough that you can feel the warmth coming off her, close enough that the thin robe is doing very little work."

    aelira "Here is the part where you say something clever."

    you "And here is the part where you stop me."

    aelira "(a breath of a laugh) No. Here is the part where I don't."

    "Her hand finds your chest. Flat, warm, certain. She holds it there long enough to feel your heartbeat change, and her eyes say she felt it."

    aelira "You're nervous."

    you "I'm professional."

    aelira "You're {i}both{/i}."

    "Her fingers curl into the cloth."

    aelira "I find that unforgivably attractive."
    show sprite aelira unguarded

    # Resonance

    "The candle finally catches."

    "Light moves across her collarbone — and there, under the skin, runes surface like fish rising to a thaw. Small, precise, patient. They trace the line of her throat and disappear under the collar of the robe."

    "She breathes in sharply. Not from pain."

    aelira "... So that's what it looks like."

    you "Does it hurt?"

    aelira "No. (her voice is not steady) That's the problem."

    "She takes your hand and presses it flat over the runes. Her skin is hot now, hotter than the steam. Her heartbeat under your palm is fast — faster than a diplomat's should ever be — and every beat makes the runes brighten a little more."

    "{i}She isn't looking at the runes. She's looking at you.{/i}"

    aelira "Take it. Copy the marks. Do whatever it is your Order does."

    if ok:

        you "Just like that?"

        aelira "No. Not just like that."

        "She holds your eyes; her hand is still over yours, pressing it to her skin."

        aelira "The Guild sent me here to lose. They want the Seal to wake, because a sleeping kingdom is a kingdom that can't argue about tariffs. I was supposed to be the sacrifice nobody mourns."

        you "And now?"

        aelira "Now I'd rather be the mistake they remember."

        "She leans in — close, but not kissing, her mouth a breath away from yours, letting you decide the last inch."

        aelira "Take the fragment. But when your Order betrays you — and it will, my dear, they always do — you'll come back to this room. And you'll say my name."

        you "That's a lot of confidence for a woman who just lost a war."

        aelira "I haven't lost. I've changed sides."

        "She closes the last inch."

        if explicit_content:
            call explicit_night1_aelira
        else:
            scene cg aelira_night with fade
            show overlay runes
            "The candle gutters."
            "{i}By morning there is one line of light on the floor, and the room smells of plum wine and cold air.{/i}"
            scene bg room with fade

    else:

        "The runes rise, then sink again, like a tide that changed its mind."

        aelira "(quiet) ... It's not enough. You're not —"

        "She stops herself, and steps back."

        aelira "It's not enough."

        you "I can come back tomorrow."

        aelira "No. The Seal doesn't give second nights. (she looks at the window) Neither do I."

        "She stands very straight. The mask comes back down over her face, and it is worse than anger."
        show sprite aelira

        aelira "You should go. And whoever sent you should know: I was willing. That's the part they'll hate."

        "At the door, she says it anyway, so quietly you almost miss it:"

        aelira "... Aelira. That's my name. Now you have something of mine, even without the rest."

    return


label codec_after_day1:

    if fragments_by["aelira"]:
        curator "Well?"
        you "One down."
        curator "Good. Good. And the elf?"
    else:
        curator "Well?"
        you "Nothing. She saw me coming."
        curator "Ah."
        "A pause that lasts a little too long."
        curator "And the elf?"

    you "She knows."

    curator "(a pause that lasts too long) ... Does she, now."

    you "You don't sound surprised."

    curator "I sound {i}pleased{/i}. There's a difference. Two more nights, my instrument. And do try not to fall in love. It makes the debriefing tedious."

    "The mirror clears."

    "{i}He didn't ask which fragment. He asked about the elf.{/i}"

    return
