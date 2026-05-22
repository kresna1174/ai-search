from fastapi import FastAPI
from scalar_fastapi import get_scalar_api_reference

from app.modules.product.router import product_router

app = FastAPI()

app.include_router(product_router)


@app.get("/scalar")
def get_scalar():
    return get_scalar_api_reference(
        openapi_url="/openapi.json",
        title="Scalar API Reference",
    )
