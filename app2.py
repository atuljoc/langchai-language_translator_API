import os
from dotenv import load_dotenv
import ollama
load_dotenv()
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_ollama import ChatOllama




import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser



os.environ['OLLAMA_API_KEY']=os.getenv('OLLAMA_API_KEY')
os.environ['OPENAI_API_KEY']=os.getenv('OPENAI_API_KEY')
os.environ['LANGCHAIN_API_KEY']=os.getenv('LANGCHAIN_API_KEY')
os.environ['GROQ_API_KEY']=os.getenv(GROQ_API_KEY)
                                              



#prompttemplate
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","you are a helpul assistance ,pls reposnd to the question asked"),
        ("user","Question:{question}")
    ]
)
#steremlit framework
st.title("langcahin demo with llama2")
input_text=st.text_input("what question you have in mind")

## ollma llama2 model
llm = ChatGroq(model="openai/gpt-oss-20b")

output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
  st.write(chain.invoke({"question":input_text}))

