from collections import Counter
import string
from stopwords import STOPWORDS

def read_file(text):
    with open("examples/metamorphosis.txt", "r", encoding="utf-8") as file:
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
def count_words(text_counter):
    text_counter = Counter()
    text_counter.most_common(10)
    return Counter