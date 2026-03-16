from __future__ import annotations

import json
import re

from openai import AzureOpenAI

from app.core.config import settings

PROMPT = """You are a senior business analyst.
Extract up to 10 business/document items from the content below.

Return a JSON object with an `items` array. Each item must include only:
- title
- description
- context
- ai_confidence

Rules:
- `title` should be short, business-readable, and specific.
- `description` should explain the requirement in 1 to 2 sentences.
- `context` should capture the surrounding business intent, trigger, or scenario in 2 to 4 sentences.
- Do not invent technical implementation details that are not present in the source.

Document:
{document}
"""


def extract_requirements(document_text: str) -> list[dict]:
    snippet = document_text[: settings.extraction_chunk_chars]
    if (
        settings.azure_openai_api_key
        and settings.azure_openai_endpoint
        and settings.azure_openai_chat_deployment
    ):
        try:
            client = AzureOpenAI(
                api_key=settings.azure_openai_api_key,
                api_version=settings.azure_openai_api_version,
                azure_endpoint=settings.azure_openai_endpoint,
            )
            response = client.chat.completions.create(
                model=settings.azure_openai_chat_deployment,
                temperature=0.1,
                response_format={"type": "json_object"},
                messages=[
                    {
                        "role": "user",
                        "content": PROMPT.format(document=snippet),
                    }
                ],
            )
            content = response.choices[0].message.content or "{}"
            payload = json.loads(content)
            raw_items = payload.get("items", payload if isinstance(payload, list) else [])
            if isinstance(raw_items, list) and raw_items:
                return [_normalize_requirement(item) for item in raw_items]
        except Exception:
            pass

    return _fallback_extract(snippet)


def _fallback_extract(document_text: str) -> list[dict]:
    candidates: list[str] = []
    for line in document_text.splitlines():
        cleaned = line.strip(" -*0123456789.\t")
        if len(cleaned) >= 20 and any(modal in cleaned.lower() for modal in ["must", "should", "shall", "will"]):
            candidates.append(cleaned)

    if not candidates:
        paragraphs = [part.strip() for part in re.split(r"\n\s*\n", document_text) if part.strip()]
        candidates = [paragraph for paragraph in paragraphs[:10] if len(paragraph) >= 40]

    requirements: list[dict] = []
    for candidate in candidates[:10]:
        title = candidate[:80].rstrip(".")
        description = candidate[:220].rstrip(".")
        requirements.append(
            {
                "title": title,
                "description": description,
                "context": candidate,
                "ai_confidence": 0.65,
            }
        )
    return requirements


def _normalize_requirement(item: dict) -> dict:
    title = str(item.get("title", "")).strip()[:500]
    description = str(item.get("description", "")).strip()
    context = str(item.get("context", "")).strip()
    return {
        "title": title or "Untitled Requirement",
        "description": description or title,
        "context": context or description or title,
        "ai_confidence": float(item.get("ai_confidence") or 0.75),
    }
