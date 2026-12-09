"""Span messages as Phoenix holds them once their attributes are unflattened."""

from typing import Any

MEDIA_URL = f"phoenix://media/{'a' * 64}"


def span_text_block(text: str) -> dict[str, Any]:
    return {"message_content": {"type": "text", "text": text}}


def span_image_block(url: str = MEDIA_URL) -> dict[str, Any]:
    # Doubly nested on purpose: the semconv keys are `message_content.image` and
    # `image.url`, so an unflattened block really does read
    # `message_content.image.image.url`.
    return {"message_content": {"type": "image", "image": {"image": {"url": url}}}}


def span_message(*blocks: Any) -> dict[str, Any]:
    """A span message wrapping the given content blocks, as unflattened attributes."""
    return {"message": {"contents": list(blocks)}}
