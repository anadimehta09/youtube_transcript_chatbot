from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from yt_txt_chunking import result
from dotenv import load_dotenv
load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vector_store = Chroma.from_texts(
    texts=result,
    embedding=embedding,
    collection_name="yt_store",
    persist_directory="./yt_db"
)