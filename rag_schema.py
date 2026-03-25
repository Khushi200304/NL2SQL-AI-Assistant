import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class SchemaRAG:

    def __init__(self, schema_chunks):
        self.schema_chunks = schema_chunks
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.index = None
        self._build_index()

    def _build_index(self):
        print("Building FAISS index...")

        embeddings = self.model.encode(self.schema_chunks)

        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(embeddings))

        print("FAISS index built successfully!")

    def retrieve(self, query, top_k=2):
        query_embedding = self.model.encode([query])

        distances, indices = self.index.search(
            np.array(query_embedding), top_k
        )

        retrieved_chunks = [
            self.schema_chunks[i] for i in indices[0]
        ]

        return "\n".join(retrieved_chunks)