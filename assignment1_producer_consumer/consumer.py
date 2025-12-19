"""
Consumer module for producer-consumer pattern.
Demonstrates thread synchronization by reading from a shared blocking queue
and storing items in a destination container.
"""

import threading
import time
from typing import List
import logging

from models import Item


class Consumer(threading.Thread):
    """
    Consumer thread that reads items from shared queue and stores them in destination container.
    
    Demonstrates:
    - Thread synchronization
    - Blocking queue operations
    - Graceful shutdown with sentinel value
    """
    
    def __init__(self, destination_container: List[Item], shared_queue: 'BlockingQueue', name: str = "Consumer"):
        """
        Initialize Consumer thread.
        
        Args:
            destination_container: List to store consumed Item objects
            shared_queue: BlockingQueue instance for thread-safe communication
            name: Thread name for logging
        """
        super().__init__(name=name)
        self.destination_container = destination_container
        self.shared_queue = shared_queue
        self.daemon = False
        
    def run(self):
        """
        Main execution method for consumer thread.
        Reads items from queue and stores them in destination.
        Stops when receiving sentinel value (None).
        Uses try/except/finally for proper exception handling.
        """
        logging.info("Consumer started. Waiting for items...")
        
        try:
            while True:
                logging.info("Consumer attempting to get item from queue")
                item = self.shared_queue.get()  # Blocks if queue is empty
                
                # Check for sentinel value (poison pill)
                if item is None:
                    logging.info("Consumer received sentinel value. Shutting down.")
                    break
                
                # Store item in destination
                self.destination_container.append(item)
                logging.info(f"Consumer stored item: {item}. Total items: {len(self.destination_container)}")
                time.sleep(0.02)  # Simulate some processing time
        except Exception as e:
            logging.error(f"Consumer encountered error: {e}", exc_info=True)
        finally:
            logging.info("Consumer thread exiting.")
