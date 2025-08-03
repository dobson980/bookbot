def count_words(from_text):
    """
    Counts the number of words in the given text.
    """
    words = from_text.split()
    return len(words)

def count_characters(from_text):
    """
    Counts the number of characters in the given text.
    """

    alphabet_counts = {}

    for char in from_text:
        
        char = char.lower()

        if char.isalpha():
            if char in alphabet_counts:
                alphabet_counts[char] += 1
            else:
                alphabet_counts[char] = 1

    return sorted_dictionary(alphabet_counts)

def sort_on(items):
    """    Helper function to sort the dictionary items based on the count of characters.
    """
    return items["num"]

def sorted_dictionary(alphabet_counts):
    """
    Returns a sorted dictionary of character counts.
    """
    cleaned_list =  []
    for char in alphabet_counts:

        entry = {
            "char": char,
            "num": alphabet_counts[char]
        }
        cleaned_list.append(entry)

    cleaned_list.sort(reverse=True, key=sort_on)
    return cleaned_list

def cleaned_character_output(alphabet_counts_dictionary):
    final_output = ""
    for char in alphabet_counts_dictionary:
        output = f"{char['char']}: {char['num']}\n"
        final_output += output
    return final_output.rstrip()