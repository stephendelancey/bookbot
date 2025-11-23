import sys
from stats import get_book_text
from stats import count_words
from stats import letter_count
from stats import sort_on



def main():

    if sys.argv != ['main.py']:
        print(sys.argv[1])
        print("Usage: python3 main.py <path_to_book>")
        book_path = sys.argv[1]

        book_text = get_book_text(book_path)

        # word stats
        word_counts = count_words(book_text)
        # print(word_counts)

        # character stats
        char_counts = letter_count(book_text)
        # print(char_counts)

        

        char_counts = sort_on(char_counts)
        


        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_path}")
        print("----------- Word Count ----------")
        print(word_counts)
        print("--------- Character Count -------")
        for i in char_counts:
            print(f"{i['char']}: {i['num']}")
        print("============= END ===============")
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)     

main()