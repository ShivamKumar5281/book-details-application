from langchain_community.document_loaders import PyPDFDirectoryLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_mistralai import ChatMistralAI
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma

from langchain_core.prompts import ChatPromptTemplate
load_dotenv()
//data = PyPDFDirectoryLoader("C:/Users/HP/Downloads/mano-m-m-computer-system-architecture.pdf")
docs = data.load()
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 1000,
    chunk_overlap = 200
)
chunks = splitter.split_documents(docs) 
embedding_model = HuggingFaceEmbeddings()
vectorstore = Chroma(
    collection_name=chunks,
    embedding_function=embedding_model,
    persist_directory="chroma_db"
)

