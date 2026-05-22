from ddgs import DDGS
from pydantic import BaseModel, Field

from app.core.settings import settings
from app.modules.product.utils import oai_client

from .prompts import GENERATE_QUERIES, SUMMARIZE_SYSTEM_PROMPT, SYNTHESIZE_SYSTEM_PROMPT


class Queries(BaseModel):
    queries: list[str] = Field(description="The queries to search for")


def generate_queries(query: str):
    res = oai_client.beta.chat.completions.parse(
        model=settings.openrouter_model,
        messages=[
            {"role": "system", "content": GENERATE_QUERIES},
            {"role": "user", "content": query},
        ],
        response_format=Queries,
    )

    content = res.choices[0].message.parsed
    if content is None:
        raise ValueError("No queries were generated")

    return content.queries


def search_products(query: str):
    with DDGS() as ddgs:
        results = list(ddgs.text(
            query=query,
            region="wt-wt",
            safesearch="moderate",
            max_results=5,
        ))

    if not results:
        return ""

    raw_text = f"User Query: {query}\n\nSearch Results:\n"
    for r in results:
        raw_text += f"\nTitle: {r.get('title', '')}\nURL: {r.get('href', '')}\nSnippet: {r.get('body', '')}\n"

    return summarize(raw_text)


def summarize(text: str):
    res = oai_client.chat.completions.create(
        model=settings.openrouter_model,
        messages=[
            {"role": "system", "content": SUMMARIZE_SYSTEM_PROMPT},
            {"role": "user", "content": text},
        ],
    )

    return res.choices[0].message.content


def synthesize_report(query: str, context: str):
    res = oai_client.chat.completions.create(
        model=settings.openrouter_model,
        messages=[
            {"role": "system", "content": SYNTHESIZE_SYSTEM_PROMPT},
            {"role": "user", "content": f"Product Query: {query}\n\nContext:\n{context}"},
        ],
    )

    return res.choices[0].message.content
