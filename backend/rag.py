



from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

PERSIST_DIR = "db"


def create_vector_store(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    docs = splitter.create_documents([text])

    vectordb = Chroma.from_documents(
        documents=docs,
        embedding=embedding,
        persist_directory=PERSIST_DIR
    )

    # ❌ REMOVE THIS LINE (important)
    # vectordb.persist()

    return vectordb


def load_vector_store():
    return Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embedding
    )


def retrieve_context(vectordb, query):
    docs = vectordb.similarity_search(query, k=3)
    return "\n".join(doc.page_content for doc in docs)