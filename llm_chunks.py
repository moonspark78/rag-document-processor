def split_into_chunks(text, chunk_size=100, overlap=20):
    """
    Split text into chunks with overlapping characters.
    """
    words = text.split()
    chunks = []

    start = 0
    
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks

# Example document
document = """
Large Language Models (LLMs) are AI models trained on large amounts
of text. They can understand and generate human language.
RAG combines document retrieval with language generation.
Chunking splits documents into smaller pieces for better retrieval.
"""


# Split document
chunks = split_into_chunks(document, chunk_size=20, overlap=5)

# Display results
for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk)