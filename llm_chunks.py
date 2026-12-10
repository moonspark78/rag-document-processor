def split_into_chunks(text, chunk_size=100, overlap=20):
    """
    Split text into chunks with overlapping characters.
    """
    words = text.split()
    chunks = []

    start = 0