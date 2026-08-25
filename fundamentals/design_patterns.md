# Design Patterns — Complete Interview Guide

## Concept

**Design patterns** are reusable solutions to commonly occurring problems in software design. They are templates, not code — you adapt them to your specific situation.

**Three categories:**
- **Creational** — object creation mechanisms.
- **Structural** — how objects are composed.
- **Behavioral** — how objects communicate.

---

## Creational Patterns

### 1. Singleton

Ensures a class has only one instance and provides a global access point.

```python
# Thread-safe Singleton
import threading

class DatabaseConnection:
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:  # Double-checked locking
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if not self._initialized:
            self.connection = "Connected to DB"
            self._initialized = True

# Test
db1 = DatabaseConnection()
db2 = DatabaseConnection()
print(db1 is db2)  # True

# Pythonic alternative: module-level instance
# config.py
class Config:
    DEBUG = False
    DATABASE_URL = "postgresql://..."

config = Config()  # Module-level singleton
```

**Use when:** Logger, configuration manager, connection pool, thread pool.

**Pitfalls:** Hard to test (global state), violates Single Responsibility Principle, problematic in distributed systems.

---

### 2. Factory Method

Defines an interface for creating objects, but lets subclasses decide which class to instantiate.

```python
from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message: str) -> None:
        pass

class EmailNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Email: {message}")

class SMSNotification(Notification):
    def send(self, message: str) -> None:
        print(f"SMS: {message}")

class PushNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Push: {message}")

class NotificationFactory:
    @staticmethod
    def create(notification_type: str) -> Notification:
        factories = {
            "email": EmailNotification,
            "sms": SMSNotification,
            "push": PushNotification,
        }
        cls = factories.get(notification_type.lower())
        if not cls:
            raise ValueError(f"Unknown type: {notification_type}")
        return cls()

# Usage
notifier = NotificationFactory.create("email")
notifier.send("Your order has shipped!")
```

---

### 3. Builder

Constructs complex objects step by step.

```python
class QueryBuilder:
    def __init__(self):
        self._table = ""
        self._conditions = []
        self._columns = ["*"]
        self._limit = None
        self._order_by = None
    
    def from_table(self, table: str) -> "QueryBuilder":
        self._table = table
        return self  # Return self for chaining
    
    def select(self, *columns) -> "QueryBuilder":
        self._columns = list(columns)
        return self
    
    def where(self, condition: str) -> "QueryBuilder":
        self._conditions.append(condition)
        return self
    
    def order_by(self, column: str, direction: str = "ASC") -> "QueryBuilder":
        self._order_by = f"{column} {direction}"
        return self
    
    def limit(self, n: int) -> "QueryBuilder":
        self._limit = n
        return self
    
    def build(self) -> str:
        query = f"SELECT {', '.join(self._columns)} FROM {self._table}"
        if self._conditions:
            query += " WHERE " + " AND ".join(self._conditions)
        if self._order_by:
            query += f" ORDER BY {self._order_by}"
        if self._limit:
            query += f" LIMIT {self._limit}"
        return query

# Usage
query = (QueryBuilder()
    .from_table("users")
    .select("id", "name", "email")
    .where("status = 'active'")
    .where("age > 18")
    .order_by("name")
    .limit(10)
    .build())
print(query)
# SELECT id, name, email FROM users WHERE status = 'active' AND age > 18 ORDER BY name ASC LIMIT 10
```

---

## Structural Patterns

### 4. Decorator

Adds behavior to objects dynamically without modifying their class.

