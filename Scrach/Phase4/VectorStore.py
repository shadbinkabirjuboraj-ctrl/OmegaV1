import chromadb, uuid
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-l6-v2')
client = chromadb.EphemeralClient()
def create_collection():
    collection_name = f"Omega_Articles{uuid.uuid4().hex}"
    collection = client.create_collection(collection_name)
    return collection

def add_chunks(chunks, url, title, collection):
    chunks_from_article = chunks
    embeddings = model.encode(chunks)
    ids = [str(uuid.uuid4()) for _ in chunks_from_article]
    metadata = []
    for _ in chunks:
        metadata.append({"Url": url, "Title": title})
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadata
    )
    records = collection.get(include=["embeddings", "metadatas"])
    return records

def retrive(question, collection ,k=6):
    question_emmbedding = model.encode(question).tolist()
    result = collection.query(
        query_embeddings=[question_emmbedding],
        n_results=k,
        include=["documents", "metadatas", "distances"]
    )
    return result