import os
from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace

load_dotenv()


def get_llm() -> ChatHuggingFace:

    llm = HuggingFaceEndpoint(
        repo_id=os.environ["HF_MODEL_ID"],
        task="text-generation",
        provider="auto",
        max_new_tokens=2048,
        do_sample=False,
        huggingfacehub_api_token=os.environ[
            "HUGGINGFACEHUB_API_TOKEN"
        ]
    )

    chat_model = ChatHuggingFace(llm=llm)

    return chat_model