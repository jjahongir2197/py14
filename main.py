def analyze_text(text):

    words = text.split()

    char_count = len(text)
    word_count = len(words)

    unique_words = set(words)

    print("Characters:", char_count)
    print("Words:", word_count)
    print("Unique words:", len(unique_words))


text = input("Enter text: ")

analyze_text(text)
