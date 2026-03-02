import chromadb
from chromadb.config import Settings as ChromaSettings
from app.core.config import settings


class ChromaDBManager:
    client: chromadb.HttpClient = None


chromadb_manager = ChromaDBManager()


async def connect_to_chroma():
    chromadb_manager.client = chromadb.HttpClient(
        host=settings.CHROMADB_HOST,
        port=settings.CHROMADB_PORT,
        settings=ChromaSettings(allow_reset=True)
    )


def get_chroma_client():
    return chromadb_manager.client


#  මේවා අලුතෙන් add කරන්න ↓

def get_hr_collection():
    """HR Policies collection එක return කරනවා"""
    client = get_chroma_client()
    return client.get_or_create_collection(
        name="hr_policies",
        metadata={"hnsw:space": "cosine"}
    )


def add_documents(texts: list[str], metadatas: list[dict] = None, ids: list[str] = None):
    """Documents ChromaDB එකට add කරනවා"""
    import uuid
    collection = get_hr_collection()
    
    if not ids:
        ids = [str(uuid.uuid4()) for _ in texts]
    if not metadatas:
        metadatas = [{} for _ in texts]
    
    collection.add(
        documents=texts,
        ids=ids,
        metadatas=metadatas
    )
    return {"added": len(texts)}


def search_documents(query: str, n_results: int = 3) -> list[str]:
    """Query එකට අදාළ documents search කරනවා"""
    collection = get_hr_collection()
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    return results["documents"][0]