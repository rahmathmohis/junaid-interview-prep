# Concurrency & Multithreading — Complete Interview Guide

## Concept

**Concurrency** is about dealing with multiple tasks at once (structure). **Parallelism** is about doing multiple tasks simultaneously (execution). Concurrency is a design property; parallelism is a runtime property.

---

## Theory

### Processes vs Threads vs Coroutines

| Aspect | Process | Thread | Coroutine |
|---|---|---|---|
| Memory | Separate | Shared | Shared |
| Creation cost | High | Medium | Very low |
| Switching cost | High (OS) | Medium (OS) | Very low (user-space) |
| Communication | IPC | Shared memory | Shared memory |
| Parallelism | True (multi-core) | True (multi-core) | Cooperative (single-thread) |
| Python | `multiprocessing` | `threading` | `asyncio` |

### Python's GIL

The **Global Interpreter Lock (GIL)** is a mutex in CPython that allows only one thread to execute Python bytecode at a time.

- **I/O-bound tasks** → `threading` works well (GIL released during I/O).
- **CPU-bound tasks** → Use `multiprocessing` (separate processes, no GIL).
- **Async I/O** → `asyncio` (single-threaded, cooperative multitasking).

```python
# GIL impact demonstration
import threading
import time

counter = 0

def increment(n):
    global counter
    for _ in range(n):
        counter += 1  # NOT thread-safe! Race condition possible

t1 = threading.Thread(target=increment, args=(100000,))
t2 = threading.Thread(target=increment, args=(100000,))
t1.start(); t2.start()
t1.join(); t2.join()
print(counter)  # May NOT be 200000 due to race condition
```

---

## Key Interview Points

- **Race condition** — outcome depends on thread scheduling order.
- **Deadlock** — two threads each waiting for the other's lock.
- **Livelock** — threads keep changing state in response to each other but make no progress.
- **Starvation** — a thread never gets CPU time.
- **Thread safety** — code behaves correctly under concurrent execution.
- Know the difference between `Lock`, `RLock`, `Semaphore`, `Event`, `Condition`.
- Know `asyncio` for I/O-bound concurrency in Python.

---

## Synchronization Primitives

### Lock (Mutex)

```python
import threading

lock = threading.Lock()
counter = 0

def safe_increment(n):
    global counter
    for _ in range(n):
        with lock:  # Acquire and release automatically
            counter += 1

t1 = threading.Thread(target=safe_increment, args=(100000,))
t2 = threading.Thread(target=safe_increment, args=(100000,))
t1.start(); t2.start()
t1.join(); t2.join()
print(counter)  # Always 200000
```

### RLock (Reentrant Lock)

```python
# RLock can be acquired multiple times by the same thread
rlock = threading.RLock()

def recursive_function(n):
    with rlock:
        if n > 0:
            recursive_function(n - 1)  # Same thread can re-acquire
```

### Semaphore

```python
# Semaphore limits concurrent access to a resource
semaphore = threading.Semaphore(3)  # Max 3 concurrent threads

def limited_resource(thread_id):
    with semaphore:
        print(f"Thread {thread_id} accessing resource")
        time.sleep(1)
        print(f"Thread {thread_id} done")

threads = [threading.Thread(target=limited_resource, args=(i,)) for i in range(10)]
for t in threads: t.start()
for t in threads: t.join()
```

### Event

```python
# Event for thread signaling
event = threading.Event()

def waiter():
    print("Waiting for event...")
    event.wait()  # Block until event is set
    print("Event received!")

def setter():
    time.sleep(2)
    event.set()  # Signal all waiting threads

t1 = threading.Thread(target=waiter)
t2 = threading.Thread(target=setter)
t1.start(); t2.start()
t1.join(); t2.join()
```

### Condition

```python
# Condition for producer-consumer pattern
condition = threading.Condition()
buffer = []
MAX_SIZE = 5

def producer():
    for i in range(10):
        with condition:
            while len(buffer) >= MAX_SIZE:
                condition.wait()  # Wait until space available
            buffer.append(i)
            print(f"Produced: {i}, buffer: {buffer}")
            condition.notify_all()

def consumer():
    consumed = 0
    while consumed < 10:
        with condition:
            while not buffer:
                condition.wait()  # Wait until item available
            item = buffer.pop(0)
            consumed += 1
            print(f"Consumed: {item}, buffer: {buffer}")
            condition.notify_all()
```

---

## Thread Pool

```python
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import requests

# ThreadPoolExecutor — I/O-bound tasks
def fetch_url(url):
    response = requests.get(url)
    return response.status_code

urls = ["https://httpbin.org/get"] * 10

with ThreadPoolExecutor(max_workers=5) as executor:
    futures = [executor.submit(fetch_url, url) for url in urls]
    results = [f.result() for f in futures]
print(results)

# ProcessPoolExecutor — CPU-bound tasks
def cpu_intensive(n):
    return sum(i * i for i in range(n))

with ProcessPoolExecutor(max_workers=4) as executor:
    results = list(executor.map(cpu_intensive, [10**6] * 8))
```

---

