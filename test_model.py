
from backend.model import analyze_sentiment

texts = [
    "I really love this application!",
    "Je suis très déçu par ce produit.",
    "Сегодня хорошая погода."
]

for text in texts:
    result = analyze_sentiment(text)

    print("\nTexte :", result["text"])
    print("Sentiment :", result["sentiment"])
    print("Scores :", result["scores"])
