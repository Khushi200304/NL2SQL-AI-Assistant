from schema_extractor import extract_schema_chunks
from rag_schema import SchemaRAG

# Step 1: Get schema chunks
chunks = extract_schema_chunks()

# Step 2: Build RAG
rag = SchemaRAG(chunks)

# Step 3: Test Query
query = "Show total sales by region"

relevant_schema = rag.retrieve(query)

print("\nRetrieved Schema:\n")
print(relevant_schema)