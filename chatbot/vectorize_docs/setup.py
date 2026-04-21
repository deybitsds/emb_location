PERSIST_DIRECTORY="chatbot/vectorStore/chroma_db"

MANUAL_COLLECTION_NAME="manual_cloud_vector_db" #manual_cloud_vector_db
VIDEO_COLLECTION_NAME="video_cloud_vector_db" #video_cloud_vector_db

DOC_MANUAL="chatbot/documentation/manual-cloud.md"
DOC_VIDEO="chatbot/documentation/doc-cloud.jsonl"

# MODELS USED
from config.env import env
api_key_llm = env("API_KEY_OPEN_ROUTER")
base_url_llm = env("BASE_URL_OPEN_ROUTER")

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI

MODEL_RAG = HuggingFaceEmbeddings(
    model_name="BAAI/bge-m3",
    model_kwargs={'device': 'cpu'}
)

LLM_USED = ChatOpenAI(
    model='google/gemini-2.5-flash-lite',
    temperature = 0,
    max_retries=8, 
    request_timeout=45,
    api_key=api_key_llm,
    base_url=base_url_llm,
)
