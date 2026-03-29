# 🤖 NLP Intent Classification Chatbot

An intelligent chatbot powered by **BERT (Bidirectional Encoder Representations from Transformers)** that classifies user intents and generates contextual responses. Built with a Flask web interface for real-time chat interaction.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?logo=flask)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Transformers-yellow?logo=huggingface)
![BERT](https://img.shields.io/badge/BERT-NLP_Model-orange)

---

## 📌 Overview

This project fine-tunes a **BERT-base-uncased** model on an intent classification dataset to understand user queries across **150+ intent categories** — including banking, travel, food, entertainment, smart home, and more. The chatbot provides relevant, human-like responses based on the predicted intent.

### Key Features

- 🧠 **BERT-based Intent Classification** — Fine-tuned transformer model for accurate intent detection
- 💬 **150+ Supported Intents** — Covers banking, travel, food, weather, reminders, and more
- 🌐 **Flask Web Interface** — Clean, modern dark-themed chat UI
- ⚡ **Real-time Predictions** — Instant intent classification and response generation
- 🎯 **Confidence Display** — Shows detected intent alongside each response

---

## 🏗️ Project Structure

```
NLP-INTENT-CLASSIFICATION-CHATBOT/
├── app.py                # Flask web server with chat UI
├── train.py              # BERT model training script
├── inference.py          # Model loading & prediction logic
├── responses.py          # Intent-to-response mappings (150+ intents)
├── intents_list.txt      # List of all supported intents
├── requirements.txt      # Python dependencies
├── data/
│   ├── data_full.json    # Full intent classification dataset
│   └── dataset.csv       # CSV version of the dataset
├── model/                # Trained model artifacts
│   ├── model.safetensors
│   ├── config.json
│   ├── tokenizer.json
│   ├── tokenizer_config.json
│   └── label_encoder.pkl
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Anuj5174/NLP-INTENT-CLASSIFICATION-CHATBOT.git
   cd NLP-INTENT-CLASSIFICATION-CHATBOT
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Linux/Mac
   .venv\Scripts\activate           # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Training the Model

> **⚠️ Required:** The trained model is not included in the repository due to file size constraints (~268MB). You must train the model before running the chatbot.

```bash
python train.py
```

This will:
- Load the dataset from `data/data_full.json`
- Fine-tune BERT on 25 selected intents
- Save the trained model, tokenizer, and label encoder to `model/`
- Training takes ~10-15 minutes on a GPU, longer on CPU

### Running the Chatbot

```bash
python app.py
```

Open your browser and navigate to **http://localhost:5000** to start chatting!

---

## 🛠️ Tech Stack

| Component        | Technology                          |
|-----------------|-------------------------------------|
| **NLP Model**   | BERT (bert-base-uncased)            |
| **Framework**   | HuggingFace Transformers            |
| **Backend**     | Flask                               |
| **ML Training** | PyTorch, Scikit-learn               |
| **Frontend**    | HTML, CSS, JavaScript (embedded)    |

---

## 💬 Supported Intent Categories

<details>
<summary>Click to expand full list (150+ intents)</summary>

| Category | Intents |
|----------|---------|
| **Banking & Finance** | `balance`, `bill_balance`, `bill_due`, `credit_limit`, `credit_score`, `transactions`, `transfer`, `pay_bill`, `min_payment`, `interest_rate`, `direct_deposit`, `spending_history` |
| **Travel** | `book_flight`, `book_hotel`, `car_rental`, `flight_status`, `lost_luggage`, `carry_on`, `international_visa`, `travel_suggestion`, `travel_alert`, `travel_notification` |
| **Food & Cooking** | `recipe`, `calories`, `nutrition_info`, `meal_suggestion`, `cook_time`, `ingredients_list`, `ingredient_substitution`, `food_last` |
| **Smart Home & Devices** | `smart_home`, `sync_device`, `find_phone`, `play_music`, `next_song`, `update_playlist`, `change_volume` |
| **Utilities** | `weather`, `time`, `timer`, `alarm`, `calculator`, `translate`, `directions`, `distance`, `traffic` |
| **Account Management** | `account_blocked`, `freeze_account`, `pin_change`, `report_fraud`, `report_lost_card`, `new_card`, `damaged_card` |
| **General** | `greeting`, `goodbye`, `thank_you`, `tell_joke`, `fun_fact`, `meaning_of_life`, `are_you_a_bot`, `what_is_your_name` |

</details>

---

## 📊 How It Works

```
User Input → BERT Tokenizer → BERT Model → Intent Prediction → Response Selection → Chat Response
```

1. **User** types a message in the chat interface
2. **Tokenizer** converts the text into BERT-compatible tokens
3. **BERT Model** classifies the input into one of the trained intent categories
4. **Response Engine** selects a random response from the matched intent's response pool
5. **Chat UI** displays the response along with the detected intent tag

---

## 📸 Screenshots

The chatbot features a sleek, dark-themed chat interface with:
- Real-time message bubbles (user & bot)
- Intent tags displayed below each bot response
- Gradient header with modern design

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -m 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Anuj** — [@Anuj5174](https://github.com/Anuj5174)

---

<p align="center">Made with ❤️ using BERT and Flask</p>
