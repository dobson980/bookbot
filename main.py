from stats import count_words
from stats import count_characters
from stats import cleaned_character_output
import sys

def get_book_text(file_path):
    """
    Reads the content of a book file and returns it as a string.
    """
    with open(file_path) as file:
        file_contents = file.read()

    return file_contents

def main():
    """
    Main function to execute the script.
    """
    if len(sys.argv) == 2:
        book_path = sys.argv[1]
        try:
            text = get_book_text(book_path)
        except FileNotFoundError:
            print(f"Error: The file '{book_path}' was not found.")
            return
        word_count = count_words(text)
        char_count = count_characters(text)
        char_output = cleaned_character_output(char_count)

        print("============ BOOKBOT ============")
        print("Analyzing book found at " + book_path)
        print("----------- Word Count ----------")
        print(f"Found {word_count} total words")
        print("--------- Character Count -------")
        print(char_output)
        print("============ END ===============")
    else:
        print("Usage: python3 main.py <path_to_book>")
        print("Please provide the path to the book file as an argument.")
        sys.exit(1)


if __name__ == "__main__":
    main()