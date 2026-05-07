reviews = [
    "The product quality is excellent and delivery was fast. Highly recommend!",
    "Poor customer service and the item arrived damaged. Very disappointed.",
    "Amazing features and great value for money. Love the design and functionality.",
    "Slow delivery and average quality. Could be better for the price.",
    "Outstanding performance and beautiful design. Worth every penny!",
    "Terrible experience. Product broke after one day. Waste of money."
]

positive_words = {
    "excellent", "fast", "recommend", "amazing", "great",
    "love", "outstanding", "beautiful", "worth",
    "good", "fantastic", "perfect"
}

negative_words = {
    "poor", "damaged", "disappointed", "slow",
    "average", "terrible", "broke", "waste",
    "bad", "awful", "horrible", "worst"
}

product_features = {
    "quality", "delivery", "service", "design",
    "functionality", "performance", "price",
    "value", "features"
}

positive_reviews = 0
negative_reviews = 0
total_score = 0

feature_count = {}

print("Customer Review Analytics Report:\n")

print("Review Sentiment Analysis:\n")

for i in range(len(reviews)):

    review = reviews[i].lower()

    review = review.replace(".", "")
    review = review.replace(",", "")
    review = review.replace("!", "")

    words = review.split()

    positive_found = []
    negative_found = []
    features_found = []

    score = 0

    for word in words:

        if word in positive_words:

            positive_found.append(word)
            score += 1
        if word in negative_words:

            negative_found.append(word)
            score -= 1

        if word in product_features:

            features_found.append(word)

            if word not in feature_count:
                feature_count[word] = 0

            feature_count[word] += 1

    if score > 0:
        sentiment = "POSITIVE"
        positive_reviews += 1

    elif score < 0:
        sentiment = "NEGATIVE"
        negative_reviews += 1

    else:
        sentiment = "NEUTRAL"

    total_score += score

    print("Review", i + 1, ":", sentiment, "(Score:", score, ")")

    if len(positive_found) > 0:
        print("Positive:", ", ".join(positive_found))
    else:
        print("Positive: none")

    if len(negative_found) > 0:
        print("Negative:", ", ".join(negative_found))
    else:
        print("Negative: none")

    if len(features_found) > 0:
        print("Features mentioned:", ", ".join(features_found))
    else:
        print("Features mentioned: none")

    print()

average_score = total_score / len(reviews)

print("Overall Analytics:\n")

print("Total Reviews:", len(reviews))
print("Positive Reviews:", positive_reviews)
print("Negative Reviews:", negative_reviews)
print("Average Sentiment Score:", round(average_score, 2))

print("\nMost Mentioned Features:\n")

sorted_features = sorted(
    feature_count.items(),
    key=lambda x: x[1],
    reverse=True
)

for feature, count in sorted_features:
    print(feature + ":", count, "mentions")

print("\nTop Customer Concerns:")
print("delivery issues, quality problems, service complaints")

print("\nTop Customer Compliments:")
print("excellent quality, great design, outstanding performance")