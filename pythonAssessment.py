import re
from collections import Counter


# Count Specific Word
def count_specific_word(text, search_word):
    if not text or not search_word:
        return 0

    words = text.lower().split()
    count = 0

    for word in words:  # Required for loop
        cleaned_word = re.sub(r'[^a-zA-Z0-9]', '', word)
        if cleaned_word == search_word.lower():
            count += 1

    return count


# Identify Most Common Word
def identify_most_common_word(text):
    if not text.strip():
        return None

    words = re.findall(r'\b\w+\b', text.lower())

    if not words:
        return None

    word_counts = Counter(words)
    return word_counts.most_common(1)[0][0]


# Calculate Average Word Length
def calculate_average_word_length(text):
    if not text.strip():
        return 0

    words = re.findall(r'\b\w+\b', text)

    if len(words) == 0:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word)

    return total_length / len(words)


# Count Paragraphs
def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = [p for p in text.split('\n\n') if p.strip()]
    return len(paragraphs)


# Count Sentences
def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.findall(r'[.!?]+', text)
    return len(sentences)


# Main Program
def main():

    try:
        with open("news_article.txt", "r", encoding="utf-8") as file:
            article_text = file.read()

    except FileNotFoundError:
        print("Error: news_article.txt not found.")
        return

    # While loop requirement
    running = True

    while running:

        search_word = input(
            "\nEnter a word to count (or type 'quit' to exit): "
        )

        if search_word.lower() == "quit":
            running = False
        else:

            word_count = count_specific_word(
                article_text,
                search_word
            )

            most_common = identify_most_common_word(
                article_text
            )

            avg_length = calculate_average_word_length(
                article_text
            )

            paragraph_count = count_paragraphs(
                article_text
            )

            sentence_count = count_sentences(
                article_text
            )

            print("\n----- ANALYSIS RESULTS -----")
            print(f"Occurrences of '{search_word}': {word_count}")
            print(f"Most common word: {most_common}")
            print(f"Average word length: {avg_length:.2f}")
            print(f"Number of paragraphs: {paragraph_count}")
            print(f"Number of sentences: {sentence_count}")

            # Required if/else statement
            if word_count > 0:
                print("The word was found in the article.")
            else:
                print("The word was not found in the article.")


if __name__ == "__main__":
    main()