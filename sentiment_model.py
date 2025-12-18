from transformers import pipeline

# Load pretrained sentiment analysis model
sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def analyze_sentiment(text):
    """
    Analyze sentiment of given text.
    Returns label and confidence score.
    """
    result = sentiment_pipeline(text)[0]
    label = result["label"]
    score = round(result["score"], 2)

    return label, score
