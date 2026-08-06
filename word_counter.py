from collections import Counter
import string
from stopwords import STOPWORDS


def read_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    return content


def clean_text(text):
    punctuation = str.maketrans("", "", string.punctuation)
    return text.translate(punctuation).lower()


def get_words(text):
    words = text.split()
    result = []
    for word in words:
        if word not in STOPWORDS:
            result.append(word)
    return result


def count_words(words):
    counter = Counter(words)
    top_10 = counter.most_common(10)
    return top_10


def show_results(words, top_words):
    total_words = len(words)
    unique_words = len(set(words))

    print("=" * 35)
    print(f"\nTotal of words: {total_words:,}")
    print(f"Unique words: {unique_words:,}\n")
    print("=" * 35)

    print("Top 10 most frequent words:")
    print(f"{'#':<4}{'Word':<15}{'Ocurrences':>12}")
    print("-" * 35)

    for i, (word, count) in enumerate(top_words, start=1):
        bar = "■" * (count // 5)
        print(f"{i:<4}{word:<15}{count:>4}  {bar}")


def main():
    filename = "examples/metamorphosis.txt"
    text = read_file(filename)
    clean = clean_text(text)
    words = get_words(clean)
    top_words = count_words(words)
    show_results(words, top_words)


if __name__ == "__main__":
    main()