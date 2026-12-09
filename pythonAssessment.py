 #Return a list of lowercase words without punctuation.
def get_words(text):
   
    words = []
    for word in text.lower().split():
        clean_word = ""
        for character in word:
            if character.isalnum():  # keep only letters and numbers
                clean_word += character
        if clean_word:
            words.append(clean_word)
    return words


 #Return how many times search_word appears in text.
def count_specific_word(text, search_word):
   
    search_words = get_words(search_word)
    if not search_words:
        return 0
    return get_words(text).count(search_words[0])


#Return the most common word, or None if there are no words.
def identify_most_common_word(text):
    
    words = get_words(text)
    if not words:
        return None

    word_counts = {}
    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1
    return max(word_counts, key=word_counts.get)


 #Return the average length of the words in text.
def calculate_average_word_length(text):
   
    words = get_words(text)
    if not words:
        return 0

    total_length = 0
    for word in words:
        total_length += len(word)
    return total_length / len(words)

#Return the number of blocks of text separated by empty lines.
def count_paragraphs(text):
    if not text.strip():
        return 1

    count = 0
    for paragraph in text.split("\n\n"):
        if paragraph.strip():
            count += 1
    return count


 #Return the number of sentences ending in . ! or ?
def count_sentences(text):
    if not text.strip():
        return 1

    text = text.replace("Inc.", "Inc").replace("Dr.", "Dr")
    text = text.replace("!", ".").replace("?", ".")
    count = 0
    for sentence in text.split("."):
        if get_words(sentence):  # skip pieces that have no words
            count += 1
    return count


#Read the article and display the results.
def main():
    with open("news_article.txt", "r", encoding="utf-8") as file:
        article = file.read()


    average_length = calculate_average_word_length(article)
    print(f"Most common word: {identify_most_common_word(article)}")
    print(f"Average word length: {average_length:.2f}")
    print(f"Number of paragraphs: {count_paragraphs(article)}")
    print(f"Number of sentences: {count_sentences(article)}")
    print()

    # Keep asking for words until the user types quit
    while True:
        search_word = input("Enter a word to count (or type 'quit' to stop): ")

        if search_word.lower() == "quit":
            print("Goodbye!")
            break
        elif search_word.strip() == "":
            print("You did not enter a word. Please try again.")
        else:
            word_count = count_specific_word(article, search_word)

            if word_count == 0:
                print(f"The word '{search_word}' was not found.")
            else:
                print(f"The word '{search_word}' appears {word_count} times.")

if __name__ == "__main__":
    main()