import os
import pandas as pd
from groq import Groq
from dotenv import load_dotenv
from difflib import get_close_matches

# -----------------------
# Load environment variables
# -----------------------
load_dotenv()
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")
print("Loaded API Key:", api_key[:5] + "…")  # confirm loaded

# -----------------------
# Initialize Groq client
# -----------------------
client = Groq(api_key=api_key)

# -----------------------
# Load CSV data
# -----------------------
csv_file = "pizza_reviews.csv"
if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)
    print(f"Loaded CSV with {len(df)} rows")
    print("CSV columns:", df.columns)
    # Map columns to 'question' and 'answer'
    df.rename(columns={"review_text": "question", "sentiment": "answer"}, inplace=True)
else:
    df = pd.DataFrame(columns=["question", "answer"])
    print("CSV not found. Starting with empty dataset.")

# -----------------------
# Fuzzy CSV search function
# -----------------------
def get_csv_answer(user_question, cutoff=0.6):
    """
    Search CSV for a relevant answer using fuzzy matching.
    Returns the sentiment if a close match is found, else None.
    """
    if "question" not in df.columns or "answer" not in df.columns:
        return None

    questions = df['question'].tolist()
    matches = get_close_matches(user_question, questions, n=1, cutoff=cutoff)
    
    if matches:
        matched_question = matches[0]
        answer = df[df['question'] == matched_question].iloc[0]['answer']
        return answer
    return None

# -----------------------
# Interactive loop
# -----------------------
print("\nType your question about pizza reviews. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").strip()
    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    # First, try CSV (fuzzy match)
    csv_answer = get_csv_answer(user_input)
    if csv_answer:
        print("CSV Answer:", csv_answer)
        continue

    # If no CSV match, query Groq LLaMA
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_input}
            ],
            model="llama-3.1-8b-instant"  # Use Groq model
        )
        print("Groq Answer:", chat_completion.choices[0].message.content)
    except Exception as e:
        print("Error:", e)
