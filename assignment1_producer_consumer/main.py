"""
Main orchestration module for Producer-Consumer pattern demonstration.

This module demonstrates:
- Classic producer-consumer pattern
- Thread synchronization using custom blocking queue
- Wait/Notify mechanism
- Concurrent programming with multiple threads
"""

import logging

from blocking_queue import BlockingQueue
from producer import Producer
from consumer import Consumer
from models import create_sample_items
from config import NUM_ITEMS, QUEUE_CAPACITY, configure_logging

# Configure logging for the application
configure_logging()


def main(num_items=None, queue_capacity=None, producer_name=None, consumer_name=None):
    """
    Main execution function demonstrating producer-consumer pattern.
    
    Args:
        num_items: Number of items to transfer (default: from config.NUM_ITEMS)
        queue_capacity: Maximum queue capacity (default: from config.QUEUE_CAPACITY)
        producer_name: Custom name for producer thread (default: "ProducerThread")
        consumer_name: Custom name for consumer thread (default: "ConsumerThread")
    """
    # Use provided values or fall back to config defaults
    num_items = num_items if num_items is not None else NUM_ITEMS
    queue_capacity = queue_capacity if queue_capacity is not None else QUEUE_CAPACITY
    producer_name = producer_name or "ProducerThread"
    consumer_name = consumer_name or "ConsumerThread"
    
    logging.info("=" * 60)
    logging.info("Producer-Consumer Pattern Demonstration")
    logging.info("=" * 60)
    
    # Initialize containers
    source_container = create_sample_items(num_items)
    destination_container = []
    
    # Create shared blocking queue
    shared_queue = BlockingQueue(capacity=queue_capacity)
    
    logging.info(f"Configuration:")
    logging.info(f"  - Total items to transfer: {num_items}")
    logging.info(f"  - Queue capacity: {queue_capacity}")
    logging.info(f"  - Source container size: {len(source_container)}")
    logging.info(f"  - Destination container size: {len(destination_container)}")
    logging.info("=" * 60)
    
    # Create producer and consumer threads
    producer = Producer(source_container, shared_queue, name=producer_name)
    consumer = Consumer(destination_container, shared_queue, name=consumer_name)
    
    # Start threads
    logging.info("Starting threads...")
    producer.start()
    consumer.start()
    
    # Wait for both threads to complete
    logging.info("Waiting for threads to complete...")
    producer.join()
    consumer.join()
    
    # Verify results
    logging.info("=" * 60)
    logging.info("Execution completed!")
    logging.info(f"Items in source: {len(source_container)}")
    logging.info(f"Items in destination: {len(destination_container)}")
    logging.info(f"Queue size: {shared_queue.size()}")
    
    # Validation
    if len(destination_container) == num_items:
        logging.info("✓ SUCCESS: All items transferred successfully!")
        
        # Verify order and content
        all_match = all(
            src.id == dst.id and src.data == dst.data
            for src, dst in zip(source_container, destination_container)
        )
        
        if all_match:
            logging.info("✓ SUCCESS: All items transferred in correct order!")
        else:
            logging.warning("⚠ WARNING: Items transferred but order/content mismatch detected")
    else:
        logging.error(f"✗ FAILURE: Expected {num_items} items, got {len(destination_container)}")
    
    logging.info("=" * 60)


if __name__ == "__main__":
    main()

