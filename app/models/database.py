from sqlmodel import Field, SQLModel


class ProductSearchResult(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    query: str
    report: str
