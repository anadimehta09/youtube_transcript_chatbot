from langchain_text_splitters import RecursiveCharacterTextSplitter
from youtube_chatbot_indexing import transcript_text
from dotenv import load_dotenv


spliter = RecursiveCharacterTextSplitter(
    chunk_size= 900,
    chunk_overlap= 100
)

result = spliter.split_text(transcript_text)
