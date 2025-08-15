import os
import json
import re
from pathlib import Path


# Set your dataset folder directly
DATA_DIR = Path(r"C:\Users\Administrator\Desktop\Project-01\dataset")
OUTPUT_JSONL = DATA_DIR.parent / "processed_laws.jsonl"

def clean_text(text):
    text = re.sub(r"\s+", " ", text)  # normalize whitespace
    return text.strip()

def chunk_text(text, max_words=200, overlap=50):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = min(start + max_words, len(words))
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        if end == len(words):
            break
        start += max_words - overlap
    return chunks

processed_data = []

# Loop over the specific files
for file_name in ["ppc.txt", "constitution.txt"]:
    file_path = DATA_DIR / file_name
    if not file_path.exists():
        print(f"File not found: {file_path}")
        continue

    with open(file_path, "r", encoding="utf-8") as f:
        raw_text = f.read()

    cleaned = clean_text(raw_text)
    chunks = chunk_text(cleaned)

    for idx, chunk in enumerate(chunks):
        processed_data.append({
            "source_file": file_name,
            "chunk_id": idx,
            "text": chunk
        })

# Save JSONL
with open(OUTPUT_JSONL, "w", encoding="utf-8") as out_f:
    for entry in processed_data:
        out_f.write(json.dumps(entry, ensure_ascii=False) + "\n")

print(f"Processed {len(processed_data)} chunks.")
print(f"Saved to {OUTPUT_JSONL}")
