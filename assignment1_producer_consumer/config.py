"""
Configuration module for Producer-Consumer pattern.
Centralizes key configuration parameters and logging setup.
"""

import logging

# Core Configuration
NUM_ITEMS = 30
QUEUE_CAPACITY = 5


def configure_logging():
    """Configure logging for the application."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(threadName)s - %(levelname)s - %(message)s',
        force=True
    )
