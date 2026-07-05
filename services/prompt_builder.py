"""
prompt_builder.py

Creates the prompt sent to the LLM.
"""
from models.retrieval_result import RetrievalResult

def build_prompt(
    query: str,
    context: str,
) -> str:
    """
    Build the final prompt for the LLM.

    Args:
        query:
            User question.

        context:
            Retrieved document context.

    Returns:
            Complete prompt.
    """

    return f"""
You are a helpful AI assistant.

Answer ONLY using the information provided in the context.

If the answer is not available in the context, reply:

"I couldn't find that information in the uploaded documents."

----------------------------
Context
----------------------------

{context}

----------------------------
Question
----------------------------

{query}

----------------------------
Answer
----------------------------
"""


def build_prompt(result: RetrievalResult):

    sections = []

    for chunk in result.results:

        sections.append(

            f"""
Document : {chunk.source}

Page : {chunk.page_number}

Content:
{chunk.text}
"""
        )

    context = "\n\n---------------------\n\n".join(sections)

    prompt = f"""
You are an enterprise RAG assistant.

Answer ONLY using the provided context.

If the answer does not exist, say:

"I couldn't find this information."

Context

{context}

Question

{result.query}

Answer:
"""

    return prompt