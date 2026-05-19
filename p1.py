import pandas as pd
import re

data = [
    "The product quality is very good and delivery was fast.",
    "I like the design, but the battery life could be better.",
    "Customer support was friendly and solved my problem quickly.",
    "The package arrived late and the box was damaged.",
    "Great price, good quality, and easy to use every day.",
    "The app is slow sometimes, but the product works well.",
    "I am happy with this purchase and would buy again.",
    "The material feels cheap and not very strong.",
    "Fast shipping and excellent customer service.",
    "The product is useful, simple, and comfortable.",
    "I had problems with setup, but support helped me.",
    "Good quality for the price, nothing special but reliable.",
    "The screen is bright and the sound quality is clear.",
    "Bad packaging, but the product itself is good.",
    "Very good experience, I recommend this product."
]

df = pd.DataFrame({"review": data})
df.to_csv("feedback.csv", index=False)

df = pd.read_csv("feedback.csv")

clean = []

for text in df["review"]:
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    clean.append(text)

df["clean"] = clean
df.to_csv("feedback_clean.csv", index=False)

words = []

for text in df["clean"]:
    words.append(len(text.split()))

print("rows:", len(df))
print("average words:", sum(words) / len(words))
