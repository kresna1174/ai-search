from pydantic import BaseModel


class CreateProductSearchJob(BaseModel):
    query: str
