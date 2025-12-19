"""
Unit tests for Producer class.
Tests producer thread behavior in isolation.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import unittest
import time

from blocking_queue import BlockingQueue
from producer import Producer
from models import Item


class TestProducer(unittest.TestCase):
    """Test cases for Producer class."""
    
    def test_producer_initialization(self):
        """Test producer is properly initialized."""
        source = [Item(1, "test")]
        queue = BlockingQueue(capacity=5)
        producer = Producer(source, queue, name="TestProducer")
        
        self.assertEqual(producer.name, "TestProducer")
        self.assertEqual(producer.source_container, source)
        self.assertEqual(producer.shared_queue, queue)
    
    def test_producer_sends_all_items(self):
        """Test that producer sends all items from source."""
        num_items = 5
        source = [Item(i, f"item_{i}") for i in range(num_items)]
        queue = BlockingQueue(capacity=10)
        
        producer = Producer(source, queue)
        producer.start()
        producer.join(timeout=2)
        
        # Should have num_items + 1 (sentinel)
        self.assertEqual(queue.size(), num_items + 1)
        
        # Verify all items
        for i in range(num_items):
            item = queue.get()
            self.assertEqual(item.id, i)
        
        # Verify sentinel
        sentinel = queue.get()
        self.assertIsNone(sentinel)
    
    def test_producer_sends_sentinel_on_completion(self):
        """Test that producer always sends sentinel value."""
        source = [Item(1, "test")]
        queue = BlockingQueue(capacity=5)
        
        producer = Producer(source, queue)
        producer.start()
        producer.join(timeout=2)
        
        # Get the item
        item = queue.get()
        self.assertIsNotNone(item)
        
        # Get sentinel
        sentinel = queue.get()
        self.assertIsNone(sentinel)
    
    def test_producer_with_empty_source(self):
        """Test producer behavior with empty source container."""
        source = []
        queue = BlockingQueue(capacity=5)
        
        producer = Producer(source, queue)
        producer.start()
        producer.join(timeout=2)
        
        # Should only have sentinel
        self.assertEqual(queue.size(), 1)
        sentinel = queue.get()
        self.assertIsNone(sentinel)
    
    def test_producer_blocks_on_full_queue(self):
        """Test that producer blocks when queue is full."""
        num_items = 10
        queue_capacity = 3
        
        source = [Item(i, f"item_{i}") for i in range(num_items)]
        queue = BlockingQueue(capacity=queue_capacity)
        
        producer = Producer(source, queue)
        producer.start()
        
        # Give producer time to fill queue
        time.sleep(0.2)
        
        # Queue should be full
        self.assertTrue(queue.is_full())
        
        # Producer should still be alive (blocked)
        self.assertTrue(producer.is_alive())
        
        # Drain queue completely (including all items and sentinel)
        items_consumed = 0
        while items_consumed <= num_items:  # num_items + 1 for sentinel
            item = queue.get()
            if item is None:  # Sentinel received
                break
            items_consumed += 1
        
        producer.join(timeout=2)
        self.assertFalse(producer.is_alive())


if __name__ == "__main__":
    unittest.main(verbosity=2)
