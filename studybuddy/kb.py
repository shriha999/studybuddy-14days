from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_docs(docs, chunk_size: int = 1000, chunk_overlap: int = 200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def get_embeddings(model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
    return HuggingFaceEmbeddings(model_name=model_name)
from langchain_chroma import Chroma
from studybuddy.loaders import load_all

PERSIST_DIR = "./chroma_db"
COLLECTION_NAME = "studybuddy"


def build_index(
    data_dir: str = "data",
    persist_directory: str = PERSIST_DIR,
    chunk_size: int = 1000,
    chunk_overlap: int = 200,
) -> Chroma:
    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=persist_directory,
    )
    if not store.get(limit=1)["ids"]:
        docs = load_all(data_dir)
        chunks = split_docs(docs, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
        store.add_documents(chunks)
    return store


def get_retriever(store: Chroma, search_type: str = "similarity", k: int = 4):
    if search_type == "mmr":
        return store.as_retriever(search_type="mmr", search_kwargs={"k": k})
    return store.as_retriever(search_kwargs={"k": k})