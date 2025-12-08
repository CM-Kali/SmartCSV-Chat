import os
import pandas as pd
from groq import Groq
from dotenv import load_dotenv
from difflib import get_close_matches


load_dotenv()
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    raise ValueError(" ERROR: GROQ_API_KEY not found in .env file")
print("Loaded Groq API Key:", api_key[:5] + "*****")


client = Groq(api_key=api_key)


csv_file = "pizza_reviews.csv"

if os.path.exists(csv_file):
    df = pd.read_csv(csv_file)
    print(f"Loaded CSV with {len(df)} rows")
    print("Columns:", df.columns)

    df.rename(columns={
        "review_text": "question",
        "sentiment": "answer"
    }, inplace=True)
else:
    df = pd.DataFrame(columns=["question", "answer"])
    print("⚠ CSV not found. Starting with empty dataset.")

def get_csv_answer(user_question, cutoff=0.6):
    if "question" not in df.columns or "answer" not in df.columns:
        return None

    questions = df["question"].tolist()
    matches = get_close_matches(user_question, questions, n=1, cutoff=cutoff)

    if matches:
        matched_question = matches[0]
        answer = df[df["question"] == matched_question].iloc[0]["answer"]
        return answer
    
    return None


print("\n Chatbot Ready! Ask anything about pizza reviews.")
print("Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye! ")
        break

    # First search in CSV using fuzzy match
    csv_answer = get_csv_answer(user_input)

    if csv_answer:
        print("CSV Answer:", csv_answer)
        continue

    # Otherwise query Groq LLaMA
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a helpful pizza review assistant."},
                {"role": "user", "content": user_input}
            ]
        )

        ai_message = response.choices[0].message.content
        print("Groq Answer:", ai_message)

    except Exception as e:
        print(" Error:", e)
