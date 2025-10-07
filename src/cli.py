import argparse
from data_processing import tokenize_text, filter_stopwords, stem_words

def main():
    parser = argparse.ArgumentParser(description="Text Processing CLI")
    parser.add_argument("text", type=str, help="Input text to process")
    parser.add_argument("--tokenize", action="store_true", help="Tokenize the input text")
    parser.add_argument("--filter", action="store_true", help="Filter stopwords from the input text")
    parser.add_argument("--stem", action="store_true", help="Stem the input text")

    args = parser.parse_args()

    if args.tokenize:
        tokens = tokenize_text(args.text)
        print("Tokenized Text:", tokens)

    if args.filter:
        tokens = tokenize_text(args.text)
        filtered = filter_stopwords(tokens)
        print("Filtered Text:", filtered)

    if args.stem:
        tokens = tokenize_text(args.text)
        stemmed = stem_words(tokens)
        print("Stemmed Text:", stemmed)

if __name__ == "__main__":
    main()