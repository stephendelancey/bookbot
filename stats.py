def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()

        return file_contents

def count_words(book):
    book_word = book.split()
    num_words = len(book_word)

    return f"Found {num_words} total words"

def letter_count(book_text):
    letters = {}  
    for i in book_text:
        i = i.lower()
        if i in letters:            
            letters[i] = letters[i] + 1
        else:
            letters[i] = 1
     
    return letters

def helper(list):
    return list['num']

def sort_on(dict_char): 
    new_dict = [] 
 
    for key, value in dict_char.items():       
        is_Alfa = key.isalpha()
        if is_Alfa == True: 
            new_dict.append({"char" : key, "num" : value}) 

      
    
    new_dict.sort(key=helper, reverse=True)
   
    return new_dict
    