```python
import functools
import time
import logging

# Function decorator
def retry(max_attempts=3, delay=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        raise
                    time.sleep(delay)
                    print(f"Retry {attempt + 1}/{max_attempts}: {e}")
        return wrapper
    return decorator

def cache(func):
    """Simple memoization decorator."""
    memo = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in memo:
            memo[args] = func(*args)
        return memo[args]
    return wrapper

@retry(max_attempts=3, delay=0.5)
@cache
def fetch_data(url: str):
    # Simulated network call
    import requests
    return requests.get(url).json()

# Class-based decorator
class RateLimiter:
    def __init__(self, max_calls: int, period: float):
        self.max_calls = max_calls
        self.period = period
        self.calls = []
    
    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            self.calls = [c for c in self.calls if now - c < self.period]
            if len(self.calls) >= self.max_calls:
                raise Exception("Rate limit exceeded")
            self.calls.append(now)
            return func(*args, **kwargs)
        return wrapper

@RateLimiter(max_calls=5, period=1.0)
def api_call():
    return "API response"
```

---

### 5. Adapter

Converts the interface of a class into another interface clients expect.

```python
# Legacy payment system
class LegacyPaymentSystem:
    def make_payment(self, amount_cents: int, card_number: str) -> bool:
        print(f"Legacy: charging {amount_cents} cents to {card_number[-4:]}")
        return True

# New payment interface
class PaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount_dollars: float, card: dict) -> bool:
        pass

# Adapter
class LegacyPaymentAdapter(PaymentProcessor):
    def __init__(self, legacy_system: LegacyPaymentSystem):
        self._legacy = legacy_system
    
    def process(self, amount_dollars: float, card: dict) -> bool:
        amount_cents = int(amount_dollars * 100)
        return self._legacy.make_payment(amount_cents, card["number"])

# Usage
legacy = LegacyPaymentSystem()
processor = LegacyPaymentAdapter(legacy)
processor.process(29.99, {"number": "4111111111111111"})
```

---

### 6. Proxy

Provides a surrogate or placeholder for another object to control access.

```python
class DatabaseProxy:
    """Lazy initialization + access control proxy."""
    
    def __init__(self, user_role: str):
        self._db = None
        self._user_role = user_role
    
    def _get_db(self):
        if self._db is None:
            print("Initializing database connection...")
            self._db = RealDatabase()
        return self._db
    
    def query(self, sql: str):
        if self._user_role == "guest":
            raise PermissionError("Guests cannot query the database")
        return self._get_db().query(sql)
    
    def execute(self, sql: str):
        if self._user_role not in ("admin", "writer"):
            raise PermissionError("Insufficient permissions")
        return self._get_db().execute(sql)
```

---

## Behavioral Patterns

### 7. Observer

Defines a one-to-many dependency so that when one object changes state, all dependents are notified.

```python
from typing import List, Callable

class EventEmitter:
    """Generic observer/event system."""
    
    def __init__(self):
        self._listeners: dict[str, List[Callable]] = {}
    
    def on(self, event: str, callback: Callable) -> None:
        self._listeners.setdefault(event, []).append(callback)
    
    def off(self, event: str, callback: Callable) -> None:
        if event in self._listeners:
            self._listeners[event].remove(callback)
    
    def emit(self, event: str, *args, **kwargs) -> None:
        for callback in self._listeners.get(event, []):
            callback(*args, **kwargs)

# Usage
emitter = EventEmitter()

def on_user_created(user):
    print(f"Send welcome email to {user['email']}")

def on_user_created_analytics(user):
    print(f"Track signup event for {user['id']}")

emitter.on("user.created", on_user_created)
emitter.on("user.created", on_user_created_analytics)

emitter.emit("user.created", {"id": 1, "email": "alice@example.com"})
```

---

### 8. Strategy

Defines a family of algorithms, encapsulates each one, and makes them interchangeable.

