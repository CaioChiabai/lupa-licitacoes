import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

MODELO = os.environ["LLM_MODELO"]
CREDENCIAIS = {
    "api_key": os.environ["LLM_API_KEY"],
    "base_url": os.environ["LLM_BASE_URL"],
}

api = OpenAI(**CREDENCIAIS, timeout=30, max_retries=3)