## asyncio (Async/Await)

```python
import asyncio
import aiohttp

# Async I/O — single thread, cooperative multitasking
async def fetch(session, url):
    async with session.get(url) as response:
        return await response.text()

async def main():
    urls = ["https://httpbin.org/get"] * 5
    async with aiohttp.ClientSession() as session:
        tasks = [fetch(session, url) for url in urls]
        results = await asyncio.gather(*tasks)
    return results

# Run
asyncio.run(main())

# asyncio primitives
async def producer_consumer():
    queue = asyncio.Queue(maxsize=5)
    
    async def producer():
        for i in range(10):
            await queue.put(i)
            print(f"Produced {i}")
    
    async def consumer():
        while True:
            item = await queue.get()
            print(f"Consumed {item}")
            queue.task_done()
            if item == 9:
                break
    
    await asyncio.gather(producer(), consumer())

asyncio.run(producer_consumer())
```

---

## Deadlock

### Four Conditions (Coffman Conditions)

All four must hold for deadlock:
1. **Mutual exclusion** — resource held by only one thread.
2. **Hold and wait** — thread holds resource while waiting for another.
3. **No preemption** — resources can't be forcibly taken.
4. **Circular wait** — circular chain of threads waiting for each other.

### Deadlock Example and Prevention

```python
import threading

lock_a = threading.Lock()
lock_b = threading.Lock()

# DEADLOCK: Thread 1 holds A, waits for B
#           Thread 2 holds B, waits for A
def thread1():
    with lock_a:
        time.sleep(0.1)
        with lock_b:  # Waits forever if thread2 holds lock_b
            print("Thread 1 done")

def thread2():
    with lock_b:
        time.sleep(0.1)
        with lock_a:  # Waits forever if thread1 holds lock_a
            print("Thread 2 done")

# PREVENTION: Always acquire locks in the same order
def thread1_safe():
    with lock_a:
        with lock_b:
            print("Thread 1 done")

def thread2_safe():
    with lock_a:  # Same order as thread1_safe
        with lock_b:
            print("Thread 2 done")

# PREVENTION: Use timeout
def thread_with_timeout():
    if lock_a.acquire(timeout=1):
        try:
            if lock_b.acquire(timeout=1):
                try:
                    print("Got both locks")
                finally:
                    lock_b.release()
            else:
                print("Could not acquire lock_b, releasing lock_a")
        finally:
            lock_a.release()
```

---

## Thread-Safe Data Structures

```python
import queue

# Thread-safe queue (FIFO)
q = queue.Queue(maxsize=10)
q.put(item)
item = q.get()
q.task_done()
q.join()  # Wait until all items processed

# Priority queue
pq = queue.PriorityQueue()
pq.put((priority, item))

# LIFO queue
lq = queue.LifoQueue()

# Thread-safe counter using atomic operations
from threading import Lock
class AtomicCounter:
    def __init__(self):
        self._value = 0
        self._lock = Lock()
    
    def increment(self):
        with self._lock:
            self._value += 1
            return self._value
    
    @property
    def value(self):
        with self._lock:
            return self._value
```

---

## Interview Q&A

### Q1: What is the difference between concurrency and parallelism?

**Answer:**
- **Concurrency** is about structure — designing a program to handle multiple tasks. Tasks may interleave on a single core.
- **Parallelism** is about execution — tasks literally run simultaneously on multiple cores.
- Example: A single-core CPU can be concurrent (context switching) but not parallel. A multi-core CPU can be both.

### Q2: How does Python's GIL affect multithreading?

**Answer:**
The GIL prevents multiple threads from executing Python bytecode simultaneously. This means:
- **I/O-bound tasks** (network, disk) benefit from threading because the GIL is released during I/O waits.
- **CPU-bound tasks** don't benefit from threading — use `multiprocessing` instead.
- `asyncio` avoids the GIL issue by using cooperative multitasking in a single thread.

### Q3: What is a race condition? How do you prevent it?

**Answer:**
A race condition occurs when the outcome depends on the relative timing of thread execution. Prevention:
- Use **locks/mutexes** to protect shared state.
- Use **atomic operations** where available.
- Use **thread-safe data structures** (e.g., `queue.Queue`).
- Prefer **immutable data** to eliminate shared mutable state.
- Use **message passing** instead of shared memory.

### Q4: Explain the producer-consumer problem.

**Answer:**
Producer creates items; consumer processes them. Challenges:
- Consumer must wait when buffer is empty.
- Producer must wait when buffer is full.
- Solution: Use a bounded queue with condition variables or `queue.Queue`.

---

## Practice Questions

### Easy
1. Implement a thread-safe counter.
2. Create a simple producer-consumer with `queue.Queue`.

### Medium
3. Implement a thread-safe LRU cache.
4. Implement a connection pool.
5. Implement a rate limiter using semaphores.
6. Implement `asyncio`-based concurrent HTTP fetcher.

### Hard
7. Implement a read-write lock (multiple readers, single writer).
8. Implement a thread-safe bounded blocking queue from scratch.
9. Implement a deadlock detector.
