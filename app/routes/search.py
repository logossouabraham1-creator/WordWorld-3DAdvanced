from fastapi import APIRouter, Query

from app.services.search_service import (
    get_subject_by_slug,
    search_subjects,
)


router = APIRouter(prefix="/api", tags=["Search"])


@router.get("/search")
def search( q: str = Query(default="", max_length=100),):
    search_results = search_subjects(q)    

    return {
        "query": q,
        "count": len(results),
        "results": search_results,
    }


@router.get("/subjects/{slug}")
def get_subject(slug: str):
    subject = get_subject_by_slug(slug)

    if subject is None:
        return {
            "error": "Subject not found."
        }

    return subject