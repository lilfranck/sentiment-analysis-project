
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from backend.model import analyze_sentiment

# Création de l'application API
app = FastAPI(
    title="Multilingual Sentiment Analysis API",
    description="API for analyzing text sentiment using a pretrained multilingual model.",
    version="1.0.0"
)


# Structure des données reçues
class TextRequest(BaseModel):
    text: str = Field(
        ...,
        min_length=1,
        description="Text to analyze"
    )


# Route d'accueil
@app.get("/")
def home():
    return {
        "message": "Sentiment Analysis API is running!",
        "documentation": "/docs"
    }


# Route de vérification
@app.get("/health")
def health():
    return {"status": "healthy"}


# Route d'analyse des sentiments
@app.post("/analyze")
def analyze(request: TextRequest):

    if not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="The text cannot be empty."
        )

    try:
        result = analyze_sentiment(request.text)
        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Sentiment analysis failed: {str(error)}"
        )
