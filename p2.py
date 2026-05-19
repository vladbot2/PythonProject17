import pandas as pd
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

df = pd.read_csv("feedback_clean.csv")
stopWords = stopwords.words("english")

allTokens = []
goodTokens = []
result = []

for text in df["clean"]:
    tokens = word_tokenize(text)
    allTokens += tokens

    cleanTokens = []

    for word in tokens:
        if word not in stopWords and len(word) >= 3:
            cleanTokens.append(word)
            goodTokens.append(word)

    result.append(" ".join(cleanTokens))

df["tokens"] = result
df.to_csv("feedback_tokens.csv", index=False)

print("tokens before:", len(allTokens))
print("tokens after:", len(goodTokens))
