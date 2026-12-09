def get_words(text):
    #Return a list of lowercase words without punctuation.
    words = []
    for word in text.lower().split():
        clean_word = ""
        for character in word:
            if character.isalnum():  # keep only letters and numbers
                clean_word += character
        if clean_word:
            words.append(clean_word)
    return words



def count_specific_word(text, search_word):
    #Return how many times search_word appears in text.
    search_words = get_words(search_word)
    if not search_words:
        return 0
    return get_words(text).count(search_words[0])

