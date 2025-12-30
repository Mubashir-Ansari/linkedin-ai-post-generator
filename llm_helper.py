from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

# Model configuration
GROQ_MODEL_NAME = "llama-3.1-8b-instant"

def initialize_llm():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables. Please set it in your .env file.")

    groq_llm = ChatGroq(groq_api_key=api_key, model_name=GROQ_MODEL_NAME)
    return groq_llm

# Global LLM instance for convenience
llm = initialize_llm()

if __name__ == "__main__":
    response = llm.invoke("What is AI?")
    print(response.content)