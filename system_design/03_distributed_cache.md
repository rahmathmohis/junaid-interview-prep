# System Design: Distributed Cache

> **Interview Difficulty:** FAANG Senior/Staff Level  
> **Related Systems:** Redis, Memcached, Apache Ignite, Hazelcast, Amazon ElastiCache  
> **Key Themes:** Consistency, Availability, Partition Tolerance, Performance

---

## 1. Requirements

### Functional Requirements

1. **GET(key)** — Retrieve the value associated with a key; return `null` if not found or expired.
2. **SET(key, value, ttl)** — Store a key-value pair with an optional time-to-live (TTL).
3. **DELETE(key)** — Remove a key-value pair from the cache.
4. **EXISTS(key)** — Check whether a key exists and has not expired.
5. **TTL support** — Keys automatically expire after a configured duration.
6. **Eviction** — When memory is full, evict entries based on a configurable policy (LRU, LFU, etc.).
7. **Atomic operations** — Support for atomic increment/decrement and compare-and-swap (CAS).
8. **Namespace/prefix support** — Logical grouping of keys to avoid collisions across services.

### Non-Functional Requirements

| Property | Target |
|---|---|
| **Latency** | p99 < 1 ms for reads; p99 < 5 ms for writes |
| **Throughput** | 1M+ QPS per cluster |
| **Availability** | 99.99% (< 52 min downtime/year) |
| **Consistency** | Eventual consistency acceptable; strong consistency optional per use-case |
| **Scalability** | Horizontally scalable; add nodes without downtime |
| **Durability** | Optional persistence (configurable); primarily in-memory |
| **Fault Tolerance** | Survive single-node failures without data loss (with replication) |
| **Memory Efficiency** | Compact serialization; minimal overhead per key |

---

## 2. Capacity Estimation

### Assumptions

- **Daily Active Users (DAU):** 100 million
- **Average reads per user per day:** 50
- **Average writes per user per day:** 10
- **Average key-value size:** 1 KB
- **Cache hit ratio target:** 95%
- **Data retention (TTL):** 24 hours average

### QPS Calculation

```
Total reads/day  = 100M × 50  = 5,000,000,000 (5B)
Total writes/day = 100M × 10  = 1,000,000,000 (1B)

Read QPS  = 5B / 86,400 ≈ 57,870 QPS  → peak ~3× = ~175,000 QPS
Write QPS = 1B / 86,400 ≈ 11,574 QPS  → peak ~3× = ~35,000 QPS
```

### Memory Estimation

```
Active working set = 100M users × 10 hot keys × 1 KB = 1 TB

With 20% overhead (metadata, pointers, hash table):
  Total memory needed ≈ 1.2 TB

With replication factor 2:
  Total cluster memory ≈ 2.4 TB

Node sizing (128 GB RAM per node):
  Nodes needed ≈ 2.4 TB / 128 GB ≈ 19 nodes → round up to 20 nodes
```

### Latency Targets

| Operation | p50 | p99 | p999 |
|---|---|---|---|
| GET (cache hit) | 0.1 ms | 1 ms | 5 ms |
| SET | 0.2 ms | 2 ms | 10 ms |
| DELETE | 0.1 ms | 1 ms | 5 ms |
| Network RTT (same DC) | ~0.1 ms | ~0.5 ms | ~2 ms |

### Bandwidth Estimation

```
Read bandwidth  = 175,000 QPS × 1 KB = 175 MB/s
Write bandwidth = 35,000 QPS  × 1 KB = 35 MB/s
Total bandwidth ≈ 210 MB/s → well within 10 Gbps NIC capacity
```

---

## 3. Cache Fundamentals

### Cache Hit vs. Cache Miss

```
Client Request
      │
      ▼
 ┌─────────┐    HIT     ┌──────────────┐
 │  Cache  │──────────▶ │ Return Value │
 └─────────┘            └──────────────┘
      │ MISS
      ▼
 ┌─────────┐            ┌──────────────┐
 │   DB /  │──────────▶ │ Populate     │
 │ Origin  │            │ Cache + Ret. │
 └─────────┘            └──────────────┘
```

- **Cache Hit:** Key found in cache → return immediately (fast path, ~0.1 ms)
- **Cache Miss:** Key not in cache → fetch from origin, optionally populate cache
- **Hit Ratio:** `hits / (hits + misses)` — target > 90% for effective caching
- **Cold Start:** New cache with 0% hit ratio; warm-up strategies needed

### Caching Patterns

#### 1. Cache-Aside (Lazy Loading) ⭐ Most Common

```
Application Logic:
  1. Check cache for key
  2. If MISS → query database
  3. Write result to cache with TTL
  4. Return result

Pseudocode:
  value = cache.get(key)
  if value is None:
      value = db.query(key)
      cache.set(key, value, ttl=3600)
  return value
```

**Pros:**
- Cache only contains data that is actually requested
- Cache failures don't break the application (graceful degradation)
- Works well with read-heavy workloads

**Cons:**
- First request always misses (cold start penalty)
- Data can become stale between DB update and TTL expiry
- Risk of cache stampede on popular keys

**When to use:** Read-heavy workloads, data that can tolerate slight staleness (user profiles, product catalogs, session data)

---

#### 2. Read-Through

```
Application Logic:
  1. Always read from cache
  2. Cache automatically fetches from DB on miss
  3. Cache populates itself transparently

Application → Cache → (on miss) → DB → Cache → Application
```

**Pros:**
- Application code is simpler (no cache-miss handling)
- Cache always has fresh data after first access
- Consistent data access pattern

**Cons:**
- Cache library must know how to talk to the database
- First request still has miss penalty
- Less flexible than cache-aside

**When to use:** When you want to abstract cache logic from application code; ORM-level caching

---

#### 3. Write-Through

```
Application Logic:
  1. Write to cache AND database synchronously
  2. Both writes must succeed (or rollback)

Application → Cache (write) → DB (write) → Acknowledge

Pseudocode:
  cache.set(key, value)
  db.write(key, value)
  return success
```

**Pros:**
- Cache is always consistent with the database
- No stale reads after writes
- Good for read-after-write consistency

**Cons:**
- Higher write latency (two writes per operation)
- Cache may fill with data that is never read (write amplification)
- Not suitable for write-heavy workloads

**When to use:** Financial data, inventory counts, any data requiring strong read-after-write consistency

---

#### 4. Write-Behind (Write-Back)

```
Application Logic:
  1. Write to cache immediately (fast acknowledgment)
  2. Asynchronously flush to database in batches

Application → Cache (write, immediate ACK)
                    │
                    └──(async, batched)──▶ DB

Pseudocode:
  cache.set(key, value)          # immediate
  queue.enqueue(write_job)       # async
  return success                 # fast response
```

