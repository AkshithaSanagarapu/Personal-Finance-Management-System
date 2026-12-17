from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics.pairwise import cosine_similarity
EXAMPLES = {'Food': ['grocery supermarket', 'restaurant dinner', 'coffee lunch'], 'Transport': ['bus train ticket', 'fuel petrol', 'uber taxi'], 'Housing': ['rent apartment', 'mortgage housing'], 'Utilities': ['electricity bill', 'water internet bill'], 'Shopping': ['clothes shoes', 'online shopping'], 'Health': ['pharmacy medicine', 'doctor hospital'], 'Entertainment': ['movie cinema', 'music subscription']}

def categorize(text, history=()):
    pairs = [(s, c) for c, ss in EXAMPLES.items() for s in ss] + list(history)
    vectorizer = TfidfVectorizer(tokenizer=wordpunct_tokenize, token_pattern=None)
    X = vectorizer.fit_transform([s for s, c in pairs])
    q = vectorizer.transform([text])
    if not q.nnz:
        return 'Other'
    model = RandomForestClassifier(n_estimators=80, random_state=42).fit(X, [c for s, c in pairs])
    nearest = cosine_similarity(q, X)[0]
    return pairs[int(nearest.argmax())][1] if nearest.max() >= 0.5 else str(model.predict(q)[0])
