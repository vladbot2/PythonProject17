import pandas as pd
from nltk import bigrams
from collections import Counter

df = pd.read_csv("feedback_tokens.csv")

words = []

for text in df["tokens"]:
    for word in text.split():
        words.append(word)

allBigrams = list(bigrams(words))
count = Counter(allBigrams)
top = count.most_common(10)

data = []

for bg, num in top:
    data.append([" ".join(bg), num])

table = pd.DataFrame(data, columns=["bigram", "frequency"])

print(table)

table.to_csv("feedback_bigrams.csv", index=False)