**Pros:**
- Very low write latency (only cache write is synchronous)
- Batching reduces DB load
- Absorbs write spikes

**Cons:**
- Risk of data loss if cache node fails before flush
- Complex implementation (dirty tracking, flush scheduling)
- Potential for inconsistency between cache and DB

**When to use:** High-throughput write scenarios where some data loss is acceptable (analytics counters, game scores, IoT telemetry)

---

#### Pattern Comparison Summary

| Pattern | Read Latency | Write Latency | Consistency | Complexity | Best For |
|---|---|---|---|---|---|
| Cache-Aside | Low (hit) / High (miss) | Low | Eventual | Low | Read-heavy, general use |
| Read-Through | Low (hit) / High (miss) | Low | Eventual | Medium | Simplified app code |
| Write-Through | Low | High | Strong | Medium | Consistency-critical |
| Write-Behind | Low | Very Low | Eventual | High | Write-heavy, throughput |

---

## 4. Eviction Policies

When the cache reaches its memory limit, it must evict entries to make room for new ones.

### LRU — Least Recently Used ⭐ Most Common

**Concept:** Evict the entry that was accessed least recently.

**Implementation:**
```
Data Structure: HashMap + Doubly Linked List

HashMap: key → node pointer (O(1) lookup)
Doubly Linked List: ordered by recency (head = most recent, tail = least recent)

GET(key):
  1. Look up node in HashMap → O(1)
  2. Move node to head of list → O(1)
  3. Return value

SET(key, value):
  1. If key exists: update value, move to head
  2. If cache full: remove tail node, delete from HashMap
  3. Insert new node at head, add to HashMap

Space: O(n) for n entries
Time: O(1) for all operations
```

**Visual:**
```
Most Recent ←──────────────────────────────→ Least Recent
[key5] ↔ [key2] ↔ [key8] ↔ [key1] ↔ [key3]
                                              ↑ evict this
```

**Pros:** Simple, intuitive, works well for temporal locality  
**Cons:** Doesn't account for frequency; a one-time scan can evict hot data  
**When to use:** General-purpose caching, session stores, web page caches

---

### LFU — Least Frequently Used

**Concept:** Evict the entry that has been accessed the fewest times.

**Implementation:**
```
Data Structures:
  - HashMap<key, (value, freq)>
  - HashMap<freq, LinkedHashSet<key>>  (frequency buckets)
  - minFreq: integer tracking current minimum frequency

GET(key):
  1. Look up key → get (value, freq)
  2. Move key from freq bucket to freq+1 bucket
  3. Update minFreq if needed
  4. Return value

SET(key, value):
  1. If cache full: evict from minFreq bucket (any key in that set)
  2. Insert key with freq=1
  3. Set minFreq = 1

Time: O(1) amortized for all operations
```

**Pros:** Better for skewed access patterns; protects truly hot data  
**Cons:** New items are vulnerable to early eviction; frequency counts can become stale (historical bias)  
**When to use:** Content delivery (popular articles/videos), recommendation caches, DNS caches

---

### FIFO — First In, First Out

**Concept:** Evict the entry that was inserted first, regardless of access pattern.

**Implementation:**
```
Data Structure: Queue (circular buffer or linked list) + HashMap

SET: enqueue new entry
GET: no reordering
EVICT: dequeue oldest entry
```

**Pros:** Simple, predictable, low overhead  
**Cons:** Ignores access patterns entirely; poor hit ratio for most workloads  
**When to use:** Simple rate limiting, request deduplication, when insertion order matters

---

### TTL-Based Expiration

**Concept:** Each entry has a time-to-live; expired entries are evicted.

**Implementation Strategies:**

1. **Lazy Expiration:** Check TTL only on access; expired entries linger until accessed
   ```
   GET(key):
     if current_time > entry.expiry_time:
       delete(key)
       return null
     return entry.value
   ```

2. **Active Expiration:** Background thread periodically scans and removes expired keys
   ```
   // Redis approach: sample 20 random keys every 100ms
   // If >25% are expired, repeat immediately
   background_thread:
     while true:
       sample = random_sample(keys, n=20)
       for key in sample:
         if expired(key): delete(key)
       sleep(100ms)
   ```

3. **Expiry Heap:** Min-heap ordered by expiry time for precise expiration
   ```
   Min-Heap: [(expiry_time, key), ...]
   Background thread: pop entries where expiry_time <= now
   ```

**When to use:** Session tokens, authentication tokens, rate limit counters, any time-sensitive data

---

### Eviction Policy Comparison

| Policy | Hit Ratio | Overhead | Predictability | Best For |
|---|---|---|---|---|
| LRU | High (temporal) | Low | Medium | General purpose |
| LFU | High (frequency) | Medium | Low (new items) | Skewed access |
| FIFO | Low | Very Low | High | Simple use cases |
| TTL | N/A (time-based) | Low | High | Time-sensitive data |
| Random | Medium | Very Low | Low | Approximation |
| LRU-K | Very High | High | Medium | Advanced use cases |

> **Redis Default:** `allkeys-lru` or `volatile-lru` (LRU among keys with TTL set)

---

## 5. API Design

### Core API

