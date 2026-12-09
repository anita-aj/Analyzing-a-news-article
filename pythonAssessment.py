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



