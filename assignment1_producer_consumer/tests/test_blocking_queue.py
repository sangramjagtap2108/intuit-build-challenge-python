"""
Unit tests for BlockingQueue implementation.
Tests thread synchronization and blocking behavior.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import unittest
import time
import threading

from blocking_queue import BlockingQueue


class TestBlockingQueue(unittest.TestCase):
    """Test cases for BlockingQueue implementation."""
    
    def test_queue_initialization(self):
        """Test queue is properly initialized with correct capacity."""
        queue = BlockingQueue(capacity=5)
        self.assertEqual(queue.capacity, 5)
        self.assertTrue(queue.is_empty())
        self.assertFalse(queue.is_full())
        self.assertEqual(queue.size(), 0)
    
    def test_queue_invalid_capacity(self):
        """Test that invalid capacity raises ValueError."""
        with self.assertRaises(ValueError):
            BlockingQueue(capacity=0)
        with self.assertRaises(ValueError):
            BlockingQueue(capacity=-1)
    
    def test_put_and_get(self):
        """Test basic put and get operations."""
        queue = BlockingQueue(capacity=3)
        
        queue.put("item1")
        self.assertEqual(queue.size(), 1)
        self.assertFalse(queue.is_empty())
        
        queue.put("item2")
        self.assertEqual(queue.size(), 2)
        
        item = queue.get()
        self.assertEqual(item, "item1")
        self.assertEqual(queue.size(), 1)
        
        item = queue.get()
        self.assertEqual(item, "item2")
        self.assertTrue(queue.is_empty())
    
    def test_fifo_order(self):
        """Test that queue maintains FIFO order."""
        queue = BlockingQueue(capacity=5)
        items = [1, 2, 3, 4, 5]
        
        for item in items:
            queue.put(item)
        
        for expected_item in items:
            actual_item = queue.get()
            self.assertEqual(actual_item, expected_item)
    
    def test_queue_full_status(self):
        """Test queue correctly reports full status."""
        queue = BlockingQueue(capacity=2)
        
        self.assertFalse(queue.is_full())
        queue.put("item1")
        self.assertFalse(queue.is_full())
        queue.put("item2")
        self.assertTrue(queue.is_full())
        
        queue.get()
        self.assertFalse(queue.is_full())
    
    def test_blocking_when_full(self):
        """Test that put() blocks when queue is full."""
        queue = BlockingQueue(capacity=2)
        queue.put("item1")
        queue.put("item2")
        
        put_completed = threading.Event()
        
        def delayed_put():
            queue.put("item3")
            put_completed.set()
        
        thread = threading.Thread(target=delayed_put)
        thread.start()
        
        # Give thread time to block
        time.sleep(0.1)
        self.assertFalse(put_completed.is_set())
        
        # Unblock by getting an item
        queue.get()
        thread.join(timeout=1)
        self.assertTrue(put_completed.is_set())
    
    def test_blocking_when_empty(self):
        """Test that get() blocks when queue is empty."""
        queue = BlockingQueue(capacity=2)
        
        get_completed = threading.Event()
        retrieved_item = []
        
        def delayed_get():
            item = queue.get()
            retrieved_item.append(item)
            get_completed.set()
        
        thread = threading.Thread(target=delayed_get)
        thread.start()
        
        # Give thread time to block
        time.sleep(0.1)
        self.assertFalse(get_completed.is_set())
        
        # Unblock by putting an item
        queue.put("test_item")
        thread.join(timeout=1)
        self.assertTrue(get_completed.is_set())
        self.assertEqual(retrieved_item[0], "test_item")
    
    def test_wait_notify_mechanism(self):
        """Test that wait/notify mechanism works correctly."""
        queue = BlockingQueue(capacity=1)
        
        # Fill queue
        queue.put("item1")
        
        put_blocked = threading.Event()
        put_completed = threading.Event()
        
        def blocking_put():
            put_blocked.set()
            queue.put("item2")
            put_completed.set()
        
        thread = threading.Thread(target=blocking_put)
        thread.start()
        
        # Wait for thread to block
        put_blocked.wait(timeout=1)
        time.sleep(0.1)
        
        # Verify put is blocked
        self.assertFalse(put_completed.is_set())
        
        # Unblock by getting item (notify)
        queue.get()
        
        # Verify put completes
        thread.join(timeout=1)
        self.assertTrue(put_completed.is_set())


if __name__ == "__main__":
    unittest.main(verbosity=2)