```python
class DistributedCache:

    def get(self, key: str) -> Optional[bytes]:
        """
        Retrieve the value for a key.
        
        Args:
            key: Cache key (max 512 bytes recommended)
        
        Returns:
            Value as bytes, or None if key doesn't exist or is expired
        
        Raises:
            CacheConnectionError: If unable to reach cache cluster
        
        Time Complexity: O(1)
        Example:
            value = cache.get("user:123:profile")
        """

    def set(self, key: str, value: bytes, ttl: Optional[int] = None) -> bool:
        """
        Store a key-value pair.
        
        Args:
            key:   Cache key
            value: Value to store (serialized bytes)
            ttl:   Time-to-live in seconds (None = no expiry)
        
        Returns:
            True if successfully stored
        
        Time Complexity: O(1)
        Example:
            cache.set("user:123:profile", serialize(user), ttl=3600)
        """

    def delete(self, key: str) -> bool:
        """
        Remove a key from the cache.
        
        Returns:
            True if key existed and was deleted, False if key not found
        
        Time Complexity: O(1)
        """

    def exists(self, key: str) -> bool:
        """
        Check if a key exists and has not expired.
        
        Returns:
            True if key exists and is valid
        
        Time Complexity: O(1)
        """

    def expire(self, key: str, ttl: int) -> bool:
        """
        Set or update the TTL on an existing key.
        
        Returns:
            True if TTL was set, False if key doesn't exist
        """

    def ttl(self, key: str) -> int:
        """
        Get remaining TTL for a key.
        
        Returns:
            Remaining seconds, -1 if no TTL, -2 if key doesn't exist
        """

    def mget(self, keys: List[str]) -> List[Optional[bytes]]:
        """
        Batch get multiple keys in a single round trip.
        
        Returns:
            List of values in same order as keys (None for missing keys)
        
        Time Complexity: O(n) where n = number of keys
        Example:
            values = cache.mget(["user:1", "user:2", "user:3"])
        """

    def mset(self, mapping: Dict[str, bytes], ttl: Optional[int] = None) -> bool:
        """
        Batch set multiple key-value pairs atomically.
        
        Time Complexity: O(n)
        """

    def incr(self, key: str, delta: int = 1) -> int:
        """
        Atomically increment an integer value.
        
        Returns:
            New value after increment
        
        Use case: Rate limiting, counters, sequence generation
        """

    def cas(self, key: str, expected: bytes, new_value: bytes) -> bool:
        """
        Compare-and-swap: update only if current value matches expected.
        
        Returns:
            True if swap succeeded, False if value changed (retry needed)
        
        Use case: Optimistic locking, distributed coordination
        """
```

### Key Design Best Practices

```
Key Naming Convention:
  {service}:{entity_type}:{entity_id}:{field}
  
Examples:
  user:profile:123           → user profile for ID 123
  product:details:SKU-456    → product details
  session:auth:token-abc     → session token
  rate_limit:api:user:123    → rate limit counter
  
Key Constraints:
  - Max key length: 512 bytes (Redis limit)
  - Avoid spaces and special characters
  - Use colons as namespace separators
  - Keep keys short to reduce memory overhead
```

---

## 6. High-Level Architecture

### Single Node Cache

```
┌─────────────────────────────────────────┐
│              Single Cache Node          │
│                                         │
│  ┌─────────┐    ┌──────────────────┐   │
│  │  API    │    │   Hash Table     │   │
│  │ Server  │───▶│  key → value     │   │
│  └─────────┘    └──────────────────┘   │
│                         │               │
│                 ┌────────────────┐      │
│                 │  Eviction LRU  │      │
│                 │  Linked List   │      │
│                 └────────────────┘      │
│                                         │
│  Memory: 128 GB    CPU: 32 cores        │
└─────────────────────────────────────────┘

Limitations:
  - Single point of failure
  - Limited by single machine memory
  - No horizontal scalability
```

### Distributed Cache Cluster Architecture

```
                        ┌─────────────────┐
                        │   Load Balancer │
                        │  (Client-side   │
                        │   or Proxy)     │
                        └────────┬────────┘
                                 │
              ┌──────────────────┼──────────────────┐
              │                  │                  │
              ▼                  ▼                  ▼
   ┌──────────────────┐ ┌──────────────────┐ ┌──────────────────┐
   │   Shard 1        │ │   Shard 2        │ │   Shard 3        │
   │                  │ │                  │ │                  │
   │ ┌──────────────┐ │ │ ┌──────────────┐ │ │ ┌──────────────┐ │
   │ │   Primary    │ │ │ │   Primary    │ │ │ │   Primary    │ │
   │ │  Node 1      │ │ │ │  Node 3      │ │ │ │  Node 5      │ │
   │ │  128 GB RAM  │ │ │ │  128 GB RAM  │ │ │ │  128 GB RAM  │ │
   │ └──────┬───────┘ │ │ └──────┬───────┘ │ │ └──────┬───────┘ │
   │        │ replicate│ │        │ replicate│ │        │ replicate│
   │ ┌──────▼───────┐ │ │ ┌──────▼───────┐ │ │ ┌──────▼───────┐ │
   │ │   Replica    │ │ │ │   Replica    │ │ │ │   Replica    │ │
   │ │  Node 2      │ │ │ │  Node 4      │ │ │ │  Node 6      │ │
   │ │  128 GB RAM  │ │ │ │  128 GB RAM  │ │ │ │  128 GB RAM  │ │
   │ └──────────────┘ │ │ └──────────────┘ │ │ └──────────────┘ │
   └──────────────────┘ └──────────────────┘ └──────────────────┘
          Keys 0-33%           Keys 34-66%         Keys 67-100%
          (hash range)         (hash range)         (hash range)

   ┌─────────────────────────────────────────────────────────────┐
   │                    Cluster Manager                          │
   │  - Node health monitoring (heartbeat every 1s)              │
   │  - Shard rebalancing on node add/remove                     │
   │  - Leader election (Raft/ZooKeeper)                         │
   │  - Cluster topology metadata (stored in ZooKeeper/etcd)     │
   └─────────────────────────────────────────────────────────────┘
```

### Client Architecture

```
Application Server
┌─────────────────────────────────────────────────────┐
│                                                     │
│  ┌─────────────────────────────────────────────┐   │
│  │              Cache Client Library            │   │
│  │                                             │   │
│  │  ┌──────────────┐  ┌─────────────────────┐ │   │
│  │  │ Consistent   │  │  Connection Pool    │ │   │
│  │  │ Hash Ring    │  │  (per shard node)   │ │   │
│  │  └──────────────┘  └─────────────────────┘ │   │
│  │                                             │   │
│  │  ┌──────────────┐  ┌─────────────────────┐ │   │
│  │  │ Retry Logic  │  │  Circuit Breaker    │ │   │
│  │  │ (exp backoff)│  │  (fail fast)        │ │   │
│  │  └──────────────┘  └─────────────────────┘ │   │
│  └─────────────────────────────────────────────┘   │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## 7. Data Distribution

### Why NOT Simple Modulo Hashing

```
Simple Modulo: node = hash(key) % N

Problem: Adding/removing a node changes N, invalidating almost all keys

Example with 3 nodes → 4 nodes:
  key "user:123" → hash = 456789
  
  3 nodes: 456789 % 3 = 0  → Node 0
  4 nodes: 456789 % 4 = 1  → Node 1  ← DIFFERENT NODE!

Impact: ~(N-1)/N of all keys must be remapped
  3→4 nodes: 75% of keys remapped → massive cache miss storm
  99→100 nodes: 99% of keys remapped
