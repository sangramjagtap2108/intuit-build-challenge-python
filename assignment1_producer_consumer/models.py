"""Data models for Producer-Consumer pattern."""

from datetime import datetime


class Item:
    """Represents a data item transferred between producer and consumer."""
    
    def __init__(self, item_id: int, data: str, timestamp: str = None):
        self.id = item_id
        self.data = data
        self.timestamp = timestamp or datetime.now().isoformat()
    
    def __repr__(self):
        return f"Item(id={self.id}, data='{self.data}')"
    
    def __eq__(self, other):
        if not isinstance(other, Item):
            return False
        return self.id == other.id and self.data == other.data


def create_sample_items(count: int, prefix: str = "item"):
    """Create a batch of sample items."""
    return [Item(item_id=i, data=f"{prefix}_{i}") for i in range(1, count + 1)]
