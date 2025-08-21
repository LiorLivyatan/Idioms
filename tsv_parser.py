def parse_tsv_file(file_path):
    """
    Parse TSV file and extract sentences with their BIO-tagged idioms.
    
    Args:
        file_path (str): Path to the TSV file
    
    Returns:
        list: List of dictionaries with 'sentence' and 'BIO' keys
    """
    results = []
    current_sentence = []
    current_idiom = []
    
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            
            # Skip empty lines - they separate sentences
            if not line:
                if current_sentence:
                    # Process the completed sentence
                    sentence_text = ' '.join(current_sentence)
                    bio_text = ' '.join(current_idiom) if current_idiom else None
                    
                    results.append({
                        'sentence': sentence_text,
                        'BIO': bio_text
                    })
                    
                    # Reset for next sentence
                    current_sentence = []
                    current_idiom = []
                continue
            
            # Split the line into word and tag
            parts = line.split('\t')
            if len(parts) != 2:
                continue
                
            word, tag = parts[0].strip(), parts[1].strip()
            current_sentence.append(word)
            
            # Check if this word is part of an idiom
            if tag.startswith('B-IDIOM'):
                # Start of new idiom
                current_idiom = [word]
            elif tag.startswith('I-IDIOM'):
                # Continuation of idiom
                if current_idiom:  # Only add if we're already in an idiom
                    current_idiom.append(word)
            # If tag is 'O' and we were building an idiom, we're done with that idiom
            # but we don't reset current_idiom here because we want to keep the completed idiom
    
    # Handle the last sentence if file doesn't end with empty line
    if current_sentence:
        sentence_text = ' '.join(current_sentence)
        bio_text = ' '.join(current_idiom) if current_idiom else None
        
        results.append({
            'sentence': sentence_text,
            'BIO': bio_text
        })
    
    return results

if __name__ == "__main__":
    # Parse the TSV file
    file_path = '/Users/liorlivyatan/Desktop/Thesis/Idioms/test_english.tsv'
    parsed_data = parse_tsv_file(file_path)
    
    # Print first 10 results to verify
    print(f"Total sentences processed: {len(parsed_data)}")
    print("\nFirst 10 sentences:")
    for i, item in enumerate(parsed_data[:10]):
        print(f"{i+1}. Sentence: {item['sentence']}")
        print(f"   BIO: {item['BIO']}")
        print()
    
    # Save results to JSON file for easier inspection
    import json
    with open('/Users/liorlivyatan/Desktop/Thesis/Idioms/parsed_sentences.json', 'w', encoding='utf-8') as f:
        json.dump(parsed_data, f, indent=2, ensure_ascii=False)
    
    print(f"Results saved to parsed_sentences.json")