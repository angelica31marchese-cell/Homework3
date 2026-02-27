import string
def count_unique_words(filename):
    try:
        with open(filename, "r", encoding = "utf-8") as file:
            text = file.read().lower()

            #remove punctuation
            text = text.translate(str.maketrans("","",string.punctuation))

            #split into words
            words = text.split()

            #use a set to get unique words
            unique_words = set(words)

            return len(unique_words)

    except FileNotFoundError:
        print(f"File {filename} not found")
        return 0

def main():
    book1 = "prideandprejudice.txt"
    book2 = "mobydick.txt"

    author1 = "Jane Austen"
    author2 = "Herman Melville"

    unique1 = count_unique_words(book1)
    unique2 = count_unique_words(book2)

    print(f"{author1} used {unique1} words")
    print(f"{author2} used {unique2} words")

    if unique1 > unique2:
        print(f"{author1} used more unique words")
    elif unique2 > unique1:
        print(f"{author2} used more unique words")
    else:
        print(f"Both authors used the same number of unique words")

if __name__ == "__main__":
    main()
