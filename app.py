
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_chroma import Chroma

load_dotenv()



persist_directory = "chroma_db"
collection_name = "rag_collection"
file_path = "C:/Users/HP/Downloads/mano-m-m-computer-system-architecture.pdf"
loader = PyPDFLoader(file_path)
docs = loader.load()


# Embeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
      chunk_overlap=150
      )
chunks = text_splitter.split_documents(docs)


vector_store = Chroma(
    collection_name="example_collection",
    embedding_function=embeddings,
    persist_directory="./chroma_db",  # Where to save data locally, remove if not necessary
)
vector_store.add_documents(chunks)


retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs = {
        "k":3
    }
)
llm = ChatMistralAI(model = "mistral-small-2506" )
#prompt template
prompt = ChatPromptTemplate.from_messages([
   ("system",
    
    """ 
    You are a helpful AI assistant. Use only the provided context to answer the question.
     If the answer is not present in the context,
    say: "I could not fid the answer in the document."
"""
),
("human",
   """ 
 Context: {context}
 Question : {question}
"""
 )

])
print("RAG system is created")
print("press 0 to exit")
while True:
    query = input("You : ")
    if query == "0":
        break
    docs = retriever.invoke(query)
    if not docs:
        print(" No relevant documents found")
        continue
    print(f"docs length : {len(docs)}")
    context= " ".join(
        [doc.page_content for doc in docs]
    )
    final_prompt = prompt.invoke({
        "context" :context,
        "question":query
    })
    response = llm.invoke(final_prompt)
    print(f"\n AI: {response.content}")