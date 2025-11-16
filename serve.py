from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langserve import add_routes
from dotenv import load_dotenvs
import os
from dotenv import load_dotenv

load_dotenv()
os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')  



model = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=groq_api
)

system_template = "Translate the following text into {language}"

prompt = ChatPromptTemplate.from_messages(
    [
        ('system', system_template),
        ('user', '{text}')
    ]
)

parser = StrOutputParser()

# Create chain
chain = prompt | model | parser

# FastAPI app
app = FastAPI(
    title="Langchain Server",
    version="1.0",
    description="Translator API using LangServe"
)

# ---------- FIX 1: CORS middleware (important) ----------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all
    allow_credentials=True,
    allow_methods=["*"],  # <-- critical for OPTIONS
    allow_headers=["*"],
)

# ---------- FIX 2: LangServe route ----------
add_routes(
    app,
    chain,
    path="/chain"          # auto creates /chain/invoke + /chain/batch
)

# Root test
@app.get("/")
def home():
    return {"status": "FastAPI running", "message": "Translator API working!"}

# Run server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
##Stop-Process -Id 22416 -Force
