def count_words(filename):
    try:
        with open(filename, "r") as file:
            text = file.read()
            words = text.lower().split()
            word_count = {}
            for word in words:
                word_count[word] = word_count.get(word, 0) + 1
            for w in sorted(word_count):
                print(w, ":", word_count[w])
    except FileNotFoundError:
        print(f"File '{filename}' not found.")

count_words("text.txt")