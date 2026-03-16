from __future__ import annotations

import math
from collections import Counter

from openai import AzureOpenAI

from app.core.config import settings


def generate_embedding(text: str) -> list[float]:
    cleaned = " ".join(text.split())
    if not cleaned:
        return [0.0] * 16

    if (
        settings.azure_openai_api_key
        and settings.azure_openai_endpoint
        and settings.azure_openai_embedding_deployment
    ):
        try:
            client = AzureOpenAI(
                api_key=settings.azure_openai_api_key,
                api_version=settings.azure_openai_api_version,
                azure_endpoint=settings.azure_openai_endpoint,
            )
            response = client.embeddings.create(
                model=settings.azure_openai_embedding_deployment,
                input=cleaned,
            )
            embedding = response.data[0].embedding
            if embedding:
                return [float(value) for value in embedding]
        except Exception:
            pass

    return _fallback_embedding(cleaned)


def cosine_similarity(left: list[float], right: list[float]) -> float:
    if not left or not right:
        return 0.0
    size = min(len(left), len(right))
    left = left[:size]
    right = right[:size]
    numerator = sum(a * b for a, b in zip(left, right, strict=False))
    left_norm = math.sqrt(sum(a * a for a in left))
    right_norm = math.sqrt(sum(b * b for b in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return numerator / (left_norm * right_norm)


def _fallback_embedding(text: str) -> list[float]:
    tokens = [token.strip(".,:;!?()[]{}").lower() for token in text.split()]
    counts = Counter(token for token in tokens if token)
    vector = [0.0] * 16
    for token, count in counts.items():
        vector[hash(token) % 16] += float(count)
    return vector
