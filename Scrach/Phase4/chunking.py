def split_into_chunks(text, chunk_size=300, overlap=50):
    words = text.split()
    step = chunk_size - overlap
    chunks = []
    for x in range(0, len(words), step):
        chunk = words[x:x + chunk_size]
        chunk_text = ' '.join(chunk)
        chunks.append(chunk_text)
    return chunks