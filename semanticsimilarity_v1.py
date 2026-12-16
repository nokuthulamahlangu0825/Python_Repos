# Import the tools we need
import pandas as pd
import spacy
from spacytextblob.spacytextblob import SpacyTextBlob


# Load the English language model
nlp = spacy.load("en_core_web_md")

# Add the sentiment analyser
nlp.add_pipe("spacytextblob")

# Step 1: Read the reviews file
file = "Datafiniti_Amazon_Consumer_Reviews_of_Amazon_Products_May19.csv"
data = pd.read_csv(file)

# Step 2: Remove rows that don't have reviews
data = data.dropna(subset=["reviews.text"])

# Step 3: Create a function to check sentiment
def check_sentiment(review):

    doc = nlp(review)
    polarity = doc._.blob.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# Step 4: Apply sentiment analysis to all reviews
data["Sentiment"] = data["reviews.text"].apply(check_sentiment)

# Step 5: Show results
print(data[["reviews.text", "Sentiment"]].head())
