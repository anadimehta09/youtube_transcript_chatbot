from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from yt_txt_chunking import result

embedding = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vector_store = Chroma.from_documents(
    documents=result,
    embedding=embedding,
    collection_name="yt",
    persist_directory="./yt_db"
)