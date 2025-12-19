"""
Custom BlockingQueue implementation demonstrating wait/notify mechanism.
Uses threading.Lock and threading.Condition for thread synchronization.
"""

import threading
from collections import deque
from typing import Any, Optional
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(threadName)s - %(message)s')


class BlockingQueue:
    """
    Thread-safe blocking queue implementation using Lock and Condition.
    Uses deque for efficient O(1) append and popleft operations.
    
    Demonstrates:
    - Thread synchronization with Lock
    - Wait/Notify mechanism with Condition
    - Blocking behavior when queue is full or empty
    """
    
    def __init__(self, capacity: int):
        """
        Initialize BlockingQueue with fixed capacity.
        
        Args:
            capacity: Maximum number of items the queue can hold
        """
        if capacity <= 0:
            raise ValueError("Queue capacity must be positive")
        
        self.capacity = capacity
        self.queue = deque()
        self.lock = threading.Lock()
        self.not_empty = threading.Condition(self.lock)
        self.not_full = threading.Condition(self.lock)
        
    def put(self, item: Any) -> None:
        """
        Put an item into the queue. Blocks if queue is full.
        
        Args:
            item: Item to be placed in the queue
        """
        with self.not_full:  # Acquire lock via condition
            # Wait while queue is full
            while len(self.queue) >= self.capacity:
                logging.info(f"Queue is full ({len(self.queue)}/{self.capacity}). Producer waiting...")
                self.not_full.wait()  # Release lock and wait for notification
            
            # Add item to queue
            self.queue.append(item)
            logging.info(f"Item added to queue. Queue size: {len(self.queue)}/{self.capacity}")
            
            # Notify consumer that queue is not empty
            self.not_empty.notify()
    
    def get(self) -> Any:
        """
        Get an item from the queue. Blocks if queue is empty.
        
        Returns:
            Item from the queue
        """
        with self.not_empty:  # Acquire lock via condition
            # Wait while queue is empty
            while len(self.queue) == 0:
                logging.info("Queue is empty. Consumer waiting...")
                self.not_empty.wait()  # Release lock and wait for notification
            
            # Remove and return item from queue (O(1) operation)
            item = self.queue.popleft()
            logging.info(f"Item removed from queue. Queue size: {len(self.queue)}/{self.capacity}")
            
            # Notify producer that queue is not full
            self.not_full.notify()
            
            return item
    
    def size(self) -> int:
        """
        Get current size of the queue (thread-safe).
        
        Returns:
            Number of items currently in the queue
        """
        with self.lock:
            return len(self.queue)
    
    def is_empty(self) -> bool:
        """
        Check if queue is empty (thread-safe).
        
        Returns:
            True if queue is empty, False otherwise
        """
        with self.lock:
            return len(self.queue) == 0
    
    def is_full(self) -> bool:
        """
        Check if queue is full (thread-safe).
        
        Returns:
            True if queue is full, False otherwise
        """
        with self.lock:
            return len(self.queue) >= self.capacity
