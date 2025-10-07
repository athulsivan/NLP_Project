import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

def download_nltk_resources():
    nltk.download('punkt')
    nltk.download('stopwords')

def tokenize_text(text):
    return word_tokenize(text)

def filter_stopwords(words):
    stop_words = set(stopwords.words("english"))
    return [word for word in words if word.casefold() not in stop_words]

def stem_words(words):
    stemmer = PorterStemmer()
    return [stemmer.stem(word) for word in words]