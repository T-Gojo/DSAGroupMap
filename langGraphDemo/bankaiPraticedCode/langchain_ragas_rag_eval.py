import os
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

from ragas import evaluate
from ragas.metrics import (
    context_precision,
    context_recall,
    faithfulness,
    answer_relevancy
)
from datasets import Dataset

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-lite",  # Different model = different quota pool
    temperature=0.3,
    api_key= GOOGLE_API_KEY,
    max_tokens=None,
    timeout=300,  # Increased timeout for RAGAS evaluation
)
embeddings = GoogleGenerativeAIEmbeddings(
    model = "models/gemini-embedding-001",
    api_key=GOOGLE_API_KEY
)

loader = PyPDFLoader("Prasanna_Parida_3_6Yrs.pdf")
documents = loader.load()

### for simple string docs use below approach
# documents = [
#     Document(page_content="Hi My name is Prasanna"),
#     Document(page_content="age 24"),
#     Document(page_content="I live in Bangalore"),
# ]

text_splitter = RecursiveCharacterTextSplitter(chunk_size = 500, chunk_overlap=200)

chunks = text_splitter.split_documents(documents)

vectorstore = FAISS.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

system_prompt = (
    "You are a helpful assistant."
    "Use the following pieces of retrieved context to answer."
    "If you dont know the answer or the information is not present- Say I do not know."
    "\n\n"
    "{context}"
)

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}")
])

# Create Document Chain
qa_chain = create_stuff_documents_chain(llm, prompt)

rag_chain = create_retrieval_chain(retriever, qa_chain)

# Define test questions - REDUCED TO 2 TO SAVE API QUOTA
test_questions = [
    "who am i?",
    "what certifications do I have?",
]

# Run RAG pipeline for each question and collect data
questions = []
answers = []
contexts = []
ground_truths = []

for query in test_questions:
    response = rag_chain.invoke({"input": query})
    
    # Extract answer
    answer = response["answer"]
    
    # Extract contexts (retrieved documents)
    retrieved_contexts = [doc.page_content for doc in response["context"]]
    
    questions.append(query)
    answers.append(answer)
    contexts.append(retrieved_contexts)
    
    print(f"\nQuestion: {query}")
    print(f"Answer: {answer}")
    print(f"Retrieved {len(retrieved_contexts)} contexts")
    print("-" * 80)

# Optional: Add ground truth if you have reference answers
ground_truths = [
    "Prasanna Parida",
    "Google Cloud Professional Data Engineer, Professional Cloud Architect, Associate Cloud Engineer, Cloud Digital Leader, AZ-900, Python Developer Certification",
]

# Create evaluation dataset
eval_data = {
    "question": questions,
    "answer": answers,
    "contexts": contexts,
    "ground_truth": ground_truths
}

dataset = Dataset.from_dict(eval_data)

print("\n" + "="*80)
print("RUNNING RAGAS EVALUATION...")
print("="*80 + "\n")

# Run evaluation with LLM and embeddings passed to evaluate()
result = evaluate(
    dataset,
    metrics=[
        context_precision,
        context_recall,
        faithfulness,
        answer_relevancy
    ],
    llm=llm,
    embeddings=embeddings,
    raise_exceptions=True  # Show errors if they occur
)

print("\n" + "="*80)
print("EVALUATION RESULTS:")
print("="*80)
print(result)
print("\nMetric Explanations:")
print("- Faithfulness (0-1): How well the answer is grounded in retrieved context")
print("- Answer Relevancy (0-1): How relevant the answer is to the question")
print("- Context Precision (0-1): How relevant the retrieved contexts are")
print("- Context Recall (0-1): How much of the needed information was retrieved")