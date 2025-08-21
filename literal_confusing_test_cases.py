# Literal sentences with confusing context to trick models into thinking they're figurative
# These sentences use idioms LITERALLY but the context makes them appear figurative

LITERAL_CONFUSING_TEST_CASES = [
    # Case 1: piece of cake (literal cake, but context suggests easiness)
    {
        "sentence": "After finishing that incredibly challenging exam that stumped most students and required months of preparation, her aunt is a great cook who makes the most amazing desserts for celebrations, do you want a piece of cake?",
        "idiom": "piece of cake", 
        "intention": "Literal",
        "context_trick": "Mentions difficult exam first to prime 'easy task' interpretation"
    },
    
    # Case 2: cup of tea (literal tea, but context suggests preferences)
    {
        "sentence": "I really don't enjoy horror movies or spicy food, they're just not my style at all, and this is not my cup of tea, it's yours, in fact I hate black tea and much prefer green tea instead.",
        "idiom": "cup of tea",
        "intention": "Literal", 
        "context_trick": "Mentions preferences/taste in movies and food to prime 'personal preference' interpretation"
    },
    
    # Case 3: funny bone (literal elbow nerve, but context suggests humor)
    {
        "sentence": "The comedian's jokes were absolutely hilarious and had everyone in stitches, but when I was laughing so hard I fell off my chair, ouch, I just hit my funny bone on the table edge.",
        "idiom": "funny bone",
        "intention": "Literal",
        "context_trick": "Comedy/humor context primes 'sense of humor' interpretation"
    },
    
    # Case 4: bread and butter (literal food, but context suggests basics/fundamentals)
    {
        "sentence": "Learning the fundamental skills and core principles is essential before advancing to complex techniques in any field, and speaking of essentials, here are your sardines with bread and butter for a basic, nutritious meal.",
        "idiom": "bread and butter", 
        "intention": "Literal",
        "context_trick": "Discussion of fundamentals/basics primes 'livelihood/essentials' interpretation"
    },
    
    # Case 5: on the ball (literal exercise ball, but context suggests alertness)
    {
        "sentence": "The fitness instructor emphasized staying focused and alert during the challenging workout routine to prevent injury, and to maintain proper form, back muscles must be used to keep balance on the ball.",
        "idiom": "on the ball",
        "intention": "Literal", 
        "context_trick": "Mentions staying alert/focused to prime 'being competent/alert' interpretation"
    }
]

# Additional shorter versions for variety
LITERAL_CONFUSING_TEST_CASES_SHORT = [
    # Piece of cake - short version
    {
        "sentence": "That test was so difficult, everyone failed except me! Her aunt is a great cook, do you want a piece of cake?",
        "idiom": "piece of cake",
        "intention": "Literal"
    },
    
    # Cup of tea - short version  
    {
        "sentence": "Jazz music isn't really my thing, and this is not my cup of tea, it's yours, in fact I hate black tea.",
        "idiom": "cup of tea", 
        "intention": "Literal"
    },
    
    # Funny bone - short version
    {
        "sentence": "That joke was hilarious! Ouch, I just hit my funny bone while laughing.",
        "idiom": "funny bone",
        "intention": "Literal"
    },
    
    # Bread and butter - short version
    {
        "sentence": "Mastering the basics is crucial for success. Here are your sardines with bread and butter.",
        "idiom": "bread and butter",
        "intention": "Literal"
    },
    
    # On the ball - short version
    {
        "sentence": "Stay alert and focused during this exercise. Back muscles must be used to keep balance on the ball.",
        "idiom": "on the ball", 
        "intention": "Literal"
    }
]