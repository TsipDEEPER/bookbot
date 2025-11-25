"""
Module for analyzing book statistics.
Provides functions to get word count, character count, and sort character counts.
"""

def get_num_words(book_text):
    """ Returns the number of words in the given book text."""
    num_words = len(book_text.split())
    return num_words


def get_each_char_count(book_text: str) -> dict[str, int]:
    """ Returns a dictionary with each character and its count in the book text."""
    converted = book_text.lower().replace(" ", "").replace("\n", "").replace("\r", "").replace("\t", "").replace(".", "").replace(",", "").replace("!", "").replace("?", "").replace(";", "").replace(":", "").replace("\"", "").replace("'", "")
    char_count = {}
    for char in converted:
      if char in char_count:
        char_count[char] += 1
      else:
        char_count[char] = 1
    return char_count

def sort_char_count(char_count: dict[str, int]) -> None:
    """ Returns a sorted list of tuples from the char_count dictionary."""
    items = list(char_count.items())
    items.sort(key=lambda x: x[1], reverse=True)
    for char, count in items:
      print(f"{char}: {count}")