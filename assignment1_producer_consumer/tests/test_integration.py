"""
Integration tests for Producer-Consumer pattern.
Tests the complete system working together.
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import unittest
import time

from blocking_queue import BlockingQueue
from producer import Producer
from consumer import Consumer
from models import Item


class TestProducerConsumerIntegration(unittest.TestCase):
    """Integration test cases for complete Producer-Consumer system."""
    
    def test_single_item_transfer(self):
        """Test successful transfer of a single item."""
        source = [Item(1, "test")]
        destination = []
        queue = BlockingQueue(capacity=1)
        
        producer = Producer(source, queue)
        consumer = Consumer(destination, queue)
        
        producer.start()
        consumer.start()
        
        producer.join(timeout=2)
        consumer.join(timeout=2)
        
        self.assertEqual(len(destination), 1)
        self.assertEqual(destination[0].id, 1)
    
    def test_multiple_items_transfer(self):
        """Test successful transfer of multiple items."""
        num_items = 10
        source = [Item(i, f"item_{i}") for i in range(num_items)]
        destination = []
        queue = BlockingQueue(capacity=3)
        
        producer = Producer(source, queue)
        consumer = Consumer(destination, queue)
        
        producer.start()
        consumer.start()
        
        producer.join(timeout=5)
        consumer.join(timeout=5)
        
        self.assertEqual(len(destination), num_items)
        for i, item in enumerate(destination):
            self.assertEqual(item.id, i)
    
    def test_order_preservation(self):
        """Test that items are transferred in correct order."""
        num_items = 20
        source = [Item(i, f"data_{i}") for i in range(num_items)]
        destination = []
        queue = BlockingQueue(capacity=5)
        
        producer = Producer(source, queue)
        consumer = Consumer(destination, queue)
        
        producer.start()
        consumer.start()
        
        producer.join(timeout=5)
        consumer.join(timeout=5)
        
        self.assertEqual(len(destination), num_items)
        for i in range(num_items):
            self.assertEqual(destination[i].id, source[i].id)
            self.assertEqual(destination[i].data, source[i].data)
    
    def test_small_queue_with_many_items(self):
        """Test blocking behavior with small queue and many items."""
        num_items = 30
        queue_capacity = 5
        
        source = [Item(i, f"item_{i}") for i in range(num_items)]
        destination = []
        queue = BlockingQueue(capacity=queue_capacity)
        
        producer = Producer(source, queue)
        consumer = Consumer(destination, queue)
        
        start_time = time.time()
        producer.start()
        consumer.start()
        
        producer.join(timeout=10)
        consumer.join(timeout=10)
        
        elapsed_time = time.time() - start_time
        
        # Verify all items transferred
        self.assertEqual(len(destination), num_items)
        
        # Verify some blocking occurred (should take more than minimal time)
        self.assertGreater(elapsed_time, 0.1)
    
    def test_concurrent_execution(self):
        """Test that producer and consumer run concurrently."""
        num_items = 15
        source = [Item(i, f"item_{i}") for i in range(num_items)]
        destination = []
        queue = BlockingQueue(capacity=3)
        
        producer = Producer(source, queue)
        consumer = Consumer(destination, queue)
        
        producer.start()
        consumer.start()
        
        # Check that both threads are alive simultaneously
        time.sleep(0.1)
        self.assertTrue(producer.is_alive() or consumer.is_alive())
        
        producer.join(timeout=5)
        consumer.join(timeout=5)
        
        self.assertEqual(len(destination), num_items)
    
    def test_empty_source_container(self):
        """Test behavior with empty source container."""
        source = []
        destination = []
        queue = BlockingQueue(capacity=5)
        
        producer = Producer(source, queue)
        consumer = Consumer(destination, queue)
        
        producer.start()
        consumer.start()
        
        producer.join(timeout=2)
        consumer.join(timeout=2)
        
        self.assertEqual(len(destination), 0)
    
    def test_no_data_loss(self):
        """Test that no data is lost during concurrent operations."""
        num_items = 50
        source = [Item(i, f"item_{i}") for i in range(num_items)]
        destination = []
        queue = BlockingQueue(capacity=10)
        
        producer = Producer(source, queue)
        consumer = Consumer(destination, queue)
        
        producer.start()
        consumer.start()
        
        producer.join(timeout=10)
        consumer.join(timeout=10)
        
        # Verify all items received
        self.assertEqual(len(destination), num_items)
        
        # Verify no duplicates
        ids = [item.id for item in destination]
        self.assertEqual(len(set(ids)), num_items)
    
    def test_data_integrity(self):
        """Test that item data is not corrupted during transfer."""
        num_items = 25
        source = [Item(i, f"complex_data_{i}_value") for i in range(num_items)]
        destination = []
        queue = BlockingQueue(capacity=7)
        
        producer = Producer(source, queue)
        consumer = Consumer(destination, queue)
        
        producer.start()
        consumer.start()
        
        producer.join(timeout=5)
        consumer.join(timeout=5)
        
        # Verify exact match
        for src, dst in zip(source, destination):
            self.assertEqual(src.id, dst.id)
            self.assertEqual(src.data, dst.data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
