import os
from dotenv import load_dotenv

load_dotenv()  # this loads variables from .env into environment
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "llama-3.1-8b-instant"

from dotenv import load_dotenv
print("dotenv imported OK")