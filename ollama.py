from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama

import streamlit as st
import os

from dotenv import load_dotenv

load_dotenv()

#Environment variable call

# os.environ["OPENAI_API_KEY"] = st.secrets["OPENAI_API_KEY"]
os.environ["LANGCHAIN_API_KEY"] =os.getenv("LANGCHAIN_API_KEY")

os.environ["LANGCHAIN_API_KEY"] = "true"


prompt =ChatPromptTemplate.from_messages(
    [
        ("system","you are a helpful assistant that helps answer questions about the world"),
        ("user","Question:{question}")
    ]
)

#steamlit
st.title("Langchain with demo open AI API and ollama 2")
input_text=st.text_input("Ask a question about the world or anything")

#open AI LLM call

llm=Ollama(model="tinyllama")
output_parser=StrOutputParser()

#chain 

chain=prompt|llm|output_parser
if input_text:
    st.write(chain.invoke({"question":input_text}))