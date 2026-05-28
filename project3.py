from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

emails = [
    "Win money now",
    "Your account is blocked",
    "Meeting at 5 PM",
    "Project submission tomorrow"
]

labels = ["phishing", "phishing", "safe", "safe"]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(emails)

model = MultinomialNB()
model.fit(X, labels)

test = ["venkatasivakumar20@gmail.com"]
test_vector = vectorizer.transform(test)

prediction = model.predict(test_vector)

print("Prediction:", prediction[0])