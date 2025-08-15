import faiss
import pickle
from sentence_transformers import SentenceTransformer

# Paths to your saved index and metadata
faiss_index_path = r"C:\Users\Administrator\Desktop\Project-01\faiss_index.bin"
metadata_path = r"C:\Users\Administrator\Desktop\Project-01\metadata.pkl"

# Load FAISS index
index = faiss.read_index(faiss_index_path)

# Load metadata
with open(metadata_path, "rb") as f:
    metadata = pickle.load(f)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def search_laws(query, top_k=3):
    """Search the legal corpus for relevant chunks"""
    query_embedding = model.encode([query])
    distances, indices = index.search(query_embedding, top_k)

    print("\n=== Top Matches ===\n")
    for i, idx in enumerate(indices[0]):
        if idx == -1:
            continue
        
        # Handle if metadata is just text or dict
        if isinstance(metadata[idx], dict):
            text = metadata[idx].get("text", "")
            source = metadata[idx].get("source", "Unknown")
        else:
            text = metadata[idx]
            source = "Unknown"
        
        print(f"Match {i+1} (Score: {distances[0][i]:.4f})")
        print(f"Source: {source}")
        print(f"Text:\n{text}")
        print("-" * 60)

# Example usage
if __name__ == "__main__":
    while True:
        user_query = input("\nEnter your legal question (or 'exit' to quit): ")
        if user_query.lower() == "exit":
            break
        search_laws(user_query)
