from langchain_text_splitters import RecursiveCharacterTextSplitter
from youtube_chatbot_indexing import transcript_text


spliter = RecursiveCharacterTextSplitter(
    chunk_size= 100,
    chunk_overlap= 10
)

result = spliter.split_text(transcript_text)
