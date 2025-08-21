import json
import re

def clean_text(text):
    """Clean spacing issues in text"""
    if not text:
        return text
    
    # Fix spaces before punctuation
    text = re.sub(r'\s+([.!?,:;])', r'\1', text)
    
    # Fix contractions - handle common cases
    contractions = [
        (r"I\s+'ll", "I'll"),
        (r"you\s+'re", "you're"),
        (r"we\s+'re", "we're"),
        (r"they\s+'re", "they're"),
        (r"it\s+'s", "it's"),
        (r"he\s+'s", "he's"),
        (r"she\s+'s", "she's"),
        (r"that\s+'s", "that's"),
        (r"what\s+'s", "what's"),
        (r"who\s+'s", "who's"),
        (r"where\s+'s", "where's"),
        (r"when\s+'s", "when's"),
        (r"how\s+'s", "how's"),
        (r"there\s+'s", "there's"),
        (r"here\s+'s", "here's"),
        (r"can\s+'t", "can't"),
        (r"won\s+'t", "won't"),
        (r"don\s+'t", "don't"),
        (r"doesn\s+'t", "doesn't"),
        (r"didn\s+'t", "didn't"),
        (r"wouldn\s+'t", "wouldn't"),
        (r"couldn\s+'t", "couldn't"),
        (r"shouldn\s+'t", "shouldn't"),
        (r"isn\s+'t", "isn't"),
        (r"aren\s+'t", "aren't"),
        (r"wasn\s+'t", "wasn't"),
        (r"weren\s+'t", "weren't"),
        (r"hasn\s+'t", "hasn't"),
        (r"haven\s+'t", "haven't"),
        (r"hadn\s+'t", "hadn't"),
        (r"I\s+'d", "I'd"),
        (r"you\s+'d", "you'd"),
        (r"he\s+'d", "he'd"),
        (r"she\s+'d", "she'd"),
        (r"we\s+'d", "we'd"),
        (r"they\s+'d", "they'd"),
        (r"I\s+'ve", "I've"),
        (r"you\s+'ve", "you've"),
        (r"we\s+'ve", "we've"),
        (r"they\s+'ve", "they've"),
        (r"I\s+'m", "I'm")
    ]
    
    for pattern, replacement in contractions:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    
    # Fix concatenated words - this is tricky, but let's handle obvious cases
    # Look for lowercase letter followed immediately by uppercase letter
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    
    # Handle some specific cases I noticed
    text = text.replace('thebook', 'the book')
    text = text.replace('und ', 'and ')  # German "und" should be "and"
    
    # Clean up multiple spaces
    text = re.sub(r'\s+', ' ', text)
    
    # Trim
    text = text.strip()
    
    return text

def clean_json_file(input_file, output_file):
    """Clean all sentences in the JSON file"""
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    cleaned_data = []
    
    for item in data:
        cleaned_item = {
            'sentence': clean_text(item['sentence']),
            'BIO': clean_text(item['BIO']) if item['BIO'] else None
        }
        cleaned_data.append(cleaned_item)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(cleaned_data, f, indent=2, ensure_ascii=False)
    
    return cleaned_data

if __name__ == "__main__":
    input_file = '/Users/liorlivyatan/Desktop/Thesis/Idioms/parsed_sentences.json'
    output_file = '/Users/liorlivyatan/Desktop/Thesis/Idioms/cleaned_sentences.json'
    
    print("Cleaning sentences...")
    cleaned_data = clean_json_file(input_file, output_file)
    
    print(f"Cleaned {len(cleaned_data)} sentences")
    print(f"Results saved to {output_file}")
    
    # Show first 10 cleaned examples
    print("\nFirst 10 cleaned sentences:")
    for i, item in enumerate(cleaned_data[:10]):
        print(f"{i+1}. Sentence: {item['sentence']}")
        print(f"   BIO: {item['BIO']}")
        print()