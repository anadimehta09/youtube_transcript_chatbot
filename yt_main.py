from langchain_core.prompts import ChatPromptTemplate ,MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from retrieval_yt import retrieved_result , user_input
load_dotenv()

model1 = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
model2 = ChatOpenAI(model="gpt-3.5-turbo-instruct")

model = model2.with_fallbacks([model1])

prompt = ChatPromptTemplate.from_template(
    "You are a professional helper you have to find the similarity from the given {context} and user's query {query} and then you have to answer in the points and if the answer is not in the context simply say i dont have the knowledge of this "
)
parser = StrOutputParser()
chain = prompt|model|parser

answer = chain.invoke({
    "context": retrieved_result,
    "query" : user_input
})

print(answer)
