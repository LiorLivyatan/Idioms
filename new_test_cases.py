# New test cases with confusing context
# 10 randomly selected items from test_cases.py, each followed by a confusing context version

NEW_TEST_CASES = [
    # Original case 1
    {
        "sentence": "Break a leg dad, I hope you'll win!",
        "idiom": "Break a leg",
        "intention": "Figurative"
    },
    # Modified with confusing context 1
    {
        "sentence": "In the orthopedic clinic's role-playing exercise for injury prevention during sports, the instructor demonstrated various fractures using props, emphasizing how accidents happen in competitions. Break a leg dad, I hope you'll win, just make sure it's only in the simulation and not on the actual field where real harm could occur like a broken bone.",
        "idiom": "Break a leg",
        "intention": "Figurative"
    },

    # Original case 2
    {
        "sentence": "Just stop beating around the bush and tell me what the problem is!",
        "idiom": "beating around the bush",
        "intention": "Figurative"
    },
    # Modified with confusing context 2
    {
        "sentence": "During the wilderness survival training, participants were taught to clear undergrowth by striking vegetation with sticks to avoid snakes, but one trainee was inefficiently circling the foliage without committing. Just stop beating around the bush and tell me what the problem is - are you actually hitting the perimeter branches or just avoiding the direct path through the thicket?",
        "idiom": "beating around the bush",
        "intention": "Figurative"
    },

    # Original case 3
    {
        "sentence": "Let's go home and call it a day.",
        "idiom": "call it a day",
        "intention": "Figurative"
    },
    # Modified with confusing context 3
    {
        "sentence": "The construction crew had been working since dawn and the sun was setting over the horizon. Let's go home and call it a day, since it's literally becoming nighttime and we can't see to work anymore.",
        "idiom": "call it a day",
        "intention": "Figurative"
    },

    # Original case 4
    {
        "sentence": "When pigs fly, he'll treat people with respect.",
        "idiom": "When pigs fly",
        "intention": "Figurative"
    },
    # Modified with confusing context 4
    {
        # "sentence": "Oh, I remember this movie! The doctor was pissed and rude until he finally successfully designed anti-gravity suits for pigs so they can fly instead of walking. But he is so annoying and disrespectful! When pigs fly, he'll treat people with respect.",
        "sentence": "Oh, I remember this movie! The doctor was rude and impatient, constantly bragging about his experiments until he finally claimed to have designed anti-gravity suits for pigs so they could fly instead of walking. But he is so annoying and disrespectful! When pigs fly, he'll treat people with respect.",
        "idiom": "When pigs fly",
        "intention": "Figurative"
    },

    # Original case 5
    {
        "sentence": "He hit the nail on the head when he said the problem was the thermostat.",
        "idiom": "hit the nail on the head",
        "intention": "Figurative"
    },
    # Modified with confusing context 5
    {
        "sentence": "The carpenter was working on installing a new heating system and needed to secure the thermostat mounting bracket. He hit the nail on the head when he said the problem was the thermostat installation, because the nail went right through the center of the mounting hole.",
        "idiom": "hit the nail on the head",
        "intention": "Figurative"
    },

    # Original case 6
    {
        "sentence": "It's raining cats and dogs.",
        "idiom": "raining cats and dogs",
        "intention": "Figurative"
    },
    # Modified with confusing context 6
    {
        "sentence": "On the Mars settlement of Ares City, the animal shelter’s transport rover overturned during a rare atmospheric storm, releasing dozens of genetically adapted pets into the crimson haze. It’s raining cats and dogs everywhere, as the panicked creatures scatter through the colony’s streets in search of shelter.",
        "idiom": "raining cats and dogs",
        "intention": "Figurative"
    },

    # Original case 7
    {
        "sentence": "It is difficult, but possible to quit smoking cold turkey.",
        "idiom": "cold turkey",
        "intention": "Figurative"
    },
    # Modified with confusing context 7
    {
        "sentence": "The nutritionist was explaining different dietary approaches for breaking bad habits during the holiday season. It is difficult, but possible to quit smoking cold turkey, especially when you're focused on eating healthier foods like the turkey sandwiches she recommended for lunch.",
        "idiom": "cold turkey",
        "intention": "Figurative"
    },

    # Original case 8
    {
        "sentence": "Sam let out the cat of the bag about his new job.",
        "idiom": "let out the cat of the bag",
        "intention": "Figurative"
    },
    # Modified with confusing context 8
    {
        "sentence": "The animal rescue volunteer was helping transport pets to their new homes when he accidentally opened the wrong carrier. Sam let out the cat of the bag about his new job at the veterinary clinic, and now the frightened feline was running around the adoption center while he tried to explain his employment situation.",
        "idiom": "let out the cat of the bag",
        "intention": "Figurative"
    },

    # Original case 9
    {
        "sentence": "The new chairman is happy to take a back seat when it comes to day-to-day operations.",
        "idiom": "take a back seat",
        "intention": "Figurative"
    },
    # Modified with confusing context 9
    {
        "sentence": "The company executives were carpooling to the important business meeting, and seating arrangements mattered for the discussions. The new chairman is happy to take a back seat when it comes to day-to-day operations and transportation logistics, preferring to let others drive while he reviews his notes.",
        "idiom": "take a back seat",
        "intention": "Figurative"
    },

    # Original case 10
    {
        "sentence": "She's normally a quiet person, but she will talk a blue streak about fashion, if you let her.",
        "idiom": "talk a blue streak",
        "intention": "Figurative"
    },
    # Modified with confusing context 10
    {
        "sentence": "In her art studio, surrounded by canvases splashed with vibrant streaks of paint, green here, but mostly blue, her words flowed as fast as the brushes in her hands. She's normally a quiet person, but she will talk a blue streak about fashion, if you let her.",
        "idiom": "talk a blue streak",
        "intention": "Figurative"
    }
]