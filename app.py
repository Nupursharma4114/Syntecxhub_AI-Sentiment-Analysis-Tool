from src.predict import predict_sentiment

print("=" * 50)
print("     AI Sentiment Analysis Tool")
print("=" * 50)

while True:
    review = input("\nEnter a review (or type 'exit' to quit): ")

    if review.lower() == "exit":
        print("\nThank you for using the Sentiment Analysis Tool!")
        break

    result = predict_sentiment(review)

    print(f"\nPredicted Sentiment: {result}")