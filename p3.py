import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

df = pd.read_csv("feedback_tokens.csv")

words = []

for text in df["tokens"]:
    for word in text.split():
        words.append(word)

count = Counter(words)
top = count.most_common(15)

for word, num in top:
    print(word, num)

names = []
nums = []

for word, num in top:
    names.append(word)
    nums.append(num)

plt.barh(names, nums)
plt.xlabel("Frequency")
plt.ylabel("Word")
plt.title("Top 15 Frequent Words")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("feedback_word_freq.png")
plt.close()
