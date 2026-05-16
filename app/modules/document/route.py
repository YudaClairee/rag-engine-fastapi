from fastapi import APIRouter, HTTPException

from app.core import vector

document_router = APIRouter()


@document_router.get("/document")
def get_all_documents():
    return {"documents": vector.list_documents()}


@document_router.get("/document/{doc_id}")
def get_document_by_id(doc_id: str):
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


@document_router.delete("/document/{doc_id}")
def delete_document(doc_id: str):
    deleted_count = vector.delete_document(doc_id)
    if deleted_count == 0:
        raise HTTPException(
            status_code=404, detail=f"Document '{doc_id}' not found."
        )
    return {"id": doc_id, "deleted_chunks": deleted_count}