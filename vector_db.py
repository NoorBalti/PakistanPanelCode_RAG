import os
import faiss
import pickle
from sentence_transformers import SentenceTransformer

# Paths
dataset_folder = r"C:\Users\Administrator\Desktop\Project-01\dataset"
faiss_index_path = r"C:\Users\Administrator\Desktop\Project-01\faiss_index.bin"
metadata_path = r"C:\Users\Administrator\Desktop\Project-01\metadata.pkl"

# Model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Chunking function
def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk = text[start:end].strip()
        if chunk:  # Only keep non-empty chunks
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

# Build index
texts = []
metadata = []

for file_name in os.listdir(dataset_folder):
    file_path = os.path.join(dataset_folder, file_name)
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()
    
    chunks = chunk_text(text)
    for chunk in chunks:
        texts.append(chunk)
        metadata.append({"text": chunk, "source": file_name})

embeddings = model.encode(texts)
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

# Save
faiss.write_index(index, faiss_index_path)
with open(metadata_path, "wb") as f:
    pickle.dump(metadata, f)

print(f"FAISS index saved to: {faiss_index_path}")
print(f"Metadata saved to: {metadata_path}")
print(f"Total chunks indexed: {len(texts)}")