```

### Consistent Hashing

**Core Concept:** Map both nodes and keys onto a circular hash ring (0 to 2³²-1). A key is assigned to the first node clockwise from its position on the ring.

```
Hash Ring (0 to 2^32 - 1):

                    0
                    │
          ┌─────────┴─────────┐
          │                   │
    2^30 ─┤    Node A         ├─ 2^32/4
          │   (at pos 100)    │
          │                   │
    2^31 ─┤                   ├─ 2^32/2
          │    Node B         │
          │   (at pos 200)    │
          │                   │
    3×2^30┤                   ├─ 3×2^32/4
          │    Node C         │
          │   (at pos 300)    │
          └─────────┬─────────┘
                    │
                  2^32-1

Key "user:123" hashes to position 150 → assigned to Node B (next clockwise)
Key "user:456" hashes to position 250 → assigned to Node C
Key "user:789" hashes to position 350 → assigned to Node A (wraps around)
```

**Adding a Node:**
```
Before: A → B → C (ring)
Add Node D at position 175:

Keys between 150 and 175 that were on Node B → now on Node D
Only ~1/N of keys are remapped (not all of them!)

Before D: keys 101-200 → Node B
After D:  keys 101-175 → Node D
          keys 176-200 → Node B (unchanged)
```

**Removing a Node:**
```
Remove Node B:
  Keys that were on B → reassigned to Node C (next clockwise)
  Only B's keys are affected; A's and C's keys are untouched
```

### Virtual Nodes (VNodes)

**Problem with basic consistent hashing:** Non-uniform distribution — nodes may get very different amounts of data.

```
Without VNodes (3 nodes):
  Node A: handles 15% of keyspace
  Node B: handles 55% of keyspace  ← overloaded!
  Node C: handles 30% of keyspace

With VNodes (150 virtual nodes per physical node):
  Each physical node has 150 positions on the ring
  Distribution approaches uniform: ~33% each
```

**Implementation:**
```python
class ConsistentHashRing:
    def __init__(self, nodes: List[str], vnodes_per_node: int = 150):
        self.ring = SortedDict()  # position → node_id
        self.vnodes_per_node = vnodes_per_node
        
        for node in nodes:
            self.add_node(node)
    
    def add_node(self, node: str):
        for i in range(self.vnodes_per_node):
            vnode_key = f"{node}:vnode:{i}"
            position = hash(vnode_key) % (2**32)
            self.ring[position] = node
    
    def remove_node(self, node: str):
        for i in range(self.vnodes_per_node):
            vnode_key = f"{node}:vnode:{i}"
            position = hash(vnode_key) % (2**32)
            del self.ring[position]
    
    def get_node(self, key: str) -> str:
        if not self.ring:
            raise Exception("No nodes in ring")
        
        position = hash(key) % (2**32)
        
        # Find first node clockwise from position
        idx = self.ring.bisect_right(position)
        if idx == len(self.ring):
            idx = 0  # wrap around
        
        return self.ring.peekitem(idx)[1]
```

### Handling Node Addition/Removal

**Node Addition (Scale Out):**
```
1. Add new node to ring with virtual nodes
2. New node announces itself to cluster manager
3. Cluster manager identifies keys that should migrate to new node
4. Data migration: source nodes stream relevant keys to new node
5. Once migration complete, new node starts serving traffic
6. Old nodes delete migrated keys (or let TTL expire them)

Key insight: Only keys in the new node's hash range need to migrate
Migration impact: ~1/N of total data (where N = new cluster size)
```

**Node Removal (Scale In or Failure):**
```
Planned removal:
1. Mark node as draining (stop accepting new writes)
2. Migrate keys to successor node on ring
3. Remove node from ring
4. Update cluster topology

Unplanned failure:
1. Health check detects node is down (after 3 missed heartbeats)
2. Replica is promoted to primary (if replication enabled)
3. Ring is updated to route traffic to replica/successor
4. Alert fired for investigation
```

---

## 8. Replication & Fault Tolerance

### Master-Replica Setup

```
                    ┌─────────────────────┐
                    │    Primary Node     │
                    │                     │
  Writes ──────────▶│  ┌───────────────┐  │
  Reads  ──────────▶│  │  In-Memory    │  │
                    │  │  Hash Table   │  │
                    │  └───────────────┘  │
                    │         │           │
                    │  Replication Log    │
                    └─────────┬───────────┘
                              │
              ┌───────────────┼───────────────┐
              │               │               │
              ▼               ▼               ▼
   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
   │  Replica 1   │  │  Replica 2   │  │  Replica 3   │
   │              │  │              │  │              │
   │ Reads only   │  │ Reads only   │  │ Reads only   │
   │ (async sync) │  │ (async sync) │  │ (async sync) │
   └──────────────┘  └──────────────┘  └──────────────┘
```

**Replication Modes:**

| Mode | Consistency | Latency | Data Loss Risk |
|---|---|---|---|
| **Synchronous** | Strong | High (wait for all replicas) | None |
| **Asynchronous** | Eventual | Low (don't wait) | Possible (replication lag) |
| **Semi-sync** | Near-strong | Medium (wait for 1 replica) | Minimal |

**Redis Replication:**
```
1. Replica connects to primary
2. Primary sends RDB snapshot (full sync)
3. Replica loads snapshot
4. Primary streams replication buffer (incremental sync)
5. Ongoing: primary sends write commands to replicas in real-time

Replication lag: typically < 10ms in same datacenter
```

### Handling Node Failures

**Failure Detection:**
```
Heartbeat Protocol:
  - Each node sends heartbeat every 1 second
  - After 3 missed heartbeats (3s), node marked as suspect
  - After 5 missed heartbeats (5s), node marked as failed
  - Gossip protocol propagates failure info to all nodes

Redis Sentinel:
  - Dedicated sentinel processes monitor primary nodes
  - Quorum-based failure detection (majority must agree)
  - Automatic failover: promote replica to primary
  - Notify clients of new primary address
```

**Automatic Failover:**
```
Timeline of a node failure:

T+0s:   Primary node crashes
T+3s:   Sentinels detect missed heartbeats, mark as suspect
T+5s:   Quorum of sentinels agree node is down
T+6s:   Leader sentinel elected (Raft-based)
T+7s:   Most up-to-date replica selected for promotion
T+8s:   Replica promoted to primary (REPLICAOF NO ONE)
T+9s:   Other replicas reconfigured to follow new primary
T+10s:  Clients notified of new primary address
T+10s+: Normal operation resumes

Total downtime: ~10 seconds (configurable)
```

**Split-Brain Prevention:**
```
Problem: Network partition causes two nodes to both think they're primary

Solution: Quorum-based writes
  - Write requires acknowledgment from majority of nodes
  - Minority partition cannot accept writes
  - Prevents two primaries from diverging

