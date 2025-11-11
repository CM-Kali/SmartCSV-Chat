# Groq CSV Chat

A lightweight Python project that answers user questions using two sources:
1. **Your own dataset** (CSV file)
2. **Groq LLaMA models** (fallback when dataset has no answer)

This ensures extremely fast replies when the answer exists in your dataset and uses the Groq API only when necessary.

---

## 🚀 Features

✅ Reads your CSV dataset  
✅ Answers using fuzzy matching  
✅ Falls back to Groq LLaMA model  
✅ Interactive command-line chat  
✅ Easy to customize  
✅ Works inside venv  
✅ Lightweight and fast  


## 📂 Project Structure
```
project/
│
├── main.py
├── pizza_reviews.csv
├── .env
├── requirements.txt
└── README.md
```

## 🛠 Requirements

Create a `requirements.txt` file:
```
groq
python-dotenv
pandas
```
yaml


Install dependencies:
```
pip install -r requirements.txt
```


---

## 🔑 Setup

Create a `.env` file:

GROQ_API_KEY=your_groq_api_key_here



---

## ▶️ Run the Project
```
python main.py
```


Example:

You: toppings were missing
CSV Answer: negative



If no match exists:

You: what is pizza?
Groq Answer: (model-generated response)



---

## 📄 How It Works

1. You type a question.
2. The app searches your CSV file using fuzzy matching.
3. If a close match is found → return dataset answer.
4. Otherwise → query Groq API.
5. The program keeps running until you type `exit`.

---

## 💡 Customize

You can replace `pizza_reviews.csv` with your own dataset:

Example structure:

question,answer
How was the pizza?,The pizza was amazing
Was the crust good?,Yes the crust was crispy



Make sure your CSV has *at minimum*:

- `question`
- `answer`

Or rename them in code.

---

## ✨ Future Improvements

✅ Add embedding-based search  
✅ Add API server (FastAPI or Flask)  
✅ Add chatbot UI in Flutter  
✅ Add logging  

---

## 📬 Contact

Created by **CMADEEL**

If you want help upgrading this project, feel free to ask!

---

# ✅ Repository Description (for GitHub)

A lightweight chat system that answers questions from your CSV dataset using fuzzy matching and falls back to Groq LLaMA models when no dataset match is found. Fast, simple, and perfect for custom dataset QA systems.
