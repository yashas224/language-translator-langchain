from dotenv import load_dotenv
from langchain_groq import ChatGroq
from fastapi import FastAPI
from langserve import add_routes

app = FastAPI(title="language translator AI Appplication")


load_dotenv()

llm = ChatGroq(
    model="qwen/qwen3.6-27b",
    temperature=0,
    max_tokens=None,
    reasoning_format="parsed",
    timeout=None,
    max_retries=2
)

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

template = ChatPromptTemplate(
    [
        ("system", "You are a AI assistant that translates the statements to {output_language} Language "),
        ("human", "{user_input}"),
    ]
)

chain = template | llm | StrOutputParser()


@app.get("/")
async def health():
    return "LLM APP Healthy"

add_routes(app=app,runnable=chain,path="/ask")