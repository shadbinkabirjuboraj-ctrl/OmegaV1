
from Scrach.Phase4.chunking import split_into_chunks


def test_short_text():
    text = "Python is a programming language."
    chunks = split_into_chunks(text)
    assert len(chunks) == 1
    assert chunks[0] == text

def test_long_text():
    text = " ".join(["Python"] * 700)
    chunks = split_into_chunks(text, chunk_size=300, overlap=50)
    assert len(chunks) > 1

def test_chunk_size():
    text = " ".join(["Python"] * 700)
    chunks = split_into_chunks(text, chunk_size=300, overlap=50)
    for chunk in chunks:
        assert len(chunk.split()) <= 300

def test_chunk_overlap():
    text = " ".join(["Python"] * 700)
    chunks = split_into_chunks(text, chunk_size=300, overlap=50)
    for i in range(len(chunks) - 1):
        current_chunk = chunks[i].split()
        next_chunk = chunks[i + 1].split()
        assert current_chunk[-50:] == next_chunk[:50]

def test_empty_text():
    text = ""
    chunks = split_into_chunks(text)
    assert chunks == []
