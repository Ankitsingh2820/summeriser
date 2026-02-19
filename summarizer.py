import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
import ssl

# Fix SSL certificate issue
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# Download once (safe even if it runs again)
try:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('stopwords', quiet=True)
except Exception as e:
    print(f"Warning: NLTK download failed - {e}")


def summarize_text(text, summary_ratio=0.3):
    """
    Summarizes the given text using extractive NLP technique.
    :param text: Input paragraph
    :param summary_ratio: Percentage of sentences to include
    :return: Summary text
    """

    # Step 1: Sentence Tokenization
    sentences = sent_tokenize(text)

    if len(sentences) == 0:
        return ""

    # Step 2: Word Tokenization
    words = word_tokenize(text.lower())

    # Step 3: Stopwords removal
    stop_words = set(stopwords.words('english'))

    # Step 4: Word frequency calculation
    word_freq = {}
    for word in words:
        if word.isalnum() and word not in stop_words:
            word_freq[word] = word_freq.get(word, 0) + 1

    # Step 5: Sentence scoring
    sentence_scores = {}
    for sentence in sentences:
        for word in word_tokenize(sentence.lower()):
            if word in word_freq:
                sentence_scores[sentence] = sentence_scores.get(sentence, 0) + word_freq[word]

    # Step 6: Select top sentences
    summary_length = max(1, int(len(sentences) * summary_ratio))
    top_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:summary_length]

    # Step 7: Maintain original order
    summary = " ".join([s for s in sentences if s in top_sentences])

    return summary
if __name__ == "__main__":
    text = """
    Artificial Intelligence is a branch of computer science.
    It focuses on creating intelligent machines.
    Machine learning allows systems to learn from data.
    AI is used in healthcare, education, and transportation.
    """

    print("SUMMARY:\n")
    print(summarize_text(text))


