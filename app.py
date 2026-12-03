import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GROQ_API_KEY")

if key:
    print("Groq key loaded.")
else:
    print("Groq key is missing.")