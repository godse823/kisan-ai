from langchain_huggingface import (ChatHuggingFace, HuggingFaceEndpoint)
from  dotenv import load_dotenv

from pathlib import Path
import os

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env")

class LLMService: 
    def __init__(self):
        token = os.getenv("HUGGINGFACEHUB_API_TOKEN")

        if not token:
            raise ValueError("Huggingface api token is not found in .env")

        model_id = os.getenv("HF_MODEL_ID", "Qwen/Qwen2.5-7B-Instruct")

        self.llm = HuggingFaceEndpoint(
            repo_id = model_id,
            task="text-generation",
            max_new_tokens=512,
            do_sample=True,
            temperature=0.3,
            top_p=0.9,
            repetition_penalty=1.05,
            huggingfacehub_api_token=token
        )
        self.char_model = ChatHuggingFace(llm = self.llm)

    def generate_response(self, messages) :
        response = self.char_model.invoke(messages)
        return response.content

