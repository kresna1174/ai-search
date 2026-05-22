from fastapi import APIRouter, status

from app.modules.product.schema import CreateProductSearchJob
from app.modules.product.tasks import start_product_search

product_router = APIRouter(prefix="/product-search", tags=["product-search"])


@product_router.post("/", status_code=status.HTTP_202_ACCEPTED)
def create_product_search_job(payload: CreateProductSearchJob):
    start_product_search.delay(payload.query)  # type: ignore

    return {"message": "product search job in-process!"}
