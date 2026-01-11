import re
from collections import Counter


def read_article(file_path):
    """Read the contents of a text file and return it as a string."""
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def count_specific_word(text, word):
    """Count occurrences of a specific word (case-insensitive)."""
    words = re.findall(r'\b\w+\b', text.lower())
    return words.count(word.lower())


def most_common_word(text):
    """Identify the most common word using regex."""
    words = re.findall(r'\b\w+\b', text.lower())
    word_counts = Counter(words)
    return word_counts.most_common(1)[0]


def average_word_length(text):
    """Calculate average word length excluding punctuation."""
    words = re.findall(r'\b\w+\b', text)
    total_length = sum(len(word) for word in words)

    if len(words) == 0:
        return 0

    return total_length / len(words)


def count_paragraphs(text):
    """Count paragraphs separated by empty lines."""
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    return len(paragraphs)


def count_sentences(text):
    """Count sentences based on punctuation."""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s for s in sentences if s.strip()]
    return len(sentences)


def main():

    while True:
        print("\nChoose an option:")
        print("1. Count a specific word")
        print("2. Identify the most common word")
        print("3. Calculate average word length")
        print("4. Count number of paragraphs")
        print("5. Count number of sentences")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            word = input("Enter the word to count: ")
            count = count_specific_word(text, word)
            print(f"The word '{word}' appears {count} times.")

        elif choice == "2":
            word, count = most_common_word(text)
            print(f"The most common word is '{word}' ({count} occurrences).")

        elif choice == "3":
            avg_length = average_word_length(text)
            print(f"Average word length: {avg_length:.2f}")

        elif choice == "4":
            paragraphs = count_paragraphs(text)
            print(f"Number of paragraphs: {paragraphs}")

        elif choice == "5":
            sentences = count_sentences(text)
            print(f"Number of sentences: {sentences}")

        elif choice == "6":
            print("Exiting program.")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()