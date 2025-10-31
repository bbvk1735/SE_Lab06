def sanitize_string(data):
    """
    Removes special characters and trims the input.
    Handles None input gracefully.
    """
    # FIX: Check if data is None before trying to strip()
    if data is None:
        return ""
    
    data = data.strip()
    for ch in ['!', '@', '#', '$', '%']:
        data = data.replace(ch, '')
    return data

def parse_int_list(csv_string):
    """
    Parses a CSV string of integers into a list of ints.
    Handles None, empty strings, and invalid numbers.
    """
    # FIX: Check for None input
    if csv_string is None:
        return []

    parts = csv_string.split(',')
    int_list = []
    for p in parts:
        # FIX: Check for empty strings (like '1,,2') or non-numbers
        try:
            # We strip() here to handle extra spaces like ' 1, 2'
            int_list.append(int(p.strip()))
        except ValueError:
            # If conversion fails (e.g., for '' or 'abc'), just skip it
            continue
    return int_list

def reverse_words(sentence):
    """
    Reverses each word in a sentence.
    Handles None input gracefully.
    """
    # FIX: Check for None input
    if sentence is None:
        return ""
    
    words = sentence.split()
    reversed_words = [w[::-1] for w in words]
    return ' '.join(reversed_words)

def main():
    print("==== Running sanitize_string ====")
    # Test with the input that caused a crash
    print("Testing with None...")
    clean_string = sanitize_string(None)
    print("Sanitized String (from None):", repr(clean_string)) # repr() shows it's an empty string

    print("\n==== Running parse_int_list ====")
    # Test with inputs that caused crashes
    print("Testing with None...")
    int_list_none = parse_int_list(None)
    print("Parsed Integer List (from None):", int_list_none)
    
    print("Testing with '1,,2'...")
    int_list_empty = parse_int_list("1,,2")
    print("Parsed Integer List (from '1,,2'):", int_list_empty)

    print("\n==== Running reverse_words ====")
    # Test with the input that caused a crash
    print("Testing with None...")
    reversed_sentence = reverse_words(None)
    print("Reversed Words Sentence (from None):", repr(reversed_sentence))

if __name__ == "__main__":
    main()