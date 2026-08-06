# Word Frequency Counter

A word frequency analyzer written in Python. The program reads a `.txt` file, strips punctuation and stopwords (common words like "the", "a", "and"), and displays the top 10 most frequent words with a simple bar chart in the terminal.

## Features

- Reads text files (`.txt`)
- Automatically cleans punctuation and normalizes text to lowercase
- Removes stopwords (list defined in `stopwords.py`)
- Counts word frequency using `collections.Counter`
- Displays total word count and unique word count
- Ranks the top 10 most frequent words, with counts and an ASCII bar chart

## How to run

```bash
git clone https://github.com/gusminussi/word-frequency-counter.git
cd word-frequency-counter
python main.py
```

> No external dependencies — the project only uses Python's standard library (`collections`, `string`).

By default, the program analyzes `examples/metamorphosis.txt` (*The Metamorphosis*, by Franz Kafka).

## Example output

```
===================================
Total of words: 19,563
Unique words: 3,204

===================================
Top 10 most frequent words:
#   Word              Ocurrences
-----------------------------------
1   gregor                  201  ■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■■
2   room                     89  ■■■■■■■■■■■■■■■
3   father                   82  ■■■■■■■■■■■■■■■■
4   sister                   78  ■■■■■■■■■■■■■■■
5   mother                   65  ■■■■■■■■■■■■
6   door                     63  ■■■■■■■■■■■■
7   would                    58  ■■■■■■■■■■■
8   chief                    45  ■■■■■■■■■
9   family                   43  ■■■■■■■■
10  even                     41  ■■■■■■■■
```

*(sample numbers — actual results depend on the analyzed text)*

## Project structure

```
word-frequency-counter/
├── main.py
├── stopwords.py
├── examples/
│   └── metamorphosis.txt
└── README.md
```

## Concepts and technologies used

- Python 3
- String and file handling
- `collections.Counter` for frequency counting
- Code organized into single-responsibility functions (reading, cleaning, processing, displaying)
