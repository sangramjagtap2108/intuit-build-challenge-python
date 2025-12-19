# Assignment 1: Producer-Consumer Pattern

## Overview
Implementation of a classic producer-consumer pattern demonstrating advanced thread synchronization and concurrent programming in Python.

## Features Demonstrated

### 1. **Thread Synchronization**
- Custom `BlockingQueue` implementation using `threading.Lock`
- Thread-safe operations on shared data structures
- Proper resource locking and unlocking

### 2. **Wait/Notify Mechanism**
- `threading.Condition` for inter-thread communication
- Producer waits when queue is full
- Consumer waits when queue is empty
- Automatic notification on state changes

### 3. **Concurrent Programming**
- Separate producer and consumer threads running simultaneously
- Graceful shutdown using sentinel values (poison pill pattern)
- No data loss or race conditions

### 4. **Blocking Queues**
- Custom implementation (not using built-in `queue.Queue`)
- Fixed capacity with blocking behavior
- FIFO (First In, First Out) ordering

## Architecture

```
┌─────────────┐          ┌──────────────┐          ┌─────────────┐
│   Source    │          │   Blocking   │          │ Destination │
│  Container  │ ───────▶ │    Queue     │ ───────▶ │  Container  │
│ (30 items)  │          │ (capacity 5) │          │  (0→30)     │
└─────────────┘          └──────────────┘          └─────────────┘
      ▲                         ▲                         ▲
      │                         │                         │
 ┌────┴────┐              ┌─────┴─────┐            ┌─────┴─────┐
 │Producer │              │  Lock &   │            │ Consumer  │
 │ Thread  │              │ Condition │            │  Thread   │
 └─────────┘              └───────────┘            └───────────┘
```

## Components

### 1. **BlockingQueue** (`blocking_queue.py`)
Custom thread-safe queue implementation:
- **Capacity**: Fixed size (5 items)
- **Blocking Put**: Waits when queue is full
- **Blocking Get**: Waits when queue is empty
- **Thread Safety**: Uses Lock and Condition variables
- **Methods**:
  - `put(item)`: Add item (blocks if full)
  - `get()`: Remove and return item (blocks if empty)
  - `size()`: Get current queue size
  - `is_empty()`: Check if queue is empty
  - `is_full()`: Check if queue is full

### 2. **Producer** (`producer.py`)
Produces items and places them in the queue:
- Reads from source container (list of 30 items)
- Puts items into shared blocking queue
- Sends sentinel value (None) when complete
- Logs all operations for visibility

### 3. **Consumer** (`consumer.py`)
Consumes items from the queue:
- Gets items from shared blocking queue
- Stores items in destination container
- Stops when receiving sentinel value
- Logs all operations for visibility

### 4. **Main** (`main.py`)
Orchestrates the entire process:
- Creates sample data (30 structured items)
- Initializes shared queue with capacity 5
- Starts producer and consumer threads
- Waits for completion
- Validates results

## Data Structure

Items are structured dictionaries:
```python
{
    "id": 1,
    "data": "item_1",
    "timestamp": "2025-12-19T10:30:45.123456"
}
```

## Usage

### Run the demonstration:
```bash
python main.py
```

### Expected output:
- Detailed logging of all operations
- Producer/Consumer thread activities
- Queue state changes (full/empty)
- Blocking behavior demonstrations
- Final validation results

### Run tests:
```bash
python -m pytest test_producer_consumer.py -v
```

Or:
```bash
python test_producer_consumer.py
```

## Test Coverage

### BlockingQueue Tests
- ✓ Queue initialization with proper capacity
- ✓ Invalid capacity handling
- ✓ Basic put and get operations
- ✓ FIFO order preservation
- ✓ Queue full status detection
- ✓ Blocking behavior when full
- ✓ Blocking behavior when empty

### Producer-Consumer Integration Tests
- ✓ Single item transfer
- ✓ Multiple items transfer (10 items)
- ✓ Order preservation (20 items)
- ✓ Small queue with many items (30 items, capacity 5)
- ✓ Concurrent execution verification
- ✓ Empty source container handling
- ✓ Thread naming

### Thread Synchronization Tests
- ✓ No data loss with 50 items
- ✓ No duplicate items
- ✓ Wait/notify mechanism correctness

## Key Concepts Demonstrated

### 1. Race Condition Prevention
- Shared queue accessed by multiple threads
- Lock ensures mutual exclusion
- Only one thread modifies queue at a time

### 2. Deadlock Avoidance
- Proper use of Condition variables
- Always release lock when waiting
- Notification after state changes

### 3. Producer-Consumer Synchronization
```python
# Producer blocks when queue is full
while len(self.queue) >= self.capacity:
    self.not_full.wait()  # Release lock and wait

# Consumer blocks when queue is empty
while len(self.queue) == 0:
    self.not_empty.wait()  # Release lock and wait
```

### 4. Graceful Shutdown
- Sentinel value (None) signals completion
- Consumer stops when receiving sentinel
- No hanging threads or resource leaks

## Configuration

Easily adjustable parameters in `main.py`:
```python
NUM_ITEMS = 30          # Total items to transfer
QUEUE_CAPACITY = 5      # Maximum queue size
```

## Requirements

- Python 3.7+
- No external dependencies (uses standard library)
- For testing: `pytest` (optional)

## Performance Characteristics

- **Small Queue**: Forces blocking behavior, demonstrates synchronization
- **Processing Delays**: Simulated with `time.sleep()` to visualize thread interaction
- **Logging**: Comprehensive logs show exact execution flow

## Expected Results

When running `main.py`, you should see:
1. Producer putting items (occasionally waiting when queue is full)
2. Consumer getting items (occasionally waiting when queue is empty)
3. All 30 items successfully transferred
4. Items in correct order
5. Both threads exit gracefully

## Learning Outcomes

After reviewing this implementation, you understand:
- How to implement thread-safe data structures
- When and how to use Lock vs Condition
- Producer-consumer pattern in practice
- Blocking queue internals
- Wait/notify mechanism
- Concurrent programming best practices

