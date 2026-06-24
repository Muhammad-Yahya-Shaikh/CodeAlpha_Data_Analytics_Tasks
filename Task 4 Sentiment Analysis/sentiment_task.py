import pandas as pd
from textblob import TextBlob

try:
    df = pd.read_csv("scraped_quotes.csv", encoding='latin1')
    print("✅ System: Data successfully loaded for Sentiment Analysis!\n")
except FileNotFoundError:
    print("❌ Error: 'scraped_quotes.csv' file not found!")
    exit()

def get_sentiment(text):
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0:
        return 'Positive'
    elif analysis.sentiment.polarity < 0:
        return 'Negative'
    else:
        return 'Neutral'

df['Sentiment'] = df['Quote'].apply(get_sentiment)

print("=" * 50)
print("🧠 SENTIMENT ANALYSIS RESULTS (SAMPLE)")
print("=" * 50)
print(df[['Quote', 'Sentiment']].head(5))
print("=" * 50 + "\n")

print("📊 SENTIMENT DISTRIBUTION:")
sentiment_counts = df['Sentiment'].value_counts()
print(sentiment_counts)

df.to_csv("quotes_with_sentiment.csv", index=False)
print("\n💾 Success: Results saved to 'quotes_with_sentiment.csv'!")