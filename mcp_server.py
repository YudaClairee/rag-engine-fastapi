from mcp.server.fastmcp import FastMCP

from app.core import vector

app = FastMCP(name="rag-engine", json_response=True)

@app.tool()
def search_documents(query: str, n_results: int = 5):
    """Search through uploaded documents using semantic search."""
    return vector.search(query, n_results)

@app.tool()
def list_documents():
    """List all uploaded documents."""
    return vector.list_documents()

@app.tool()
def get_document_by_id(doc_id: str):
    """Get details and chunks of a specific document by ID."""
    result = vector.get_document_chunks(doc_id)
    chunks = [
        {
            "id": result["ids"][i],
            "text": result["documents"][i] if result["documents"] else None,
            "chunk_index": result["metadatas"][i]["chunk_index"]
            if result["metadatas"]
            else None,
        }
        for i in range(len(result["ids"]))
    ]
    return {"document": chunks}