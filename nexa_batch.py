"""In-memory batch helper used as an intentional review fixture."""


def add_to_batch(item: str, batch: list[str] = []) -> list[str]:
    """Append an item to a batch and return the batch."""
    batch.append(item)
    return batch
