"""Ports: small interfaces that business logic depends on (Dependency Inversion)."""

from typing import Protocol

from app.domain import Completion


class ChatModel(Protocol):
    name: str

    def complete(self, system: str, user: str) -> Completion:
        """Return a model completion for the given system and user messages."""
        ...


class Embedder(Protocol):
    name: str
    min_similarity: float

    def embed(self, texts: list[str], kind: str) -> list[list[float]]:
        """Return unit-normalized vectors; kind is 'query' or 'document'."""
        ...
