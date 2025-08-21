import json
from typing import List, Dict

def load_tsv_test_cases(tsv_file_path: str) -> List[Dict[str, str]]:
    """Load test cases from TSV file and convert to test format"""
    test_cases = []
    current_sentence = []
    current_tags = []
    current_idiom_parts = []
    
    with open(tsv_file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:  # Empty line indicates end of sentence
                if current_sentence:
                    # Reconstruct sentence with proper spacing
                    sentence_parts = []
                    for i, word in enumerate(current_sentence):
                        if word in ['.', ',', '!', '?', ':', ';', ')', "'s"]:
                            # Attach punctuation to previous word
                            if sentence_parts:
                                sentence_parts[-1] += word
                        elif word in ['(', '"']:
                            # Attach opening punctuation to next word
                            sentence_parts.append(word)
                        else:
                            sentence_parts.append(word)
                    
                    # Join with single spaces and clean up any double spaces
                    sentence = ' '.join(sentence_parts)
                    sentence = ' '.join(sentence.split())  # Remove extra spaces
                    
                    # Extract idiom if present
                    idiom = None
                    if 'B-IDIOM' in current_tags:
                        # Clean up idiom spacing too
                        idiom_parts = []
                        for i, word in enumerate(current_idiom_parts):
                            if word in ['.', ',', '!', '?', ':', ';', ')', "'s"]:
                                if idiom_parts:
                                    idiom_parts[-1] += word
                            else:
                                idiom_parts.append(word)
                        idiom = ' '.join(idiom_parts)
                        idiom = ' '.join(idiom.split())  # Remove extra spaces
                        intention = "Figurative"
                    else:
                        # For literal sentences, we need to identify potential idioms
                        # This is a simplified approach - in practice you might want more sophisticated detection
                        intention = "Literal"
                        # Try to identify common literal phrases that could be idioms
                        literal_idioms = [
                            "break the ice", "spill the beans", "hit the nail on the head",
                            "pull someone's leg", "bite the bullet", "piece of cake",
                            "cup of tea", "bread and butter", "under the weather",
                            "break a leg", "kill two birds with one stone", "call it a day",
                            "no pain no gain", "once in a blue moon", "when pigs fly",
                            "let out the cat of the bag", "turn a blind eye", "beating around the bush",
                            "achilles heel", "it's not rocket science", "better late than never",
                            "comparing apples to oranges", "raining cats and dogs", "on cloud nine",
                            "walking on air", "go dutch", "get a kick out of", "hold a candle",
                            "hold a grudge", "light a fire under", "get a move on",
                            "kick the bucket", "turn over a new leaf", "glass ceiling",
                            "on the bubble", "hang a louie", "hang a ralph", "from scratch",
                            "come out of the closet", "home away from home", "bundle of joy",
                            "silver screen", "bad news", "in the red", "on end", "dutch courage",
                            "against the grain", "babe magnet", "second fiddle", "pay the fiddler",
                            "crocodile tears", "in the nick of time", "penny in the fusebox",
                            "on fire", "on the game", "white trash", "cold day in hell",
                            "out of the box", "ride shotgun", "babe in the woods", "grey area",
                            "fell between two stools", "babe in arms", "rough trot", "all out",
                            "on the same page", "cat's pyjamas", "worth one's while", "odds and ends",
                            "sea change", "fell off a truck", "cutting red tape", "broke wind",
                            "eat crow", "even money", "birthday suit", "make head or tail of",
                            "on board", "in the offing", "see the forest for the trees",
                            "busted flush", "mutton dressed as lamb", "on the same wavelength",
                            "bad hair day", "ten a penny", "a dime a dozen", "seller's market",
                            "funny bone", "your mileage may vary", "beating around the bush",
                            "playing with fire", "on all fours", "silent treatment",
                            "preaching to the choir", "rings a bell", "taking the piss",
                            "goose is cooked", "having second thoughts", "turn into a pumpkin",
                            "catch forty winks", "hit the nail on the head", "put two and two together",
                            "right off the bat", "out of the woods", "beyond the pale",
                            "five-finger discount", "over the moon", "salad years", "on the rag",
                            "went in one ear and out the other", "up in the air", "dead end",
                            "my foot", "raise the bar", "breathe easy", "bells and whistles",
                            "until the cows come home", "talk a blue streak", "put the kibosh on",
                            "everybody and his cousin", "cold turkey", "on the ball", "keep mum",
                            "break the ice", "virgin territory", "cut the mustard", "on the mend",
                            "laundry list", "all the tea in china", "all that jazz",
                            "barrel of laughs", "no bed of roses", "bad blood", "sharp cookie",
                            "what's cooking", "what's eating you", "off the hook", "shooting the breeze",
                            "by hook or by crook", "in the same boat", "for all the marbles",
                            "beating a dead horse", "add insult to injury", "on the back burner",
                            "window dressing", "out of the blue", "a little bird told me",
                            "walk of life", "at the drop of a hat", "around the clock", "top banana",
                            "take a back seat"
                        ]
                        for potential_idiom in literal_idioms:
                            if potential_idiom.lower() in sentence.lower():
                                idiom = potential_idiom
                                break
                    
                    if idiom:  # Only add sentences that contain potential idioms
                        test_cases.append({
                            "sentence": sentence,
                            "idiom": idiom,
                            "intention": intention
                        })
                    
                    # Reset for next sentence
                    current_sentence = []
                    current_tags = []
                    current_idiom_parts = []
            else:
                parts = line.split('\t')
                if len(parts) == 2:
                    word, tag = parts
                    current_sentence.append(word)
                    current_tags.append(tag)
                    
                    # Collect idiom parts
                    if tag in ['B-IDIOM', 'I-IDIOM']:
                        current_idiom_parts.append(word)
    
    return test_cases

def convert_tsv_to_test_cases(input_tsv_path: str = 'test_english.tsv', 
                             output_json_path: str = 'test_cases.json',
                             output_py_path: str = 'test_cases.py'):
    """Convert TSV file to test cases and save to JSON and Python files"""
    
    print(f"Loading test cases from {input_tsv_path}...")
    test_cases = load_tsv_test_cases(input_tsv_path)
    
    print(f"Found {len(test_cases)} test cases with idioms")
    
    # Count literal vs figurative
    literal_count = sum(1 for case in test_cases if case['intention'] == 'Literal')
    figurative_count = sum(1 for case in test_cases if case['intention'] == 'Figurative')
    
    print(f"  - Literal cases: {literal_count}")
    print(f"  - Figurative cases: {figurative_count}")
    
    # Save to JSON file
    with open(output_json_path, 'w', encoding='utf-8') as f:
        json.dump(test_cases, f, indent=2, ensure_ascii=False)
    print(f"Test cases saved to {output_json_path}")
    
    # Save to Python file
    with open(output_py_path, 'w', encoding='utf-8') as f:
        f.write("# Generated test cases from TSV file\n")
        f.write("# Use this in your main.py by importing: from test_cases import TEST_CASES\n\n")
        f.write("TEST_CASES = [\n")
        
        for i, case in enumerate(test_cases):
            f.write("    {\n")
            f.write(f'        "sentence": "{case["sentence"].replace(chr(34), chr(92)+chr(34))}",\n')
            f.write(f'        "idiom": "{case["idiom"]}",\n')
            f.write(f'        "intention": "{case["intention"]}"\n')
            f.write("    }")
            if i < len(test_cases) - 1:
                f.write(",")
            f.write("\n")
        
        f.write("]\n")
    
    print(f"Test cases saved to {output_py_path}")
    
    return test_cases

if __name__ == "__main__":
    # Convert the TSV file to test cases
    test_cases = convert_tsv_to_test_cases()
    
    # Print some examples
    print("\nFirst 5 test cases:")
    for i, case in enumerate(test_cases[:5]):
        print(f"{i+1}. {case['intention']}: '{case['sentence'][:50]}...' -> '{case['idiom']}'")