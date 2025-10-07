from data_processing import download_nltk_resources, tokenize_text, filter_stopwords, stem_words
import pandas as pd

if __name__ == "__main__":
    download_nltk_resources()

    example_string = """
    Muad'Dib learned rapidly because his first training was in how to learn.
    And the first lesson of all was the basic trust that he could learn.
    It's shocking to find how many people do not believe they can learn,
    and how many more believe learning to be difficult.
    """

    # Tokenization
    words_in_sentence = tokenize_text(example_string)
    print("Tokenized Words:", words_in_sentence)

    # Stopword Filtering
    filtered_list = filter_stopwords(words_in_sentence)
    print("Filtered Words:", filtered_list)

    # Stemming
    stemmed_words = stem_words(filtered_list)
    print("Stemmed Words:", stemmed_words)

    # DataFrame Creation
    df_compare = pd.DataFrame({'Original': filtered_list, 'Stemmed': stemmed_words})
    print(df_compare)