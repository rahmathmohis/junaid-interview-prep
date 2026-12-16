# Databases — Complete Interview Guide

## Concept

Databases store, organize, and retrieve data. Understanding database internals, indexing, transactions, and the SQL vs NoSQL trade-off is critical for SDE interviews.

---

## Table of Contents

1. [SQL Fundamentals](#1-sql-fundamentals)
2. [Indexing Deep Dive](#2-indexing-deep-dive)
3. [Transactions & ACID](#3-transactions--acid)
4. [NoSQL Databases](#4-nosql-databases)
5. [SQL vs NoSQL](#5-sql-vs-nosql)
6. [Database Scaling](#6-database-scaling)
7. [Interview Q&A](#7-interview-qa)

---

## 1. SQL Fundamentals

### Essential SQL Patterns

```sql
-- Window Functions (frequently asked)
SELECT
    employee_id,
    department,
    salary,
    RANK() OVER (PARTITION BY department ORDER BY salary DESC) AS dept_rank,
    ROW_NUMBER() OVER (ORDER BY salary DESC) AS overall_rank,
    LAG(salary) OVER (PARTITION BY department ORDER BY salary) AS prev_salary,
    SUM(salary) OVER (PARTITION BY department) AS dept_total
FROM employees;

-- CTE (Common Table Expression)
WITH dept_avg AS (
    SELECT department, AVG(salary) AS avg_salary
    FROM employees
    GROUP BY department
),
ranked AS (
    SELECT e.*, d.avg_salary,
           RANK() OVER (PARTITION BY e.department ORDER BY e.salary DESC) AS rnk
    FROM employees e
    JOIN dept_avg d ON e.department = d.department
)
SELECT * FROM ranked WHERE rnk <= 3;  -- Top 3 earners per department

-- Recursive CTE (org chart, hierarchy)
WITH RECURSIVE org_chart AS (
    SELECT id, name, manager_id, 0 AS level
    FROM employees
    WHERE manager_id IS NULL  -- Root (CEO)

    UNION ALL

    SELECT e.id, e.name, e.manager_id, oc.level + 1
    FROM employees e
    JOIN org_chart oc ON e.manager_id = oc.id
)
SELECT * FROM org_chart ORDER BY level, name;

-- Find Nth highest salary
SELECT DISTINCT salary
FROM employees
ORDER BY salary DESC
LIMIT 1 OFFSET N-1;  -- N=2 gives 2nd highest

-- Gaps and Islands
SELECT
    MIN(date) AS start_date,
    MAX(date) AS end_date
FROM (
    SELECT date,
           date - ROW_NUMBER() OVER (ORDER BY date) * INTERVAL '1 day' AS grp
    FROM active_days
) t
GROUP BY grp;

-- Pivot (conditional aggregation)
SELECT
    department,
    SUM(CASE WHEN gender = 'M' THEN 1 ELSE 0 END) AS male_count,
    SUM(CASE WHEN gender = 'F' THEN 1 ELSE 0 END) AS female_count
FROM employees
GROUP BY department;
```

### JOIN Types

```sql
-- INNER JOIN: only matching rows
SELECT e.name, d.dept_name
FROM employees e
INNER JOIN departments d ON e.dept_id = d.id;

-- LEFT JOIN: all from left, matching from right (NULL if no match)
SELECT e.name, d.dept_name
FROM employees e
LEFT JOIN departments d ON e.dept_id = d.id;

-- SELF JOIN: join table with itself
SELECT e1.name AS employee, e2.name AS manager
FROM employees e1
LEFT JOIN employees e2 ON e1.manager_id = e2.id;

-- CROSS JOIN: cartesian product
SELECT a.color, b.size
FROM colors a
CROSS JOIN sizes b;
```

---

## 2. Indexing Deep Dive

### B-Tree Index (Default)

```text
B-Tree structure for index on salary:
                [50]
               /    \
          [25, 40]  [75, 90]
         /  |  \    /  |  \
       [10][30][45][60][80][95]

- Balanced: O(log n) search, insert, delete
- Supports: =, <, >, BETWEEN, LIKE 'prefix%'
- Does NOT support: LIKE '%suffix', functions on column
```

### Index Types

| Type | Use Case | Example |
|---|---|---|
| B-Tree | Default, range queries | `WHERE age > 25` |
| Hash | Equality only | `WHERE id = 42` |
| Composite | Multiple columns | `WHERE dept = 'Eng' AND salary > 100k` |
| Covering | All needed columns in index | Avoids table lookup |
| Partial | Subset of rows | `WHERE status = 'active'` |
| Full-text | Text search | `WHERE MATCH(body) AGAINST('keyword')` |
| GiST/GIN | Geometric, JSON, arrays | PostgreSQL specific |

### Index Best Practices

```sql
-- Composite index: column order matters
-- Index on (dept, salary) helps:
--   WHERE dept = 'Eng'                    ✅
--   WHERE dept = 'Eng' AND salary > 100k  ✅
--   WHERE salary > 100k                   ❌ (can't skip first column)

-- Covering index: include all SELECT columns
CREATE INDEX idx_covering ON orders(customer_id, status)
INCLUDE (order_date, total_amount);  -- PostgreSQL syntax

-- Partial index: index only relevant rows
CREATE INDEX idx_active_users ON users(email)
WHERE status = 'active';  -- Only index active users

-- Index on expression
CREATE INDEX idx_lower_email ON users(LOWER(email));
-- Now: WHERE LOWER(email) = 'user@example.com' uses index
```

### When Indexes Hurt

- **Write-heavy tables** — every INSERT/UPDATE/DELETE must update all indexes.
- **Low cardinality columns** — `WHERE gender = 'M'` (50% of rows) — full scan may be faster.
- **Small tables** — full scan is faster than index lookup.
- **Functions on indexed column** — `WHERE YEAR(created_at) = 2024` won't use index on `created_at`.

### EXPLAIN / Query Plan

```sql
EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 42;
-- Look for: Seq Scan (bad for large tables), Index Scan (good), Index Only Scan (best)
-- Check: actual rows vs estimated rows (bad estimates → stale statistics)
-- Run: ANALYZE table_name; to update statistics
```

---

## 3. Transactions & ACID

### ACID Properties

| Property | Meaning | Implementation |
|---|---|---|
| **Atomicity** | All or nothing | Undo log / rollback |
| **Consistency** | DB moves from valid state to valid state | Constraints, triggers |
| **Isolation** | Concurrent transactions don't interfere | Locks, MVCC |
| **Durability** | Committed data survives crashes | Write-ahead log (WAL) |

### Isolation Levels

| Level | Dirty Read | Non-Repeatable Read | Phantom Read |
|---|---|---|---|
| READ UNCOMMITTED | ✅ Possible | ✅ Possible | ✅ Possible |
| READ COMMITTED | ❌ Prevented | ✅ Possible | ✅ Possible |
| REPEATABLE READ | ❌ Prevented | ❌ Prevented | ✅ Possible (MySQL: ❌) |
| SERIALIZABLE | ❌ Prevented | ❌ Prevented | ❌ Prevented |

```sql
-- Set isolation level
SET TRANSACTION ISOLATION LEVEL REPEATABLE READ;
BEGIN;
-- ... operations ...
COMMIT;
```

### MVCC (Multi-Version Concurrency Control)

PostgreSQL and MySQL InnoDB use MVCC:
- Each row has a version (transaction ID).
- Readers see a consistent snapshot without blocking writers.
- Writers create new versions; old versions are garbage collected.
- Enables high concurrency without read locks.

### Locking

```sql
-- Shared lock (read lock) — multiple readers allowed
SELECT * FROM accounts WHERE id = 1 FOR SHARE;

-- Exclusive lock (write lock) — blocks all other access
SELECT * FROM accounts WHERE id = 1 FOR UPDATE;

-- Deadlock example:
-- T1: UPDATE accounts SET balance = balance - 100 WHERE id = 1;
-- T2: UPDATE accounts SET balance = balance - 100 WHERE id = 2;
-- T1: UPDATE accounts SET balance = balance + 100 WHERE id = 2; -- waits for T2
-- T2: UPDATE accounts SET balance = balance + 100 WHERE id = 1; -- waits for T1 → DEADLOCK
```

---

## 4. NoSQL Databases

### Types

| Type | Examples | Data Model | Use Case |
|---|---|---|---|
| Key-Value | Redis, DynamoDB, Memcached | Key → Value | Caching, sessions, leaderboards |
| Document | MongoDB, CouchDB, Firestore | JSON documents | Catalogs, user profiles, CMS |
| Column-Family | Cassandra, HBase | Column families | Time-series, IoT, analytics |
| Graph | Neo4j, Amazon Neptune | Nodes + Edges | Social networks, recommendations |
| Time-Series | InfluxDB, TimescaleDB | Timestamped data | Metrics, monitoring |
| Search | Elasticsearch, Solr | Inverted index | Full-text search, log analysis |

### Cassandra Data Model

```sql
-- Cassandra: partition key determines node; clustering key determines order within partition
CREATE TABLE messages (
    conversation_id UUID,
    message_id TIMEUUID,
    sender_id UUID,
    content TEXT,
    PRIMARY KEY (conversation_id, message_id)  -- partition + clustering
) WITH CLUSTERING ORDER BY (message_id DESC);

-- Query MUST include partition key
SELECT * FROM messages WHERE conversation_id = ? LIMIT 50;
-- Cannot do: WHERE sender_id = ? (no partition key)
-- Solution: create separate table for sender queries (denormalization)
```

### MongoDB Patterns

```javascript
// Document model
{
  "_id": ObjectId("..."),
  "user_id": "u123",
  "name": "Alice",
  "orders": [
    {"order_id": "o1", "total": 99.99, "status": "shipped"},
    {"order_id": "o2", "total": 49.99, "status": "pending"}
  ],
  "address": {
    "city": "New York",
    "zip": "10001"
  }
}

// Aggregation pipeline
db.orders.aggregate([
  { $match: { status: "completed" } },
  { $group: { _id: "$customer_id", total: { $sum: "$amount" } } },
  { $sort: { total: -1 } },
  { $limit: 10 }
]);
```

---

## 5. SQL vs NoSQL

| Aspect | SQL (RDBMS) | NoSQL |
|---|---|---|
| Schema | Fixed, predefined | Flexible, dynamic |
| Relationships | Foreign keys, JOINs | Denormalization, embedding |
| ACID | Full ACID | Varies (BASE: Basically Available, Soft state, Eventually consistent) |
| Scaling | Vertical (primarily) | Horizontal (designed for) |
| Query language | SQL (standardized) | Varies by database |
| Consistency | Strong | Eventual (usually) |
| Use case | Complex queries, transactions | High scale, flexible schema |

**Choose SQL when:**
- Complex relationships and JOINs needed.
- Strong consistency required (financial transactions).
- Schema is well-defined and stable.
- Complex reporting and analytics.

**Choose NoSQL when:**
- Massive scale (millions of writes/sec).
- Flexible or evolving schema.
- Simple access patterns (key-value, document).
- Geographic distribution needed.

---

## 6. Database Scaling

### Read Replicas

```text
Primary (writes) ──→ Replica 1 (reads)
                 ──→ Replica 2 (reads)
                 ──→ Replica 3 (reads)

- Replication lag: typically < 1 second
- Read-your-writes: route reads to primary after writes
- Use case: read-heavy workloads (10:1 read/write ratio)
```

### Sharding (Horizontal Partitioning)

```text
Shard 1: user_id 0-999,999
Shard 2: user_id 1,000,000-1,999,999
Shard 3: user_id 2,000,000-2,999,999

Sharding strategies:
- Range-based: easy range queries, hot spots possible
- Hash-based: even distribution, no range queries
- Directory-based: flexible, lookup table overhead
- Consistent hashing: minimal reshuffling when adding nodes
```

### Connection Pooling

```python
# Without pooling: new connection per request (expensive)
# With pooling: reuse connections from pool

# SQLAlchemy connection pool
from sqlalchemy import create_engine
engine = create_engine(
    "postgresql://user:pass@host/db",
    pool_size=20,          # Persistent connections
    max_overflow=10,       # Extra connections when pool full
    pool_timeout=30,       # Wait time for connection
    pool_recycle=3600      # Recycle connections after 1 hour
)
```

---

## 7. Interview Q&A

### Q1: What is the N+1 query problem?

**Answer:**
N+1 occurs when fetching N records and then making N additional queries for related data.

```python
# N+1 problem
users = User.query.all()          # 1 query
for user in users:
    orders = user.orders.all()    # N queries (one per user)

# Solution: eager loading
users = User.query.options(joinedload(User.orders)).all()  # 1 query with JOIN
```

### Q2: What is database normalization? When would you denormalize?

**Answer:**
Normalization eliminates redundancy by organizing data into related tables (1NF → 2NF → 3NF → BCNF).

Denormalize when:
- Read performance is critical and JOINs are too slow.
- Data is read much more than written.
- Reporting/analytics queries span many tables.
- NoSQL databases (designed for denormalization).

### Q3: Explain the CAP theorem.

**Answer:**
In a distributed system, you can only guarantee two of three:
- **Consistency** — all nodes see the same data at the same time.
- **Availability** — every request gets a response.
- **Partition tolerance** — system works despite network partitions.

Since network partitions are unavoidable, you choose CP (consistent + partition tolerant) or AP (available + partition tolerant).

- **CP systems:** HBase, Zookeeper, MongoDB (with strong consistency).
- **AP systems:** Cassandra, DynamoDB, CouchDB.

### Q4: What is an index and how does it work?

**Answer:**
An index is a separate data structure (usually B-tree) that maps column values to row locations, enabling fast lookups without full table scans.

Trade-off: Indexes speed up reads but slow down writes (index must be updated on every INSERT/UPDATE/DELETE) and consume storage.

### Q5: What is the difference between clustered and non-clustered index?

**Answer:**
- **Clustered index** — determines the physical order of data in the table. Only one per table. In MySQL InnoDB, the primary key is always the clustered index.
- **Non-clustered index** — separate structure with pointers to actual rows. Multiple allowed per table.

Clustered index lookups are faster (data is right there); non-clustered requires an extra lookup to the actual row.
