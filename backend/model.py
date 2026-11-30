
import torch
from transformers import pipeline

# Nom du modèle Hugging Face
MODEL_NAME = "clapAI/mmBERT-small-multilingual-sentiment"

# Détection automatique du matériel disponible
DEVICE = 0 if torch.cuda.is_available() else -1

# Chargement du modèle
classifier = pipeline(
    "text-classification",
    model=MODEL_NAME,
    tokenizer=MODEL_NAME,
    device=DEVICE
)


def analyze_sentiment(text: str):
    """
    Analyse le sentiment d'un texte et retourne
    les scores pour chaque classe.
    """

    if not text or not text.strip():
        raise ValueError("Le texte ne peut pas être vide.")

    predictions = classifier(text, top_k=3)

    # Gestion des différentes formes de sortie
    if isinstance(predictions[0], list):
        predictions = predictions[0]

    # Trier les résultats du score le plus élevé au plus faible
    predictions = sorted(
        predictions,
        key=lambda item: item["score"],
        reverse=True
    )

    return {
        "text": text,
        "sentiment": predictions[0]["label"],
        "scores": [
            {
                "label": item["label"],
                "score": round(item["score"], 4)
            }
            for item in predictions
        ]
    }
