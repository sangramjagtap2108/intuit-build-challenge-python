# Intuit Build Challenge – Python

This repository contains my solution for the **Intuit Build Challenge**, implemented in **Python 3.11.5**.  
It includes two assignments designed to demonstrate core skills in **multithreading**, **synchronization**, **functional programming**, and **data analysis**.

---

## 🔹 Assignments Overview

### 📘 Assignment 1: Producer-Consumer with Thread Synchronization

Implements a classic **producer-consumer system** using Python’s `threading` and `queue` modules.

**Key Features:**
- Multi-threaded design (Producer and Consumer threads)
- Thread-safe buffer using `queue.Queue`
- Blocking behavior (producer waits if full, consumer waits if empty)
- Graceful shutdown using sentinel values
- Unit tests using `unittest`

📁 Folder: [`assignment1_producer_consumer/`](./assignment1_producer_consumer)

---

### 📗 Assignment 2: CSV Data Analysis with Functional Programming

Performs aggregation and grouping operations on a sample sales dataset using functional programming tools.

**Key Features:**
- Reads and processes CSV files
- Uses `pandas`, `lambda`, `groupby`, etc.
- Functional programming for clean transformations
- Unit tests to validate analytical results

📁 Folder: [`assignment2_csv_analysis/`](./assignment2_csv_analysis)

---

## ▶️ How to Run

> 💡 Ensure your virtual environment is activated before running code.

### 🧵 Assignment 1

```bash
cd assignment1_producer_consumer
python main.py
```

### 📊 Assignment 2

```bash
cd assignment2_csv_analysis
python main.py
```

---

## 🧪 How to Run Tests

```bash
# From the root directory
python -m unittest discover
```

Or run specific tests:

```bash
# Assignment 1
cd assignment1_producer_consumer
python -m unittest test_producer_consumer.py

# Assignment 2
cd assignment2_csv_analysis
python -m unittest test_analysis.py
```

---

## 📁 Folder Structure

```
intuit-build-challenge-python/
│
├── assignment1_producer_consumer/
│   ├── main.py
│   ├── producer.py
│   ├── consumer.py
│   ├── test_producer_consumer.py
│   └── README.md
│
├── assignment2_csv_analysis/
│   ├── main.py
│   ├── analysis.py
│   ├── utils.py
│   ├── sales_data.csv
│   ├── test_analysis.py
│   └── README.md
│
├── venv/                   # Virtual environment (not committed)
├── .gitignore
├── requirements.txt
└── README.md               # This file
```

---

## ✅ Project Status

- [x] Repository initialized and cloned locally
- [x] Virtual environment created and activated
- [x] Folder structure organized
- [ ] Assignment 1 implementation in progress
- [ ] Assignment 2 pending
- [ ] Unit tests to be added
- [ ] Final documentation and output

---

## 👨‍💻 Author

**Sangram Jagtap**  
*M.S. Software Engineering – San José State University*  
*Python | Multithreading | Functional Programming | Data Engineering*
