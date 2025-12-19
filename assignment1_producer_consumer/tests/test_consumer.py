"""
Unit tests for Consumer class.
Tests consumer thread behavior in isolation.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import unittest
import time

from blocking_queue import BlockingQueue
from consumer import Consumer
from models import Item


class TestConsumer(unittest.TestCase):
    """Test cases for Consumer class."""
    
    def test_consumer_initialization(self):
        """Test consumer is properly initialized."""
        destination = []
        queue = BlockingQueue(capacity=5)
        consumer = Consumer(destination, queue, name="TestConsumer")
        
        self.assertEqual(consumer.name, "TestConsumer")
        self.assertEqual(consumer.destination_container, destination)
        self.assertEqual(consumer.shared_queue, queue)
    
    def test_consumer_receives_all_items(self):
        """Test that consumer receives all items until sentinel."""
        num_items = 5
        destination = []
        queue = BlockingQueue(capacity=10)
        
        # Pre-populate queue
        for i in range(num_items):
            queue.put(Item(i, f"item_{i}"))
        queue.put(None)  # Sentinel
        
        consumer = Consumer(destination, queue)
        consumer.start()
        consumer.join(timeout=2)
        
        # Should have received all items
        self.assertEqual(len(destination), num_items)
        for i, item in enumerate(destination):
            self.assertEqual(item.id, i)
    
    def test_consumer_stops_on_sentinel(self):
        """Test that consumer stops when receiving sentinel."""
        destination = []
        queue = BlockingQueue(capacity=5)
        
        queue.put(Item(1, "test"))
        queue.put(None)  # Sentinel
        
        consumer = Consumer(destination, queue)
        consumer.start()
        consumer.join(timeout=2)
        
        # Should have received one item
        self.assertEqual(len(destination), 1)
        self.assertFalse(consumer.is_alive())
    
    def test_consumer_blocks_on_empty_queue(self):
        """Test that consumer blocks when queue is empty."""
        destination = []
        queue = BlockingQueue(capacity=5)
        
        consumer = Consumer(destination, queue)
        consumer.start()
        
        # Give consumer time to block
        time.sleep(0.1)
        
        # Consumer should be waiting
        self.assertTrue(consumer.is_alive())
        self.assertEqual(len(destination), 0)
        
        # Unblock by sending item and sentinel
        queue.put(Item(1, "test"))
        queue.put(None)
        
        consumer.join(timeout=2)
        self.assertEqual(len(destination), 1)
    
    def test_consumer_preserves_order(self):
        """Test that consumer preserves item order."""
        num_items = 10
        destination = []
        queue = BlockingQueue(capacity=15)
        
        # Pre-populate queue
        for i in range(num_items):
            queue.put(Item(i, f"item_{i}"))
        queue.put(None)
        
        consumer = Consumer(destination, queue)
        consumer.start()
        consumer.join(timeout=2)
        
        # Verify order
        for i in range(num_items):
            self.assertEqual(destination[i].id, i)
            self.assertEqual(destination[i].data, f"item_{i}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
