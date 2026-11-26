def chunk_text(text: str, chunk_size: int = 50, overlap: int = 40) -> list[str]:
    """Split text into chunks of `chunk_size` words, overlapping by `overlap` words."""
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")

    words = text.split()
    step = chunk_size - overlap
    chunks = []

    for start in range(0, len(words), step):
        chunk = " ".join(words[start:start + chunk_size])
        if chunk:
            chunks.append(chunk)
        if start + chunk_size >= len(words):
            break
    return chunks


def chunk_pages(pages: list[dict], chunk_size: int = 200, overlap: int = 40) -> list[dict]:
    """Chunk every page and keep the page number on each chunk."""
    result = []
    for p in pages:
        for chunk in chunk_text(p["text"], chunk_size, overlap):
            result.append({"page": p["page"], "text": chunk})
    return result