
import json
from pathlib import Path

from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient, models

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "faqs.json"
DB_PATH = BASE_DIR / "qdrant_db"

COLLECTION_NAME = "college_faqs"
MODEL_NAME = "all-MiniLM-L6-v2"

# Load FAQ dataset
with open(DATA_FILE, "r", encoding="utf-8") as file:
    faqs = json.load(file)

print(f"Loaded {len(faqs)} FAQs")

# Generate embeddings
model = SentenceTransformer(MODEL_NAME)

questions = [faq["question"] for faq in faqs]
embeddings = model.encode(
    questions,
    normalize_embeddings=True
)

print("Embeddings generated successfully!")

# Create local Qdrant database
client = QdrantClient(path=str(DB_PATH))

# Create collection
if client.collection_exists(COLLECTION_NAME):
    client.delete_collection(COLLECTION_NAME)

client.create_collection(
    collection_name=COLLECTION_NAME,
    vectors_config=models.VectorParams(
        size=embeddings.shape[1],
        distance=models.Distance.COSINE
    )
)

# Store FAQ vectors and details
client.upsert(
    collection_name=COLLECTION_NAME,
    points=[
        models.PointStruct(
            id=faq["id"],
            vector=embedding.tolist(),
            payload={
                "question": faq["question"],
                "answer": faq["answer"]
            }
        )
        for faq, embedding in zip(faqs, embeddings)
    ]
)

print(f"Successfully stored {len(faqs)} FAQ embeddings in Qdrant!")

client.close()
