# !pip install -U langchain langchain-google-genai google-generativeai faiss-cpu
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RnunablePassthrough

load_dotenv()

llm = ChatGoogleGenerativeAI( 
    model = "gemini-2.5-flash",
    api_key=os.getenv("GOOGLE_API_KEY")
    temperature = 0.3,
    max_output_tokens = 256,
)
llm.invoke("hi")

document = [
    Document(page_content="Hi My name is Prasanna"),
    Document(page_content="age 24"),
    Document(page_content="I live in Bangalore"),
]

embeddings = GoogleGenerativeAIEmbeddings(
      model = "models/gemini-embedding-001"
)

vectorstores = FAISS.from_documents(
    documents= document,
    embedding= embeddings
)
retriever = vectorstores.as_retriever()
retriever.invoke("who is me")


prompt = ChatPromptTemplate.from_template("""
You are an helpful Ai Assistant.
Answer the question based only the following context below.
If the answer is not in the context, say "I dont know".

context: {context}
question: {question}
""")
def format_docs(docs):
  print("\n\n".join(doc.page_content for doc in docs))
  return "\n\n".join(doc.page_content for doc in docs)
rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)
rag_chain.invoke("whats your name")