"""
llm_service.py

Handles communication with Ollama.
"""

import ollama

from config.settings import LLM_MODEL


def generate_response(prompt: str) -> str:
    """
    Generate an answer using Ollama.
    """

    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.message.content