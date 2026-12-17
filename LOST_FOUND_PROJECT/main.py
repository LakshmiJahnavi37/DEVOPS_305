from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

# -----------------------------
# Initialize Embedding Model
# -----------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")



# -----------------------------
# Connect to Qdrant
# -----------------------------
client = QdrantClient(host="localhost", port=6333)

COLLECTION_NAME = "lost_found_items"

# -----------------------------
# Create Collection
# -----------------------------
client.recreate_collection(
    collection_name=COLLECTION_NAME,
    vectors_config={
        "size": 384,
        "distance": "Cosine"
    }
)

print("✅ Qdrant collection created.")

# -----------------------------
# Sample Data (Lost & Found)
# -----------------------------
items = [
    "Black wallet near library",
    "Blue water bottle in classroom",
    "Wireless earphones lost in cafeteria",
    "Black leather wallet found near reading hall",
    "Steel water bottle found near lab",
    "Earbuds found near food court"
]

# -----------------------------
# Insert Data into Qdrant
# -----------------------------
vectors = model.encode(items)

client.upload_collection(
    collection_name=COLLECTION_NAME,
    vectors=vectors,
    payload=[{"text": text} for text in items],
    ids=list(range(len(items)))
)

print("✅ Sample items inserted into Qdrant.")

# -----------------------------
# Search Query
# -----------------------------
query = "Lost black wallet near books area"
query_vector = model.encode(query)

results = client.search(
    collection_name=COLLECTION_NAME,
    query_vector=query_vector,
    limit=3
)

print("\n🔍 Search Results:")
for hit in results:
    print(f"Text: {hit.payload['text']}")
    print(f"Score: {hit.score:.4f}")
    print("-" * 40)
