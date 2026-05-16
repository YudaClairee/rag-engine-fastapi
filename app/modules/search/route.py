from fastapi import APIRouter, HTTPException

from app.core import vector

search_router = APIRouter()


@search_router.get("/search")
def search(query: str, n_results: int = 5):
    if not query.strip():
        raise HTTPException(status_code=400, detail="Query parameter 'query' must not be empty")
    try:
        return {"results": vector.search(query, n_results)}
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Search failed: {str(e)}",
        )