Redis Cluster: uses epoch numbers to detect stale primaries
```

### Data Persistence

#### RDB (Redis Database) — Snapshot-based

```
How it works:
  1. At configured intervals (e.g., every 5 min if 100+ writes)
  2. Redis forks a child process
  3. Child writes entire dataset to disk as binary snapshot
  4. Atomic rename: new file replaces old file

Configuration:
  save 900 1      # save if 1 write in 900 seconds
  save 300 10     # save if 10 writes in 300 seconds
  save 60 10000   # save if 10000 writes in 60 seconds

File: dump.rdb

Pros:
  + Compact single-file backup
  + Fast restart (load snapshot vs replay log)
  + Minimal performance impact (child process does the work)
  + Good for disaster recovery

Cons:
  - Data loss between snapshots (up to 5 min of writes)
  - Fork can cause latency spike for large datasets
  - Not suitable for zero-data-loss requirements
```

#### AOF (Append-Only File) — Log-based

```
How it works:
  1. Every write command is appended to AOF log file
  2. On restart: replay all commands to reconstruct state
  3. AOF rewrite: periodically compact log (remove redundant ops)

Fsync policies:
  appendfsync always    # fsync after every write (safest, slowest)
  appendfsync everysec  # fsync every second (good balance) ← recommended
  appendfsync no        # let OS decide (fastest, least safe)

File: appendonly.aof

Pros:
  + At most 1 second of data loss (with everysec)
  + Human-readable log (can manually fix corruption)
  + Append-only = no seek = fast writes

Cons:
  - Larger file size than RDB
  - Slower restart (must replay entire log)
  - AOF rewrite can cause brief latency spike

AOF Rewrite Example:
  Log: SET x 1, SET x 2, SET x 3, INCR x, INCR x
  After rewrite: SET x 5  (only final state matters)
```

#### RDB + AOF (Hybrid — Recommended for Production)

```
Redis 4.0+ supports hybrid persistence:
  - AOF file starts with RDB snapshot (fast load)
  - Followed by incremental AOF commands since snapshot
  
Best of both worlds:
  - Fast restart (RDB portion)
  - Minimal data loss (AOF portion)
  - Smaller file than pure AOF
```

#### Persistence Comparison

| Feature | RDB | AOF | Hybrid |
|---|---|---|---|
| Data loss | Up to snapshot interval | Up to 1 second | Up to 1 second |
| Restart speed | Fast | Slow | Fast |
| File size | Small | Large | Medium |
| Performance impact | Low (periodic) | Low (everysec) | Low |
| Use case | Backup/DR | Durability | Production |

---

## 9. Cache Invalidation Strategies

### TTL-Based Invalidation

```
Every key has an expiry time:
  cache.set("user:123", data, ttl=3600)  # expires in 1 hour

Choosing TTL values:
  - Session data:        15-30 minutes
  - User profiles:       1-24 hours
  - Product catalog:     1-6 hours
  - Static content:      24-72 hours
  - Rate limit counters: 1-60 seconds
  - Auth tokens:         Match token expiry

Sliding TTL (reset on access):
  GET(key):
    value = cache.get(key)
    if value:
      cache.expire(key, ttl=3600)  # reset TTL on access
    return value
```

### Event-Driven Invalidation

```
Pattern: When data changes in DB, publish invalidation event

Architecture:
  DB Write → Message Queue → Cache Invalidation Service → Delete Cache Key

Implementation:
  # On database write:
  db.update("users", id=123, data=new_data)
  event_bus.publish("cache.invalidate", key="user:123")
  
  # Cache invalidation consumer:
  @subscribe("cache.invalidate")
  def handle_invalidation(event):
      cache.delete(event.key)

Pros:
  + Immediate invalidation (no stale data window)
  + Precise (only invalidate what changed)

Cons:
  - Complex infrastructure (message queue required)
  - Risk of missed events (consumer downtime)
  - Ordering issues (invalidation before write completes)

Mitigation:
  - At-least-once delivery with idempotent consumers
  - Version numbers on cache entries
  - Fallback TTL as safety net
```

### Cache Stampede / Thundering Herd Problem

**Problem:**
```
Scenario:
  1. Popular key "trending:posts" expires at T=0
  2. 10,000 concurrent requests arrive at T=0
  3. All 10,000 see cache miss
  4. All 10,000 query the database simultaneously
  5. Database is overwhelmed → cascading failure

Timeline:
  T=0: Key expires
  T=0: 10,000 requests → 10,000 DB queries
  T=1: DB CPU 100%, response time 10s
  T=2: Timeouts, errors, cascading failures
```

**Solutions:**

#### 1. Mutex/Lock (Cache Lock)
```python
def get_with_lock(key: str) -> Any:
    value = cache.get(key)
    if value is not None:
        return value
    
    lock_key = f"lock:{key}"
    lock_acquired = cache.set(lock_key, "1", ttl=10, nx=True)  # NX = only if not exists
    
    if lock_acquired:
        try:
            value = db.query(key)
            cache.set(key, value, ttl=3600)
            return value
        finally:
            cache.delete(lock_key)
    else:
        # Another process is fetching; wait and retry
        time.sleep(0.1)
        return get_with_lock(key)  # retry
```

#### 2. Probabilistic Early Expiration (PER)
```python
import math, random

def get_with_per(key: str, beta: float = 1.0) -> Any:
    """
    Proactively refresh cache before expiry using probabilistic early expiration.
    Higher beta = more aggressive early refresh.
    """
    entry = cache.get_with_metadata(key)  # returns (value, ttl_remaining, compute_time)
    
    if entry is None:
        return fetch_and_cache(key)
    
    value, ttl_remaining, delta = entry
    
    # Probability of early refresh increases as TTL decreases
    # Formula: -delta * beta * ln(random()) > ttl_remaining
    if -delta * beta * math.log(random.random()) > ttl_remaining:
        # Proactively refresh (only this request does it)
        return fetch_and_cache(key)
    
    return value
```

#### 3. Stale-While-Revalidate
```python
def get_stale_while_revalidate(key: str) -> Any:
    """
    Return stale data immediately while refreshing in background.
    """
    value = cache.get(key)
    
    if value is None:
        # True miss: must fetch synchronously
        return fetch_and_cache(key)
    
    # Check if approaching expiry (within 10% of TTL)
    ttl_remaining = cache.ttl(key)
    original_ttl = 3600
    
    if ttl_remaining < original_ttl * 0.1:
        # Extend TTL to serve stale data while refreshing
        cache.expire(key, ttl=60)  # give 60s grace period
        
        # Refresh in background
        background_thread.submit(fetch_and_cache, key)
    
    return value  # return immediately (possibly stale)
