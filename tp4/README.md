# Assignment 4: Threads & Synchronization

# Safwan Khababa

## Project Description
This assignment explores the challenges of multi-threaded programming, specifically focusing on shared memory access, identifying data corruption through Race Conditions, and implementing a Mutex/Lock mechanism to guarantee thread safety.

---

## Technical Report

### 1. What is a Race Condition? (Observations from Part 1)
Based on the observations from Part 1, a Race Condition occurs when multiple concurrent threads try to modify a shared global variable simultaneously without any coordination. 

The core issue stems from the fact that the high-level code operation `counter += 1` is not atomic. At the CPU and OS instruction level, it is executed as three distinct steps:
1. Read: Load the current value of the counter from main memory into a local thread register.
2. Modify: Increment the register value by 1.
3. Write : Copy the updated value back from the register to the shared memory location.



When multiple threads execute this cycle concurrently, the OS scheduler can interrupt a thread mid-cycle. A second thread then reads the old value, increments it, and writes it back. When the first thread resumes, it overwrites the progress of the second thread, causing "lost updates."

### 2. How the Mutex/Lock Solved the Problem (Part 2)
To solve this concurrency failure, a Mutex (Mutual Exclusion Lock) via `threading.Lock()` was introduced in Part 2. 

The lock acts as a digital gatekeeper:
* Before a thread accesses the counter, it must execute `acquire()`.
* If another thread holds the lock, the requesting thread is blocked until the owning thread finishes and executes `release()`.

This serialization guarantees that only one thread can execute the counter increment at any given split-second, eradicating interleaving errors.

---

## Documentation 
tp4 terminal

## How to Run the Program

Execute the script inside your terminal or cloud environment:
```bash
python3 thread.py
