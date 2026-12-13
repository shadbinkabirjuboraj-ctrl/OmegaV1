
import pytest

from Scrach.Phase4.main_formated import Final_formated_source
from Scrach.Phase4.VectorStore import client


@pytest.fixture
def mock_articles(monkeypatch):
    sample_articles = [
        {
            "Title": "Python Programming",
            "URL": "https://example.com/python",
            "CleanText": (
                "Python is a high-level programming language. "
                "It is widely used for software development, "
                "automation, artificial intelligence and data science. "
                "Python supports object-oriented programming."
            )
        },
        {
            "Title": "Machine Learning",
            "URL": "https://example.com/ml",
            "CleanText": (
                "Machine learning is a branch of artificial intelligence. "
                "It allows computers to learn patterns from data. "
                "Machine learning uses algorithms and statistical models."
            )
        }
    ]

    monkeypatch.setattr(
        "Scrach.Phase4.main_formated.article",
        lambda question: sample_articles
    )


def test_source_formatting(mock_articles):
    formatted_sources, collection_name = Final_formated_source(
        "What is Python?"
    )

    try:
        assert isinstance(formatted_sources, str)
        assert len(formatted_sources) > 0
        assert "SOURCE 1" in formatted_sources
        assert "Title:" in formatted_sources
        assert "URL:" in formatted_sources
        assert "Content:" in formatted_sources
        assert "https://example.com/" in formatted_sources

    finally:
        client.delete_collection(name=collection_name)


def test_relevant_source_retrieval(mock_articles):
    formatted_sources, collection_name = Final_formated_source(
        "What is machine learning?"
    )

    try:
        assert "Machine Learning" in formatted_sources
        assert "machine learning" in formatted_sources.lower()

    finally:
        client.delete_collection(name=collection_name)


def test_collection_storage(mock_articles):
    formatted_sources, collection_name = Final_formated_source(
        "Explain Python programming."
    )

    try:
        collection = client.get_collection(name=collection_name)

        assert collection.count() > 0
        assert collection.count() <= 6

    finally:
        client.delete_collection(name=collection_name)


def test_empty_article_results(monkeypatch):
    monkeypatch.setattr(
        "Scrach.Phase4.main_formated.article",
        lambda question: []
    )

    formatted_sources, collection_name = Final_formated_source(
        "What is Python?"
    )

    try:
        assert isinstance(formatted_sources, str)
        assert formatted_sources == ""

    finally:
        client.delete_collection(name=collection_name)
