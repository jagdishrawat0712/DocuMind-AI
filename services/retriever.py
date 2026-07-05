from models.retrieval_result import RetrievalResult
from services.vector_store import search


def retrieve(
    query: str,
) -> RetrievalResult:

    search_results = search(query)

    context = "\n\n".join(

        chunk.text

        for chunk in search_results

    )

    return RetrievalResult(

        query=query,

        context=context,

        results=search_results,

    )