```

#### 4. Request Coalescing
```python
class RequestCoalescer:
    """
    Collapse multiple concurrent requests for the same key into one DB query.
    """
    def __init__(self):
        self.in_flight: Dict[str, Future] = {}
        self.lock = threading.Lock()
    
    def get(self, key: str) -> Any:
        value = cache.get(key)
        if value is not None:
            return value
        
        with self.lock:
            if key in self.in_flight:
                # Another request is already fetching; wait for it
                future = self.in_flight[key]
            else:
                # This request will fetch for everyone
                future = Future()
                self.in_flight[key] = future
                threading.Thread(target=self._fetch, args=(key, future)).start()
        
        return future.result()  # all waiters get the same result
    
    def _fetch(self, key: str, future: Future):
        try:
            value = db.query(key)
            cache.set(key, value, ttl=3600)
            future.set_result(value)
        finally:
            del self.in_flight[key]
```

---

## 10. Common Cache Problems & Solutions

### Problem 1: Cache Penetration (Non-Existent Keys)

**Description:** Attackers or bugs repeatedly query keys that don't exist in cache OR database. Every request bypasses cache and hits the database.

```
Attack Pattern:
  for i in range(1_000_000):
      cache.get(f"user:{random_nonexistent_id}")
      # Cache miss every time → DB query every time → DB overload
```

**Solutions:**

#### Cache Null Values
```python
def get_user(user_id: str) -> Optional[User]:
    cached = cache.get(f"user:{user_id}")
    
    if cached == "NULL_SENTINEL":
        return None  # We know this doesn't exist
    
    if cached is not None:
        return deserialize(cached)
    
    user = db.query_user(user_id)
    
    if user is None:
        # Cache the non-existence with short TTL
        cache.set(f"user:{user_id}", "NULL_SENTINEL", ttl=300)  # 5 min
        return None
    
    cache.set(f"user:{user_id}", serialize(user), ttl=3600)
    return user
```

#### Bloom Filter
```python
class BloomFilterCache:
    """
    Use a Bloom filter to quickly reject queries for non-existent keys.
    False positives possible (may still query DB), but no false negatives.
    """
    def __init__(self):
        self.bloom = BloomFilter(capacity=10_000_000, error_rate=0.001)
        # Pre-populate with all existing user IDs
        for user_id in db.get_all_user_ids():
            self.bloom.add(user_id)
    
    def get_user(self, user_id: str) -> Optional[User]:
        if user_id not in self.bloom:
            return None  # Definitely doesn't exist (no false negatives)
        
        # May exist; check cache then DB
        return get_from_cache_or_db(user_id)
```

**Bloom Filter Properties:**
```
Space: ~10 bits per element for 1% false positive rate
       10M users × 10 bits = 12.5 MB (very compact!)

False positive rate: ~1% (1% of non-existent queries still hit DB)
False negative rate: 0% (never says "doesn't exist" when it does)

Update: Add new users to bloom filter on creation
        Rebuild periodically to remove deleted users
```

---

### Problem 2: Cache Breakdown (Hot Key Expiry)

**Description:** A single extremely popular key expires, causing a massive spike of requests to hit the database simultaneously.

```
Example: "super_bowl_live_score" key expires during peak traffic
  - 500,000 concurrent users watching
  - All 500,000 see cache miss simultaneously
  - 500,000 DB queries in < 1 second
  - Database crashes
```

**Solutions:**

#### Never-Expire Hot Keys + Manual Invalidation
```python
HOT_KEYS = {"super_bowl_live_score", "homepage_featured", "trending_products"}

def set_with_hot_key_handling(key: str, value: Any, ttl: int):
    if key in HOT_KEYS:
        # Hot keys never expire automatically
        cache.set(key, value, ttl=None)
        # Application manually invalidates when data changes
    else:
        cache.set(key, value, ttl=ttl)
```

#### Mutex Lock (see Section 9)

#### Logical Expiry (Soft TTL)
```python
@dataclass
class CacheEntry:
    value: Any
    logical_expiry: float  # when data is "stale"
    hard_expiry: float     # when entry is actually deleted

def get_with_logical_expiry(key: str) -> Any:
    entry = cache.get(key)  # hard_expiry keeps it in cache
    
    if entry is None:
        return fetch_and_cache(key)
    
    if time.time() > entry.logical_expiry:
        # Data is stale but still in cache
        # Only one thread refreshes; others get stale data
        if try_acquire_refresh_lock(key):
            background_thread.submit(refresh_cache, key)
    
    return entry.value  # return immediately (possibly stale)
```

---

### Problem 3: Cache Avalanche (Mass Expiry)

**Description:** Many keys expire at the same time (e.g., after a cache restart or if all keys were set with the same TTL), causing a flood of DB requests.

```
Scenario 1: Cache server restarts
  - All keys lost simultaneously
  - Every request is a cache miss
  - Database overwhelmed

Scenario 2: Synchronized TTL
  - At startup: cache.set("key_*", value, ttl=3600) for 1M keys
  - 1 hour later: all 1M keys expire simultaneously
  - 1M DB queries in seconds
```

**Solutions:**

#### TTL Jitter (Randomization)
```python
import random

def set_with_jitter(key: str, value: Any, base_ttl: int, jitter_pct: float = 0.1):
    """
    Add random jitter to TTL to spread out expiration times.
    
    base_ttl=3600, jitter_pct=0.1 → TTL between 3240 and 3960 seconds
    """
    jitter = int(base_ttl * jitter_pct * random.uniform(-1, 1))
    actual_ttl = base_ttl + jitter
    cache.set(key, value, ttl=actual_ttl)

# Instead of all keys expiring at T+3600:
# Keys expire uniformly between T+3240 and T+3960
# DB load is spread over 12 minutes instead of 1 second
```

#### Circuit Breaker
```python
class CacheCircuitBreaker:
    """
    Prevent DB overload during cache avalanche by limiting concurrent DB queries.
    """
    def __init__(self, max_concurrent_db_queries: int = 100):
        self.semaphore = threading.Semaphore(max_concurrent_db_queries)
        self.state = "CLOSED"  # CLOSED, OPEN, HALF_OPEN
        self.failure_count = 0
        self.failure_threshold = 50
    
    def get(self, key: str) -> Any:
        value = cache.get(key)
        if value is not None:
            return value
        
        if self.state == "OPEN":
            # Circuit is open: return default/error instead of hitting DB
            return self.get_fallback(key)
        
        if not self.semaphore.acquire(blocking=False):
            # Too many concurrent DB queries; return stale/default
            return self.get_fallback(key)
        
        try:
            value = db.query(key)
            cache.set(key, value, ttl=3600)
            self.on_success()
            return value
        except Exception as e:
            self.on_failure()
            raise
        finally:
            self.semaphore.release()
