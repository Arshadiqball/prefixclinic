"""prefixclinic — show repeated prompt prefixes and their token cost."""
from __future__ import annotations


def shared_prefixes(prompts: list[str], min_tokens: int = 3) -> list[dict]:
    if min_tokens < 1:
        raise ValueError("min_tokens must be >= 1")
    tokenized = [prompt.split() for prompt in prompts if prompt.split()]
    if len(tokenized) < 2:
        raise ValueError("at least two non-empty prompts required")
    counts: dict[tuple[str, ...], int] = {}
    for tokens in tokenized:
        limit = len(tokens)
        for size in range(min_tokens, limit + 1):
            prefix = tuple(tokens[:size])
            counts[prefix] = counts.get(prefix, 0) + 1
    found = []
    for prefix, count in counts.items():
        if count < 2:
            continue
        longer = any(
            len(other) > len(prefix) and other[: len(prefix)] == prefix and counts[other] == count
            for other in counts
        )
        if longer:
            continue
        found.append({"prefix": " ".join(prefix), "prompts": count, "tokens": len(prefix)})
    return sorted(found, key=lambda item: (-item["tokens"], item["prefix"]))
