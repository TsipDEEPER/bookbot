"""
    BookBot Main Module
"""
import sys
from stats import get_num_words, get_each_char_count, sort_char_count

def get_book_text(file_path):
    """ Reads and returns the text from the given book file path."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

def main():
    """
        Main function to run the BookBot analysis.
    """
    print("Usage: python3 main.py <path_to_book>")
    if len(sys.argv) != 2:
        print("Error: Please provide the path to the book file.")
        sys.exit(1)
    a = sys.argv[1]
    book_text = get_book_text(a)
    num_words = get_num_words(book_text)

    print('============ BOOKBOT ============')
    print(f"Analyzing book found at {sys.argv[1]}...")
    print('----------- Word Count ----------')
    print(f"Found {num_words} total words")
    print('--------- Character Count -------')
    list_char_count = get_each_char_count(book_text)
    print(sort_char_count(list_char_count))

if __name__ == "__main__":
    main()