```

#### Gradual Cache Warm-Up
```python
def warm_up_cache(keys: List[str], batch_size: int = 100, delay_ms: int = 10):
    """
    Pre-populate cache gradually to avoid thundering herd on startup.
    """
    for i in range(0, len(keys), batch_size):
        batch = keys[i:i + batch_size]
        
        for key in batch:
            value = db.query(key)
            cache.set(key, value, ttl=3600 + random.randint(-300, 300))
        
        time.sleep(delay_ms / 1000)  # throttle to protect DB
```

---

### Problem Summary

| Problem | Trigger | Impact | Primary Solution |
|---|---|---|---|
| **Cache Penetration** | Non-existent key queries | DB overload | Bloom filter + null caching |
| **Cache Breakdown** | Hot key expiry | DB spike | Mutex lock + logical expiry |
| **Cache Avalanche** | Mass key expiry | DB overload | TTL jitter + circuit breaker |

---

## 11. Trade-offs

### Memory vs. Disk

| Dimension | In-Memory (Redis) | Disk-Based (RocksDB) |
|---|---|---|
| **Latency** | ~0.1 ms | ~1-10 ms |
| **Capacity** | Limited by RAM (expensive) | Virtually unlimited (cheap) |
| **Throughput** | 1M+ QPS | 100K QPS |
| **Durability** | Optional (RDB/AOF) | Native |
| **Cost** | High ($$/GB) | Low ($/GB) |
| **Use case** | Hot data, sessions, real-time | Warm data, large datasets |

**Tiered Caching Strategy:**
```
L1: Local in-process cache (Caffeine/Guava) — ~1ms, ~1GB
    ↓ miss
L2: Distributed in-memory cache (Redis) — ~1ms, ~1TB
    ↓ miss
L3: Distributed disk cache (RocksDB/Cassandra) — ~10ms, ~100TB
    ↓ miss
L4: Database (PostgreSQL/MySQL) — ~10-100ms, unlimited
```

---

### Consistency vs. Performance

| Strategy | Consistency | Performance | Complexity |
|---|---|---|---|
| **Write-through** | Strong | Lower writes | Medium |
| **Write-behind** | Eventual | High | High |
| **Cache-aside + TTL** | Eventual | High | Low |
| **Read-through** | Eventual | High reads | Medium |
| **Synchronous replication** | Strong | Lower | High |
| **Async replication** | Eventual | High | Medium |

**CAP Theorem in Distributed Cache:**
```
During a network partition, choose:

CP (Consistency + Partition Tolerance):
  - Refuse writes if can't reach quorum
  - No stale reads
  - Example: ZooKeeper, etcd
  - Use when: Financial data, inventory

AP (Availability + Partition Tolerance):
  - Accept writes even during partition
  - May serve stale data
  - Example: Cassandra, DynamoDB
  - Use when: User sessions, recommendations, most caches
```

---

### Redis vs. Memcached Comparison

| Feature | Redis | Memcached |
|---|---|---|
| **Data Structures** | Strings, Lists, Sets, Sorted Sets, Hashes, Streams, HyperLogLog | Strings only |
| **Persistence** | RDB + AOF | None |
| **Replication** | Master-replica + Sentinel | None (client-side) |
| **Clustering** | Redis Cluster (built-in) | Client-side sharding |
| **Lua Scripting** | Yes (atomic scripts) | No |
| **Pub/Sub** | Yes | No |
| **Memory Efficiency** | Good | Better (simpler data model) |
| **Multi-threading** | Single-threaded (I/O multi-threaded in v6+) | Multi-threaded |
| **Max Value Size** | 512 MB | 1 MB |
| **Atomic Operations** | Rich (INCR, LPUSH, ZADD, etc.) | Basic (INCR) |
| **Geospatial** | Yes (GEOADD, GEODIST) | No |
| **Use Case** | Feature-rich caching, queues, leaderboards | Simple high-throughput caching |

**When to choose Redis:**
- Need data structures beyond key-value (sorted sets for leaderboards, lists for queues)
- Need persistence and replication
- Need pub/sub messaging
- Need Lua scripting for atomic operations
- Need geospatial queries

**When to choose Memcached:**
- Pure key-value caching with maximum simplicity
- Need multi-threaded performance for CPU-bound workloads
- Memory efficiency is critical (simpler internal data model)
- No need for persistence or replication

---

## 12. Interview Discussion Points

### System Design Questions to Expect

**Q1: How would you design a cache for a social media feed?**
```
Key considerations:
- User feed = list of post IDs (use Redis Sorted Set, score = timestamp)
- Cache-aside pattern: cache miss → fetch from DB → populate cache
- TTL: 15-30 minutes (feeds change frequently)
- Fanout on write vs. fanout on read:
  * Fanout on write: pre-compute feed for all followers on post creation
    → Fast reads, slow writes, storage-intensive for celebrities
  * Fanout on read: compute feed on request
    → Slow reads, fast writes, good for celebrities
  * Hybrid: fanout on write for regular users, fanout on read for celebrities (>1M followers)
```

**Q2: How do you handle cache consistency in a distributed system?**
```
Options (in order of consistency strength):
1. TTL-based: accept eventual consistency, tune TTL to business tolerance
2. Write-through: update cache and DB synchronously on every write
3. Event-driven invalidation: DB change → event → cache delete
4. Two-phase commit: atomic update of cache and DB (expensive, rarely used)

Recommendation: Event-driven invalidation + TTL as safety net
  - Immediate invalidation on known changes
  - TTL catches any missed events
  - Acceptable for most use cases
