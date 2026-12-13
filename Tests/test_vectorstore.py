import pytest
from Scrach.Phase4.VectorStore import create_collection, add_chunks, retrive, client

@pytest.fixture
def collection():
    test_collection = create_collection()
    yield test_collection
    client.delete_collection(name=test_collection.name)

@pytest.fixture
def sample_chunks():
    return [
        "Python is a programming language used for software development.",
        "Machine learning uses algorithms to learn patterns from data.",
        "ChromaDB is a vector database used to store and retrieve embeddings."
    ]

def test_collection_creation():
    collection1 = create_collection()
    collection2 = create_collection()
    try:
        assert collection1 is not None
        assert collection1.count() == 0
        assert collection1.name != collection2.name

    finally:
        client.delete_collection(name=collection1.name)
        client.delete_collection(name=collection2.name)
        # TEST 2: Adding chunks
def test_add_chunks(collection, sample_chunks):
    add_chunks(
        sample_chunks,
        "https://example.com",
        "Test Article",
        collection
    )
    records = collection.get()
    assert collection.count() == 3
    assert len(records["documents"]) == 3
    assert len(records["ids"]) == 3
    for metadata in records["metadatas"]:
        assert metadata["Url"] == "https://example.com"
        assert metadata["Title"] == "Test Article"

def test_retrieval(collection, sample_chunks):
    add_chunks(
        sample_chunks,
        "https://example.com",
        "Test Article",
        collection
    )
    results = retrive(
        "How does machine learning work?",
        collection,
        k=3
    )
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]
    assert len(documents) == 3
    assert len(metadatas) == 3
    assert len(distances) == 3
    assert "Machine learning" in documents[0]

def test_empty_collection(collection):
    results = retrive(
        "What is Python?",
        collection
    )

    assert results["documents"][0] == []
    assert results["metadatas"][0] == []
    assert results["distances"][0] == []
