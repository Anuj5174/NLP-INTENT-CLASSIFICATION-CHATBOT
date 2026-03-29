import pandas as pd
import json

with open("data/data_full.json", "r") as f:
    data = json.load(f)

# Combine all splits (train, val, test, oos variants) into one DataFrame
rows = []
for key, samples in data.items():
    for sample in samples:
        rows.append({"text": sample[0], "intent": sample[1]})

df = pd.DataFrame(rows)

print(df.head())
selected_intents = df['intent'].unique()[:25]
df = df[df['intent'].isin(selected_intents)]
print(df.intent.value_counts())

from sklearn.preprocessing import LabelEncoder

le = LabelEncoder()

df['label'] = le.fit_transform(df['intent'])

num_labels = len(df['label'].unique())

print("Number of intents:", num_labels)

from sklearn.model_selection import train_test_split

train_texts, val_texts, train_labels, val_labels = train_test_split(
    df['text'],
    df['label'],
    test_size=0.1,
    random_state=42
)

from transformers import BertTokenizer

tokenizer = BertTokenizer.from_pretrained("bert-base-uncased")

train_encodings = tokenizer(
    list(train_texts),
    truncation=True,
    padding=True,
    max_length=64
)

val_encodings = tokenizer(
    list(val_texts),
    truncation=True,
    padding=True,
    max_length=64
)

import torch

class IntentDataset(torch.utils.data.Dataset):

    def __init__(self, encodings, labels):
        self.encodings = encodings
        self.labels = labels

    def __getitem__(self, idx):
        item = {key: torch.tensor(val[idx]) for key, val in self.encodings.items()}
        item["labels"] = torch.tensor(self.labels[idx])
        return item

    def __len__(self):
        return len(self.labels)

train_dataset = IntentDataset(train_encodings, train_labels.tolist())
val_dataset = IntentDataset(val_encodings, val_labels.tolist())

from transformers import BertForSequenceClassification

model = BertForSequenceClassification.from_pretrained(
    "bert-base-uncased",
    num_labels=num_labels
)

from transformers import Trainer, TrainingArguments

training_args = TrainingArguments(
    output_dir="./results",
    num_train_epochs=3,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=16,
    evaluation_strategy="epoch",
    logging_dir="./logs",
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_dataset,
    eval_dataset=val_dataset
)

trainer.train()

model.save_pretrained("./intent_model")
tokenizer.save_pretrained("./intent_model")

# import pickle

# with open("intent_model/label_encoder.pkl", "wb") as f:
#     pickle.dump(le, f)
import pickle
pickle.dump(le, open("model/label_encoder.pkl","wb"))