```python
from abc import ABC, abstractmethod

class SortStrategy(ABC):
    @abstractmethod
    def sort(self, data: list) -> list:
        pass

class QuickSort(SortStrategy):
    def sort(self, data: list) -> list:
        if len(data) <= 1:
            return data
        pivot = data[len(data) // 2]
        left = [x for x in data if x < pivot]
        middle = [x for x in data if x == pivot]
        right = [x for x in data if x > pivot]
        return self.sort(left) + middle + self.sort(right)

class MergeSort(SortStrategy):
    def sort(self, data: list) -> list:
        if len(data) <= 1:
            return data
        mid = len(data) // 2
        left = self.sort(data[:mid])
        right = self.sort(data[mid:])
        return self._merge(left, right)
    
    def _merge(self, left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i]); i += 1
            else:
                result.append(right[j]); j += 1
        return result + left[i:] + right[j:]

class Sorter:
    def __init__(self, strategy: SortStrategy):
        self._strategy = strategy
    
    def set_strategy(self, strategy: SortStrategy):
        self._strategy = strategy
    
    def sort(self, data: list) -> list:
        return self._strategy.sort(data)

# Usage
sorter = Sorter(QuickSort())
print(sorter.sort([3, 1, 4, 1, 5, 9, 2, 6]))

sorter.set_strategy(MergeSort())
print(sorter.sort([3, 1, 4, 1, 5, 9, 2, 6]))
```

---

### 9. Command

Encapsulates a request as an object, allowing undo/redo, queuing, and logging.

```python
from abc import ABC, abstractmethod
from typing import List

class Command(ABC):
    @abstractmethod
    def execute(self) -> None:
        pass
    
    @abstractmethod
    def undo(self) -> None:
        pass

class TextEditor:
    def __init__(self):
        self.text = ""
    
    def insert(self, text: str, position: int) -> None:
        self.text = self.text[:position] + text + self.text[position:]
    
    def delete(self, position: int, length: int) -> None:
        self.text = self.text[:position] + self.text[position + length:]

class InsertCommand(Command):
    def __init__(self, editor: TextEditor, text: str, position: int):
        self._editor = editor
        self._text = text
        self._position = position
    
    def execute(self) -> None:
        self._editor.insert(self._text, self._position)
    
    def undo(self) -> None:
        self._editor.delete(self._position, len(self._text))

class CommandHistory:
    def __init__(self):
        self._history: List[Command] = []
    
    def execute(self, command: Command) -> None:
        command.execute()
        self._history.append(command)
    
    def undo(self) -> None:
        if self._history:
            self._history.pop().undo()

# Usage
editor = TextEditor()
history = CommandHistory()

history.execute(InsertCommand(editor, "Hello", 0))
history.execute(InsertCommand(editor, " World", 5))
print(editor.text)  # "Hello World"
history.undo()
print(editor.text)  # "Hello"
```

---

## SOLID Principles

| Principle | Description | Violation Example | Fix |
|---|---|---|---|
| **S**ingle Responsibility | Class has one reason to change | `User` class handles auth + email + DB | Split into `User`, `AuthService`, `EmailService` |
| **O**pen/Closed | Open for extension, closed for modification | `if type == "email": ...` | Use polymorphism / strategy pattern |
| **L**iskov Substitution | Subclass can replace parent without breaking | `Square` extends `Rectangle` but breaks area | Prefer composition |
| **I**nterface Segregation | Don't force clients to implement unused methods | Fat interface with 20 methods | Split into focused interfaces |
| **D**ependency Inversion | Depend on abstractions, not concretions | `class Service: db = MySQLDatabase()` | Inject `Database` interface |

---

## Pattern Quick Reference

| Pattern | Category | Problem Solved |
|---|---|---|
| Singleton | Creational | One instance globally |
| Factory | Creational | Create objects without specifying class |
| Builder | Creational | Construct complex objects step by step |
| Prototype | Creational | Clone objects |
| Adapter | Structural | Incompatible interfaces |
| Decorator | Structural | Add behavior dynamically |
| Proxy | Structural | Control access to object |
| Facade | Structural | Simplify complex subsystem |
| Composite | Structural | Tree structures |
| Observer | Behavioral | Event notification |
| Strategy | Behavioral | Interchangeable algorithms |
| Command | Behavioral | Undo/redo, queuing |
| Iterator | Behavioral | Traverse collections |
| Template Method | Behavioral | Algorithm skeleton |
| Chain of Responsibility | Behavioral | Pass request along handler chain |
