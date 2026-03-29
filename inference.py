import torch
import pickle
import random

from transformers import AutoTokenizer, AutoModelForSequenceClassification
from responses import responses


# load tokenizer
tokenizer = AutoTokenizer.from_pretrained("model")

# load model
model = AutoModelForSequenceClassification.from_pretrained("model")

# load label encoder
le = pickle.load(open("model/label_encoder.pkl", "rb"))


def predict(text):

    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)

    outputs = model(**inputs)

    predicted_class = torch.argmax(outputs.logits).item()

    intent = le.inverse_transform([predicted_class])[0]

    response = random.choice(responses.get(intent, ["Sorry, I don't understand."]))

    return intent, response
