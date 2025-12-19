"""
Producer module for producer-consumer pattern.
Demonstrates thread synchronization by reading from a source container
and placing items into a shared blocking queue.
"""

import threading
import time
from typing import List
import logging

from models import Item


class Producer(threading.Thread):
    """
    Producer thread that reads items from source container and places them into shared queue.
    
    Demonstrates:
    - Thread synchronization
    - Blocking queue operations
    - Graceful shutdown mechanism
    """
    
    def __init__(self, source_container: List[Item], shared_queue: 'BlockingQueue', name: str = "Producer"):
        """
        Initialize Producer thread.
        
        Args:
            source_container: List of Item objects to produce
            shared_queue: BlockingQueue instance for thread-safe communication
            name: Thread name for logging
        """
        super().__init__(name=name)
        self.source_container = source_container
        self.shared_queue = shared_queue
        self.daemon = False
        
    def run(self):
        """
        Main execution method for producer thread.
        Reads items from source and puts them into the queue.
        Uses try/finally to ensure sentinel value is always sent.
        """
        logging.info(f"Producer started. Items to produce: {len(self.source_container)}")
        
        try:
            for item in self.source_container:
                logging.info(f"Producer attempting to put item: {item}")
                self.shared_queue.put(item)  # Blocks if queue is full
                logging.info(f"Producer successfully put item: {item}")
                time.sleep(0.01)  # Simulate some processing time
        except Exception as e:
            logging.error(f"Producer encountered error: {e}", exc_info=True)
        finally:
            # Signal consumer that production is complete by sending sentinel value
            # This MUST execute even if an exception occurs to prevent consumer deadlock
            logging.info("Producer finished. Sending sentinel value.")
            self.shared_queue.put(None)  # None acts as poison pill
            logging.info("Producer thread exiting.")
