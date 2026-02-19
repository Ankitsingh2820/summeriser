import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

nltk.download("punkt")
nltk.download("stopwords")


def extract_keywords(text, max_keywords=5):
    stop_words = set(stopwords.words("english"))
    words = word_tokenize(text.lower())

    keywords = []
    for w in words:
        if w.isalnum() and w not in stop_words and len(w) > 5:
            keywords.append(w)

    return list(dict.fromkeys(keywords))[:max_keywords]


def generate_questions(summary_text):
    questions = []

    if not summary_text or len(summary_text) < 80:
        return questions

    keywords = extract_keywords(summary_text)
    sentences = sent_tokenize(summary_text)

    # Fallback topic
    topic = keywords[0] if keywords else "the given concept"

    # 1️⃣ Conceptual (NOT vague)
    questions.append((
        "Conceptual",
        f"Explain the core idea of {topic} and describe how it fits into modern engineering or computing systems.",
        ""
    ))

    # 2️⃣ Analytical (cause–effect)
    questions.append((
        "Analytical",
        f"Analyze how {topic} affects system performance, efficiency, or reliability. Support your answer with reasoning.",
        ""
    ))

    # 3️⃣ Practical / Real-world
    questions.append((
        "Practical",
        f"Consider a real-world application where {topic} is essential. Explain how it is implemented and why it matters.",
        ""
    ))

    # 4️⃣ Trade-off / Evaluation
    questions.append((
        "Evaluation",
        f"Evaluate the advantages and limitations of using {topic} in large-scale systems.",
        ""
    ))

    # 5️⃣ Case Study
    questions.append((
        "Case Study",
        f"You are designing an engineering solution involving {topic}. What challenges may arise, and how would you address them?",
        ""
    ))

    # 6️⃣ Assignment (structured, not vague)
    questions.append((
        "Assignment",
        f"Write an assignment on {topic} covering its background, working principle, real-world applications, challenges, and future scope.",
        ""
    ))

    return questions
