import json

from openai import OpenAI

from app.config import get_settings
from app.retrieve import retrieve_chunks

ABSTAIN_MESSAGE = (
    "I could not find enough information in the available documentation to answer this question."
)


def get_llm_client():
    """Create an OpenRouter client using the application settings."""
    settings = get_settings()

    return OpenAI(
        api_key=settings.llm_api_key.get_secret_value(),
        base_url=settings.llm_base_url,
    )


def build_context(chunks: list[dict]) -> str:
    """Format retrieved chunks and assign citation numbers."""
    context_parts = []

    for index, chunk in enumerate(chunks, start=1):
        context_parts.append(
            f"""
[Source {index}]
File: {chunk["source"]}
Chunk ID: {chunk["id"]}
Content:
{chunk["text"]}
"""
        )

    return "\n".join(context_parts)


def generate_answer(question: str, top_k: int = 5) -> dict:
    """
    Retrieve relevant chunks and generate a grounded answer using OpenRouter.

    Returns the answer, answered status, and source citations.
    """
    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    # Step 1: Retrieve relevant documentation chunks.
    chunks = retrieve_chunks(question, top_k=top_k)

    if not chunks:
        return {
            "answered": False,
            "answer": ABSTAIN_MESSAGE,
            "sources": [],
        }

    # Step 2: Prepare the context for the LLM.
    context = build_context(chunks)

    system_prompt = """
You are a documentation question-answering assistant.

Your task is to answer questions using ONLY the documentation context
provided by the user.

Rules:
1. Do not use your general knowledge to fill gaps.
2. If the context does not contain enough information, abstain.
3. Do not invent facts, commands, package names, or instructions.
4. Cite every factual answer using the source numbers provided.
5. Only use citation numbers that exist in the supplied context.
6. If the answer cannot be established from the context, set answered
   to false and return an empty citations list.

Return ONLY valid JSON in this exact structure:

{
    "answered": true,
    "answer": "Your answer with citations such as [1].",
    "citations": [1]
}

For an unanswerable question:

{
    "answered": false,
    "answer": "The question cannot be answered from the provided documentation.",
    "citations": []
}
"""

    user_prompt = f"""
Question:
{question}

Documentation context:
{context}
"""

    # Step 3: Ask the LLM to generate a grounded answer.
    settings = get_settings()
    client = get_llm_client()

    response = client.chat.completions.create(
        model=settings.llm_model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.1,
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content

    if not content:
        raise RuntimeError("The LLM returned an empty response.")

    # Step 4: Parse the LLM response.
    try:
        result = json.loads(content)
    except json.JSONDecodeError as exc:
        raise ValueError("The LLM did not return valid JSON.") from exc

    if not isinstance(result, dict):
        raise ValueError("The LLM response must be a JSON object.")

    if not isinstance(result.get("answered"), bool):
        raise ValueError("The LLM response has an invalid 'answered' field.")

    if not isinstance(result.get("answer"), str):
        raise ValueError("The LLM response has an invalid 'answer' field.")

    citation_numbers = result.get("citations", [])

    if not isinstance(citation_numbers, list):
        raise ValueError("The LLM response has invalid citations.")

    if not result["answered"]:
        return {
            "answered": False,
            "answer": result["answer"] or ABSTAIN_MESSAGE,
            "sources": [],
        }

    # Step 5: Validate citation numbers against retrieved chunks.
    valid_citations = []

    for number in citation_numbers:
        if (
            isinstance(number, int)
            and not isinstance(number, bool)
            and 1 <= number <= len(chunks)
            and number not in valid_citations
        ):
            valid_citations.append(number)

    # Do not return an answer without valid supporting citations.
    if not valid_citations:
        return {
            "answered": False,
            "answer": ABSTAIN_MESSAGE,
            "sources": [],
        }

    sources = [
        {
            "id": chunks[number - 1]["id"],
            "source": chunks[number - 1]["source"],
            "score": chunks[number - 1]["score"],
        }
        for number in valid_citations
    ]

    return {
        "answered": True,
        "answer": result["answer"],
        "sources": sources,
    }


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Ask a question using the documentation and OpenRouter."
    )
    parser.add_argument(
        "--question",
        required=True,
        help="Question to ask.",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=5,
        help="Number of documentation chunks to retrieve.",
    )

    args = parser.parse_args()

    result = generate_answer(args.question, args.top_k)

    print("\nAnswered:", result["answered"])
    print("\nAnswer:")
    print(result["answer"])

    print("\nSources:")
    for source in result["sources"]:
        print(f"- {source['source']} (chunk: {source['id']}, score: {source['score']})")


if __name__ == "__main__":
    main()
