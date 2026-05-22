from app.modules.product.services import (
    generate_queries,
    search_products,
    synthesize_report,
)
from app.worker import celery_app


@celery_app.task
def start_product_search(query: str):
    print("Generating product search queries....")
    queries = generate_queries(query)

    full_results_content = ""

    for q in queries:
        print("Searching products:", q)
        result = search_products(q)
        if result is not None:
            full_results_content += result

    print("Synthesizing product report...")
    raw_report = synthesize_report(query, full_results_content)
    if raw_report is None:
        raise ValueError("Failed to synthesize product report")

    print("Saving report...")
    with open("report.md", "w") as file:
        file.write(raw_report)