```

**Q3: How would you handle a hot key (celebrity problem)?**
```
Problem: Single key receives millions of QPS (e.g., Justin Bieber's profile)

Solutions:
1. Local caching: cache hot keys in application memory (L1 cache)
   - Each app server has its own copy
   - Reduces load on Redis cluster
   - Stale data risk: mitigate with short TTL (1-5 seconds)

2. Key replication: store hot key on multiple nodes
   cache.set("user:bieber:1", data)  # node 1
   cache.set("user:bieber:2", data)  # node 2
   cache.set("user:bieber:3", data)  # node 3
   # Read: randomly pick one of the replicas

3. Read replicas: route reads to replicas, writes to primary

4. CDN: for truly static hot data, push to CDN edge nodes
```

**Q4: How do you scale a cache cluster from 10 to 100 nodes?**
```
With consistent hashing:
1. Add nodes gradually (10 at a time) to avoid overwhelming DB
2. Each new node takes ~1/N of data from neighbors
3. Data migration: stream keys from source to destination
4. Monitor hit ratio during migration (expect temporary dip)
5. Use virtual nodes (150 per physical) for even distribution

Key metrics to watch:
- Cache hit ratio (should stay > 90%)
- DB query rate (should not spike)
- Memory utilization per node (should equalize)
- Replication lag (should stay < 100ms)
```

**Q5: Design a rate limiter using a distributed cache.**
```python
def is_rate_limited(user_id: str, limit: int = 100, window_sec: int = 60) -> bool:
    """
    Sliding window rate limiter using Redis.
    """
    key = f"rate_limit:{user_id}"
    now = time.time()
    window_start = now - window_sec
    
    pipe = redis.pipeline()
    # Remove old entries outside the window
    pipe.zremrangebyscore(key, 0, window_start)
    # Count requests in current window
    pipe.zcard(key)
    # Add current request
    pipe.zadd(key, {str(now): now})
    # Set key expiry
    pipe.expire(key, window_sec)
    
    results = pipe.execute()
    request_count = results[1]
    
    return request_count >= limit
```

**Q6: How do you monitor a distributed cache in production?**
```
Key Metrics:
  Cache Performance:
    - Hit ratio (target: > 90%)
    - Miss ratio
    - Eviction rate (high eviction = cache too small)
    - Key expiry rate

  Latency:
    - p50, p95, p99 GET/SET latency
    - Replication lag

  Resource Utilization:
    - Memory usage per node (alert at 80%)
    - CPU usage
    - Network I/O
    - Connection count

  Reliability:
    - Node availability
    - Failover events
    - Replication errors

Alerting Thresholds:
  - Hit ratio < 85% → investigate cache sizing or TTL
  - p99 latency > 10ms → investigate hot keys or network
  - Memory > 85% → scale out or adjust eviction policy
  - Replication lag > 1s → investigate network or primary load
```

### Key Trade-off Discussions

**Consistency vs. Availability:**
> "For most caching use cases, I'd choose availability over strong consistency. Cache is inherently a performance optimization, and serving slightly stale data is usually acceptable. I'd use TTL-based expiry as a safety net and event-driven invalidation for known data changes. For financial data or inventory, I'd use write-through with shorter TTLs."

**Memory vs. Cost:**
> "I'd use a tiered approach: hot data in Redis (expensive but fast), warm data in a disk-based store like RocksDB (cheap but slower), and cold data in the database. The 80/20 rule applies: 20% of data accounts for 80% of reads, so caching that 20% in memory gives most of the benefit at a fraction of the cost."

**Single vs. Multi-Region:**
> "For a global application, I'd deploy cache clusters in each region. Reads are served locally (low latency). Writes go to the primary region and replicate asynchronously to other regions. This means cross-region reads may be slightly stale, which is acceptable for most use cases. For strong consistency across regions, I'd use synchronous replication but accept higher write latency."

### Common Follow-up Questions

1. **"What happens if the cache is down?"**
   - Circuit breaker: fail open (serve from DB) or fail closed (return error)
   - Graceful degradation: serve stale data from local cache
   - Never let cache failure cascade to full outage

2. **"How do you handle large values (> 1MB)?"**
   - Compress values before storing (gzip, snappy)
   - Split large objects into chunks
   - Store large blobs in object storage (S3), cache only metadata/URL

3. **"How do you prevent cache from being a single point of failure?"**
   - Replication (primary + replicas)
   - Sentinel for automatic failover
   - Redis Cluster for distributed fault tolerance
   - Application-level fallback to database

4. **"How do you handle cache warming after a deployment?"**
   - Pre-warm cache before switching traffic (shadow traffic)
   - Gradual traffic shift (canary deployment)
   - Background job to pre-populate critical keys
   - Accept cold start with monitoring and auto-scaling

5. **"What's the difference between a cache and a database?"**
   - Cache: fast, volatile, limited capacity, best-effort durability
   - Database: slower, durable, unlimited capacity, ACID guarantees
   - Cache is a performance layer, not a source of truth
   - Never store data in cache that you can't reconstruct from the database

---

## Quick Reference Cheat Sheet

```
┌─────────────────────────────────────────────────────────────────┐
│                    DISTRIBUTED CACHE CHEAT SHEET                │
├─────────────────────────────────────────────────────────────────┤
│ PATTERNS:                                                       │
│   Cache-Aside    → App manages cache, lazy loading              │
│   Read-Through   → Cache fetches from DB on miss                │
│   Write-Through  → Write to cache + DB synchronously            │
│   Write-Behind   → Write to cache, async flush to DB            │
├─────────────────────────────────────────────────────────────────┤
│ EVICTION:                                                       │
│   LRU  → Evict least recently used (general purpose)           │
│   LFU  → Evict least frequently used (skewed access)           │
│   TTL  → Expire after time (time-sensitive data)               │
├─────────────────────────────────────────────────────────────────┤
│ DISTRIBUTION:                                                   │
│   Consistent Hashing → minimal remapping on node change         │
│   Virtual Nodes      → even distribution across nodes           │
│   Replication Factor → 2-3 replicas for fault tolerance         │
├─────────────────────────────────────────────────────────────────┤
│ PROBLEMS & SOLUTIONS:                                           │
│   Penetration  → Bloom filter + cache null values               │
│   Breakdown    → Mutex lock + logical expiry                    │
│   Avalanche    → TTL jitter + circuit breaker + warm-up         │
│   Stampede     → Mutex / PER / stale-while-revalidate           │
├─────────────────────────────────────────────────────────────────┤
│ REDIS PERSISTENCE:                                              │
│   RDB  → Periodic snapshots (fast restart, some data loss)      │
│   AOF  → Append-only log (slow restart, minimal data loss)      │
│   Both → Hybrid mode (recommended for production)               │
├─────────────────────────────────────────────────────────────────┤
│ KEY METRICS TO MONITOR:                                         │
│   Hit ratio > 90%    │  p99 latency < 1ms                       │
│   Memory < 80%       │  Replication lag < 100ms                 │
│   Eviction rate low  │  Connection count stable                 │
└─────────────────────────────────────────────────────────────────┘
```

---

*Document prepared for FAANG-level system design interviews.*  
*Topics covered: Requirements → Capacity → Fundamentals → Eviction → API → Architecture → Distribution → Replication → Invalidation → Problems → Trade-offs → Interview Q&A*