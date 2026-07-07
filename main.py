from typing import Optional

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="API Quản lý Tài liệu Học tập")

documents_db = {
    1: {
        "id": 1,
        "title": "Slide Python cơ bản",
        "link": "https://example.com/python-basic",
        "category": "python",
    },
    2: {
        "id": 2,
        "title": "Bài tập HTML CSS",
        "link": "https://example.com/html-css-exercise",
        "category": "frontend",
    },
}


class DocumentUpdate(BaseModel):
    title: str
    link: str
    category: str

def update_document_service(document_id: int, payload: DocumentUpdate):
    if document_id not in documents_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tài liệu học tập không tồn tại",
        )

    document = documents_db[document_id]
    document["title"] = payload.title
    document["link"] = payload.link
    document["category"] = payload.category

    return document


@app.put("/documents/{document_id}")
def update_document(document_id: int, payload: DocumentUpdate):
    updated_document = update_document_service(document_id, payload)
    return {
        "message": "Cập nhật tài liệu học tập thành công",
        "data": updated_document,
    }


def delete_document_service(document_id: int):
    if document_id not in documents_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tài liệu học tập không tồn tại",
        )

    deleted_document = documents_db[document_id]
    del documents_db[document_id]

    return deleted_document


@app.delete("/documents/{document_id}")
def delete_document(document_id: int):
    deleted_document = delete_document_service(document_id)
    return {
        "message": "Xóa tài liệu học tập thành công",
        "data": deleted_document,
    }