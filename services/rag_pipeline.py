"""
rag_pipeline.py

Complete Retrieval-Augmented Generation pipeline.
"""

from services.retriever import retrieve
from services.prompt_builder import build_prompt
from services.llm_service import generate_response
from models.rag_result import RAGResult
from models.retrieval_result import RetrievalResult


from models.rag_result import RAGResult


def ask(question):

    retrieval = retrieve(question)

    prompt = build_prompt(retrieval)

    answer = generate_response(prompt)

    return RAGResult(

        answer=answer,

        citations=retrieval.results,

    )

