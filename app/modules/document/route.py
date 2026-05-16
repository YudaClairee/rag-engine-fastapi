from fastapi import APIRouter, HTTPException

from app.core import vector

document_router = APIRouter()


@document_router.get("/document")
def get_all_documents():
    try:
        return {"documents": vector.list_documents()}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to list documents: {str(e)}",
        )


@document_router.get("/document/{doc_id}")
def get_document_by_id(doc_id: str):
    try:
        result = vector.get_document_chunks(doc_id)
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve document: {str(e)}",
        )
    if not result["ids"]:
        raise HTTPException(status_code=404, detail=f"Document '{doc_id}' not found")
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
