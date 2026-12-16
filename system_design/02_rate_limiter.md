# System Design: Rate Limiter

---

## 1. Requirements

### Functional Requirements

1. **Limit the number of requests** a client (user, IP, API key, or endpoint) can make within a defined time window.
2. **Return HTTP 429 Too Many Requests** when a client exceeds the allowed rate.
3. **Support multiple rate limiting rules** — per user, per IP, per endpoint, per API key, or combinations.
4. **Provide informative headers** in every response so clients know their current quota status.
5. **Allow configuration** of rate limits without code deployments (dynamic rule updates).
6. **Support different time granularities** — per second, per minute, per hour, per day.
7. **Whitelist/Blacklist support** — certain clients can be exempt or permanently blocked.

### Non-Functional Requirements

1. **Low Latency**: Rate limiting decisions must add < 1ms overhead to each request (P99).
2. **High Availability**: The rate limiter must not become a single point of failure; if it goes down, the system should fail open (allow traffic) or fail closed (block traffic) based on policy.
3. **Accuracy**: Minimal race conditions; counts should be as accurate as possible in a distributed environment.
4. **Scalability**: Must handle millions of requests per second across thousands of clients.
5. **Fault Tolerance**: Resilient to network partitions and node failures.
6. **Consistency**: Eventual consistency is acceptable; strong consistency is preferred for strict limits.
7. **Persistence**: Rate limit counters should survive short outages (use durable storage or replication).
8. **Observability**: Metrics, logs, and alerts for rate limit violations and system health.

---

## 2. Where to Place the Rate Limiter

### Client-Side
```text
[Client App] ──── self-imposed throttle ──── [Server]
```
- **How it works**: The client itself limits how many requests it sends (e.g., SDK-level throttling).
- **Pros**: Reduces unnecessary network traffic; good for SDKs and API clients.
- **Cons**: Completely unreliable for enforcement — clients can bypass it trivially. Never use alone for security.
- **Use case**: Polite clients, SDK-level backoff, not for enforcement.

### Server-Side (Application Layer)
```text
[Client] ──── [Load Balancer] ──── [App Server with Rate Limiter] ──── [DB]
```
- **How it works**: Rate limiting logic lives inside each application server instance.
- **Pros**: Full access to business context (user roles, subscription tier); easy to implement.
- **Cons**: In a multi-server setup, each server has its own counter — a user can hit N servers and exceed the limit N times. Requires a shared store (Redis) to fix this.
- **Use case**: Simple single-server deployments or when combined with a shared cache.

### API Gateway
```text
[Client] ──── [API Gateway (rate limiter here)] ──── [Microservices]
```
- **How it works**: A dedicated gateway (Kong, AWS API Gateway, Nginx, Envoy) enforces rate limits before requests reach backend services.
- **Pros**: Centralized enforcement; no changes to application code; supports multiple backends; handles auth + rate limiting together.
- **Cons**: Gateway becomes a critical path; vendor lock-in with managed solutions; less business-context awareness.
- **Use case**: Microservices architectures, public APIs, multi-tenant SaaS platforms.

### Middleware (Recommended for Most Systems)
```text
[Client] ──── [Load Balancer] ──── [Rate Limit Middleware] ──── [App Servers]
                                          │
                                     [Redis Cluster]
```
- **How it works**: A dedicated middleware layer (sidecar, reverse proxy, or shared library) handles rate limiting using a centralized store.
- **Pros**: Separation of concerns; shared state via Redis; language-agnostic; easy to update rules.
- **Cons**: Adds a network hop; Redis becomes a dependency.
- **Use case**: **Best choice for FAANG-scale systems.** Decouples rate limiting from business logic.

### Decision Matrix

| Placement       | Enforcement | Distributed Support | Latency | Complexity |
|-----------------|-------------|---------------------|---------|------------|
| Client-side     | ❌ None     | N/A                 | None    | Low        |
| Server-side     | ✅ Partial  | ❌ (without shared store) | Low | Medium  |
| API Gateway     | ✅ Strong   | ✅ Yes              | Low     | Low-Medium |
| Middleware      | ✅ Strong   | ✅ Yes              | Low     | Medium     |

---

## 3. Rate Limiting Algorithms

### 3.1 Token Bucket

#### How It Works
- A bucket holds tokens up to a maximum capacity `C`.
- Tokens are added at a fixed **refill rate** `r` tokens/second.
- Each incoming request consumes 1 token (or N tokens for weighted requests).
- If the bucket has tokens → request is **allowed** and a token is consumed.
- If the bucket is empty → request is **rejected** (HTTP 429).

```text
Bucket Capacity: 10 tokens
Refill Rate: 2 tokens/second

t=0s:  [●●●●●●●●●●] 10 tokens — 3 requests arrive → [●●●●●●●] 7 tokens
t=1s:  [●●●●●●●●●] 9 tokens (refilled 2) — 5 requests → [●●●●] 4 tokens
t=2s:  [●●●●●●] 6 tokens (refilled 2) — 10 requests → 6 allowed, 4 rejected
```

#### Pros
- Allows **bursting** up to bucket capacity — handles traffic spikes gracefully.
- Smooth average rate enforcement.
- Memory efficient — only stores token count and last refill timestamp per client.

#### Cons
- Two parameters to tune (capacity + refill rate) — can be tricky.
- Race conditions in distributed systems when updating token count.

#### Use Case
- APIs that want to allow short bursts (e.g., a user can send 10 requests instantly but averages 2/sec).
- AWS API Gateway, Stripe, and most major APIs use token bucket.

#### Redis Implementation
```lua
-- Token Bucket in Redis (Lua script for atomicity)
local key = KEYS[1]
local capacity = tonumber(ARGV[1])      -- max tokens
local refill_rate = tonumber(ARGV[2])   -- tokens per second
local now = tonumber(ARGV[3])           -- current timestamp (ms)
local requested = tonumber(ARGV[4])     -- tokens needed (usually 1)

local bucket = redis.call('HMGET', key, 'tokens', 'last_refill')
local tokens = tonumber(bucket[1]) or capacity
local last_refill = tonumber(bucket[2]) or now

-- Calculate tokens to add based on elapsed time
local elapsed = (now - last_refill) / 1000.0
local new_tokens = math.min(capacity, tokens + elapsed * refill_rate)

if new_tokens >= requested then
    -- Allow request
    redis.call('HMSET', key, 'tokens', new_tokens - requested, 'last_refill', now)
    redis.call('EXPIRE', key, math.ceil(capacity / refill_rate) + 1)
    return 1  -- allowed
else
    redis.call('HMSET', key, 'tokens', new_tokens, 'last_refill', now)
    redis.call('EXPIRE', key, math.ceil(capacity / refill_rate) + 1)
    return 0  -- rejected
end
```

---

### 3.2 Leaky Bucket

#### How It Works
- Requests enter a **queue (bucket)** of fixed size.
- Requests are processed (leak out) at a **constant rate** regardless of input rate.
- If the queue is full → new requests are **dropped**.
- Implemented as a FIFO queue with a fixed-rate processor.

```text
Incoming:  ████████████  (bursty)
Queue:     [req1][req2][req3][req4]  ← max size 4
Outgoing:  ■ ■ ■ ■  (steady rate, 1 req/sec)
```

#### Pros
- **Smooths out bursty traffic** — output is always at a constant rate.
- Protects downstream services from traffic spikes.
- Simple to understand conceptually.

#### Cons
- **No burst allowance** — even if the server is idle, requests are queued, not immediately processed.
- Old requests in the queue may become stale.
- Queue size and leak rate are two parameters to tune.

#### Use Case
- Network traffic shaping (QoS).
- Protecting downstream services that can only handle a fixed throughput (e.g., a payment processor).
- When output rate consistency matters more than latency.

#### Redis Implementation
```python
import redis
import time

def leaky_bucket_allow(r: redis.Redis, key: str, capacity: int, leak_rate: float) -> bool:
    """
    leak_rate: requests per second that leak out
    capacity: max queue size
    """
    pipe = r.pipeline()
    now = time.time()

    # Get current queue size and last leak time
    pipe.hgetall(key)
    result = pipe.execute()[0]

    queue_size = float(result.get(b'queue_size', 0))
    last_leak = float(result.get(b'last_leak', now))

    # Calculate how much has leaked since last check
    elapsed = now - last_leak
    leaked = elapsed * leak_rate
    queue_size = max(0, queue_size - leaked)

    if queue_size < capacity:
        queue_size += 1
        r.hset(key, mapping={'queue_size': queue_size, 'last_leak': now})
        r.expire(key, int(capacity / leak_rate) + 1)
        return True  # allowed
    else:
        r.hset(key, mapping={'queue_size': queue_size, 'last_leak': now})
        return False  # rejected
```

---

### 3.3 Fixed Window Counter

#### How It Works
- Time is divided into **fixed windows** (e.g., every 60 seconds).
- Each window has a counter per client.
- Counter increments on each request; if counter > limit → reject.
- Counter resets at the start of each new window.

```text
Window: [0s ──────────── 60s] [60s ──────────── 120s]
Limit:  100 requests/window

t=0s:   counter=1
t=30s:  counter=50
t=59s:  counter=100  ← limit reached, reject
t=60s:  counter=1    ← window resets!
```

#### Pros
- **Extremely simple** to implement and understand.
- Memory efficient — one counter per client per window.
- Fast — single Redis INCR operation.

#### Cons
- **Boundary burst problem**: A client can send 100 requests at t=59s and 100 more at t=61s — 200 requests in 2 seconds, double the intended limit.

```text
Window 1: [──────────────|100 reqs at t=59s]
Window 2: [100 reqs at t=61s|──────────────]
                         ↑ 200 requests in 2 seconds!
```

#### Use Case
- Simple use cases where boundary bursts are acceptable.
- Internal rate limiting where precision isn't critical.
- Good starting point before optimizing.

#### Redis Implementation
```python
import redis
import time

def fixed_window_allow(r: redis.Redis, user_id: str, limit: int, window_seconds: int) -> bool:
    # Key includes the current window timestamp
    window_start = int(time.time() // window_seconds) * window_seconds
    key = f"rate_limit:{user_id}:{window_start}"

    pipe = r.pipeline()
    pipe.incr(key)
    pipe.expire(key, window_seconds)
    results = pipe.execute()

    current_count = results[0]
    return current_count <= limit
```

```text
Redis Key: "rate_limit:user123:1700000000"
Redis Value: 47 (current count)
TTL: 60 seconds
```

---

### 3.4 Sliding Window Log

#### How It Works
- Maintains a **log (sorted set) of timestamps** for each request.
- On each request:
  1. Remove all timestamps older than `now - window_size`.
  2. Count remaining timestamps.
  3. If count < limit → allow and add current timestamp.
  4. Else → reject.

```text
Window: 60 seconds, Limit: 5 requests

Timestamps log: [t=10, t=20, t=35, t=50, t=55]
New request at t=70:
  - Remove t=10 (70-10=60, outside window)
  - Remaining: [t=20, t=35, t=50, t=55] → count=4
  - 4 < 5 → ALLOW, add t=70
  - Log: [t=20, t=35, t=50, t=55, t=70]
```

#### Pros
- **No boundary burst problem** — perfectly accurate sliding window.
- Smooth rate limiting across time.

#### Cons
- **High memory usage** — stores every request timestamp per client.
- For 1M users × 1000 requests/window = 1 billion entries.
- Slower than counter-based approaches (O(log N) for sorted set operations).

#### Use Case
- When accuracy is paramount and memory is not a constraint.
- Low-volume, high-value APIs (financial transactions, authentication).

#### Redis Implementation
```lua
-- Sliding Window Log using Redis Sorted Set
local key = KEYS[1]
local now = tonumber(ARGV[1])           -- current timestamp (ms)
local window_ms = tonumber(ARGV[2])     -- window size in ms
local limit = tonumber(ARGV[3])         -- max requests

local window_start = now - window_ms

-- Remove expired entries
redis.call('ZREMRANGEBYSCORE', key, '-inf', window_start)

-- Count current entries
local count = redis.call('ZCARD', key)

if count < limit then
    -- Add current request with timestamp as score
    redis.call('ZADD', key, now, now)
    redis.call('PEXPIRE', key, window_ms)
    return 1  -- allowed
else
    return 0  -- rejected
end
```

```text
Redis Key: "rate_limit:user123"
Redis Type: Sorted Set (ZSET)
Members: {timestamp: score}  e.g., {1700000010000: 1700000010000}
```

---

### 3.5 Sliding Window Counter (Hybrid)

#### How It Works
- Combines Fixed Window Counter's efficiency with Sliding Window's accuracy.
- Uses **two consecutive fixed windows** and calculates a weighted count:

```text
current_count = prev_window_count × (overlap_ratio) + current_window_count

overlap_ratio = (window_size - time_elapsed_in_current_window) / window_size
```

**Example:**
```text
Window size: 60s, Limit: 100 requests
Previous window (0-60s): 80 requests
Current window (60-120s): 30 requests
Current time: t=75s (15s into current window)

overlap = (60 - 15) / 60 = 0.75
estimated_count = 80 × 0.75 + 30 = 60 + 30 = 90 → ALLOW
```

#### Pros
- **Memory efficient** — only two counters per client (vs. full log).
- **More accurate** than fixed window — smooths out boundary bursts.
- Fast — simple arithmetic, two Redis GETs.

#### Cons
- Approximate (not perfectly accurate) — assumes uniform distribution within previous window.
- Slightly more complex to implement than fixed window.

#### Use Case
- **Best balance of accuracy and performance** — recommended for most production systems.
- Used by Cloudflare, Redis rate limiting libraries.

#### Redis Implementation
```lua
-- Sliding Window Counter (Hybrid) - Lua script
local prev_key = KEYS[1]    -- previous window key
local curr_key = KEYS[2]    -- current window key
local limit = tonumber(ARGV[1])
local window_size = tonumber(ARGV[2])   -- in seconds
local current_time = tonumber(ARGV[3])  -- unix timestamp
local window_start = tonumber(ARGV[4])  -- start of current window

-- Get counts for both windows
local prev_count = tonumber(redis.call('GET', prev_key) or 0)
local curr_count = tonumber(redis.call('GET', curr_key) or 0)

-- Calculate overlap: how far into current window are we?
local elapsed = current_time - window_start
local overlap_ratio = (window_size - elapsed) / window_size

-- Weighted estimate
local estimated = math.floor(prev_count * overlap_ratio) + curr_count

if estimated < limit then
    -- Increment current window counter
    local new_count = redis.call('INCR', curr_key)
    redis.call('EXPIRE', curr_key, window_size * 2)
    return {1, new_count}  -- {allowed, current_count}
else
    return {0, estimated}  -- {rejected, estimated_count}
end
```

### Algorithm Comparison Summary

| Algorithm              | Memory  | Accuracy | Burst Handling | Complexity | Best For                    |
|------------------------|---------|----------|----------------|------------|-----------------------------|
| Token Bucket           | Low     | High     | ✅ Yes         | Medium     | APIs with burst tolerance   |
| Leaky Bucket           | Low     | High     | ❌ No          | Medium     | Smooth output rate          |
| Fixed Window Counter   | Low     | Low      | ❌ Boundary    | Low        | Simple use cases            |
| Sliding Window Log     | High    | Perfect  | ✅ Yes         | High       | High-accuracy, low volume   |
| Sliding Window Counter | Low     | Good     | ✅ Partial     | Medium     | **Production default**      |

---

## 4. API Design

### Rate Limit Response Headers

Every API response (whether allowed or rejected) should include rate limit headers to help clients self-regulate:

```http
HTTP/1.1 200 OK
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 73
X-RateLimit-Reset: 1700000060
X-RateLimit-Window: 60
Retry-After: 27
```

| Header                  | Description                                                        | Example Value      |
|-------------------------|--------------------------------------------------------------------|--------------------|
| `X-RateLimit-Limit`     | Maximum requests allowed in the window                            | `100`              |
| `X-RateLimit-Remaining` | Requests remaining in the current window                          | `73`               |
| `X-RateLimit-Reset`     | Unix timestamp when the window resets (or counter refills)        | `1700000060`       |
| `X-RateLimit-Window`    | Window size in seconds                                            | `60`               |
| `Retry-After`           | Seconds to wait before retrying (included on 429 responses)       | `27`               |

### HTTP 429 Too Many Requests

When a client exceeds the rate limit, return:

```http
HTTP/1.1 429 Too Many Requests
Content-Type: application/json
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 1700000060
Retry-After: 27

{
  "error": {
    "code": "RATE_LIMIT_EXCEEDED",
    "message": "Too many requests. You have exceeded the rate limit of 100 requests per 60 seconds.",
    "limit": 100,
    "window_seconds": 60,
    "retry_after_seconds": 27,
    "documentation_url": "https://api.example.com/docs/rate-limiting"
  }
}
```

### Rate Limit Rule Configuration API

```http
POST /admin/rate-limits
{
  "rule_id": "user_api_default",
  "scope": "user",           // user | ip | api_key | endpoint | global
  "limit": 1000,
  "window_seconds": 3600,
  "algorithm": "sliding_window_counter",
  "burst_capacity": 50,      // for token bucket
  "priority": 10,            // higher priority rules override lower
  "whitelist": ["admin_*"],
  "blacklist": []
}
```

### Multiple Rate Limit Tiers

```python
# Example: Tiered rate limits applied in order
RATE_LIMIT_RULES = [
    # Most specific first
    {"scope": "endpoint", "path": "/api/auth/login",  "limit": 5,    "window": 60},
    {"scope": "endpoint", "path": "/api/search",      "limit": 30,   "window": 60},
    {"scope": "user",     "tier": "free",             "limit": 100,  "window": 3600},
    {"scope": "user",     "tier": "pro",              "limit": 10000,"window": 3600},
    {"scope": "ip",                                   "limit": 500,  "window": 60},
    {"scope": "global",                               "limit": 1000000, "window": 60},
]
```

---

## 5. High-Level Architecture

### Single Server Rate Limiter

```text
┌─────────────────────────────────────────────────────────┐
│                    Single Server                         │
│                                                         │
│  [Client] ──► [Rate Limiter Middleware] ──► [App Logic] │
│                        │                               │
│                   [In-Memory                           │
│                    Counter]                            │
└─────────────────────────────────────────────────────────┘
```
- Simple but doesn't scale; counters are lost on restart.

### Distributed Rate Limiter (Production Architecture)

```text
                         ┌──────────────────────────────────────────────────┐
                         │              Client Requests                      │
                         └──────────────────┬───────────────────────────────┘
                                            │
                         ┌──────────────────▼───────────────────────────────┐
                         │              Load Balancer                        │
                         │         (AWS ALB / Nginx / HAProxy)               │
                         └──────┬───────────────────────┬────────────────────┘
                                │                       │
               ┌────────────────▼──────┐   ┌───────────▼────────────────┐
               │    App Server 1       │   │    App Server 2             │
               │  ┌─────────────────┐  │   │  ┌─────────────────┐       │
               │  │  Rate Limiter   │  │   │  │  Rate Limiter   │       │
               │  │  Middleware     │  │   │  │  Middleware     │       │
               │  └────────┬────────┘  │   │  └────────┬────────┘       │
               └───────────┼───────────┘   └───────────┼────────────────┘
                           │                           │
                           └─────────────┬─────────────┘
                                         │
                    ┌────────────────────▼────────────────────┐
                    │           Redis Cluster                  │
                    │  ┌──────────┐  ┌──────────┐  ┌───────┐  │
                    │  │ Master 1 │  │ Master 2 │  │  ...  │  │
                    │  │ Slave 1  │  │ Slave 2  │  │       │  │
                    │  └──────────┘  └──────────┘  └───────┘  │
                    └─────────────────────────────────────────┘
                                         │
                    ┌────────────────────▼────────────────────┐
                    │         Rule Configuration Store         │
                    │    (Redis / DynamoDB / Consul)           │
                    └─────────────────────────────────────────┘
```

### Request Flow

```text
Client Request
     │
     ▼
Load Balancer
     │
     ▼
Rate Limiter Middleware
     ├── 1. Extract identifier (user_id / IP / API key)
     ├── 2. Look up applicable rules (from config cache)
     ├── 3. Execute Lua script on Redis (atomic check + increment)
     ├── 4. If allowed → set headers → forward to app server
     └── 5. If rejected → return 429 with Retry-After header
```

---

## 6. Distributed Rate Limiting Challenges

### 6.1 Race Conditions

**Problem**: Two servers read the same counter simultaneously, both see count=99 (limit=100), both allow the request, and both increment to 100 — resulting in 101 requests being allowed.

```text
Server A: READ counter=99 → 99 < 100 → ALLOW
Server B: READ counter=99 → 99 < 100 → ALLOW  ← race condition!
Server A: WRITE counter=100
Server B: WRITE counter=100  ← should be 101!
```

**Solutions**:

1. **Lua Scripts (Recommended)**: Redis executes Lua scripts atomically — no other command runs between the READ and WRITE.

```lua
-- Atomic check-and-increment
local count = redis.call('INCR', KEYS[1])
if count == 1 then
    redis.call('EXPIRE', KEYS[1], ARGV[1])
end
if count > tonumber(ARGV[2]) then
    return 0  -- rejected
end
return 1  -- allowed
```

2. **Redis Transactions (MULTI/EXEC with WATCH)**:
```python
def check_rate_limit_with_watch(r, key, limit, window):
    with r.pipeline() as pipe:
        while True:
            try:
                pipe.watch(key)
                current = int(pipe.get(key) or 0)
                if current >= limit:
                    pipe.unwatch()
                    return False
                pipe.multi()
                pipe.incr(key)
                pipe.expire(key, window)
                pipe.execute()
                return True
            except redis.WatchError:
                continue  # retry on conflict
```

3. **Redis SET NX + INCR pattern**: Use atomic operations only.

### 6.2 Synchronization Across Servers

**Problem**: In a distributed system with multiple Redis nodes, how do you ensure consistent counts?

**Approach 1: Centralized Redis (Single Master)**
```text
[Server 1] ──┐
[Server 2] ──┼──► [Redis Master] ──► [Redis Replica]
[Server 3] ──┘
```
- Simple but Redis master is a bottleneck and SPOF.

**Approach 2: Redis Cluster (Sharding)**
```text
user_id → hash slot → specific Redis shard
```
- Each user's data lives on one shard → no cross-shard coordination needed.
- Consistent hashing ensures the same user always hits the same shard.

**Approach 3: Local + Global Counter (Two-Level)**
```python
# Each server maintains a local counter
# Periodically syncs to global Redis counter
# Trade-off: slightly less accurate but much faster

LOCAL_SYNC_INTERVAL = 100ms
LOCAL_QUOTA = global_limit * 0.1  # each server gets 10% of quota locally

def allow_request(user_id):
    if local_counter[user_id] < LOCAL_QUOTA:
        local_counter[user_id] += 1
        return True
    # Sync with Redis and get fresh quota
    return sync_with_redis(user_id)
```

### 6.3 Redis-Based Solution with Lua Scripts

**Why Lua?**
- Redis executes Lua scripts **atomically** — the entire script runs without interruption.
- Eliminates race conditions between READ and WRITE operations.
- Reduces round trips (one network call instead of multiple).

**Complete Production Lua Script (Sliding Window Counter)**:
```lua
-- KEYS[1]: previous window key  e.g., "rl:user123:1700000000"
-- KEYS[2]: current window key   e.g., "rl:user123:1700000060"
-- ARGV[1]: limit
-- ARGV[2]: window size (seconds)
-- ARGV[3]: current timestamp
-- ARGV[4]: current window start timestamp

local limit = tonumber(ARGV[1])
local window = tonumber(ARGV[2])
local now = tonumber(ARGV[3])
local window_start = tonumber(ARGV[4])

local prev_count = tonumber(redis.call('GET', KEYS[1]) or '0')
local curr_count = tonumber(redis.call('GET', KEYS[2]) or '0')

local elapsed = now - window_start
local weight = (window - elapsed) / window
local estimated = math.floor(prev_count * weight) + curr_count

if estimated >= limit then
    -- Return: {allowed=0, remaining=0, reset_in=window-elapsed}
    return {0, 0, window - elapsed}
end

-- Increment current window
local new_curr = redis.call('INCR', KEYS[2])
if new_curr == 1 then
    redis.call('EXPIRE', KEYS[2], window * 2)
end

local remaining = limit - (math.floor(prev_count * weight) + new_curr)
return {1, remaining, window - elapsed}
```

**Python caller**:
```python
import redis
import time
import hashlib

r = redis.Redis(host='localhost', port=6379)

# Load script once and cache SHA
SCRIPT = """..."""  # the Lua script above
script_sha = r.script_load(SCRIPT)

def is_allowed(user_id: str, limit: int = 100, window: int = 60) -> dict:
    now = int(time.time())
    window_start = (now // window) * window
    prev_window_start = window_start - window

    curr_key = f"rl:{user_id}:{window_start}"
    prev_key = f"rl:{user_id}:{prev_window_start}"

    result = r.evalsha(script_sha, 2, prev_key, curr_key,
                       limit, window, now, window_start)

    return {
        "allowed": bool(result[0]),
        "remaining": result[1],
        "reset_in": result[2]
    }
```

---

## 7. Database/Storage Design

### Redis Data Structures by Algorithm

#### Token Bucket
```text
Key:   "tb:{user_id}"
Type:  Hash
Fields:
  - tokens:      float  (current token count)
  - last_refill: int    (unix timestamp ms)
TTL:   ceil(capacity / refill_rate) + buffer seconds

Example:
HSET tb:user123 tokens 7.5 last_refill 1700000000000
EXPIRE tb:user123 65
```

#### Leaky Bucket
```text
Key:   "lb:{user_id}"
Type:  Hash
Fields:
  - queue_size: float  (current queue occupancy)
  - last_leak:  float  (unix timestamp)
TTL:   ceil(capacity / leak_rate) + buffer seconds
```

#### Fixed Window Counter
```text
Key:   "fw:{user_id}:{window_timestamp}"
Type:  String (integer)
Value: request count
TTL:   window_size seconds

Example:
SET fw:user123:1700000000 47
EXPIRE fw:user123:1700000000 60
```

#### Sliding Window Log
```text
Key:   "swl:{user_id}"
Type:  Sorted Set (ZSET)
Score: request timestamp (ms)
Member: request timestamp (ms) or unique request ID
TTL:   window_size ms

Example:
ZADD swl:user123 1700000010000 1700000010000
ZADD swl:user123 1700000020000 1700000020000
ZREMRANGEBYSCORE swl:user123 -inf (now - window_ms)
ZCARD swl:user123
```

#### Sliding Window Counter (Hybrid)
```text
Key:   "swc:{user_id}:{window_start_timestamp}"
Type:  String (integer)
Value: request count for that window
TTL:   window_size * 2 seconds (keep previous window alive)

Two keys active at any time:
  swc:user123:1700000000  → 80 (previous window)
  swc:user123:1700000060  → 30 (current window)
```

### TTL Management Strategy

```python
class TTLStrategy:
    """
    TTL must be long enough to cover the window but short enough
    to prevent memory bloat.
    """

    @staticmethod
    def token_bucket_ttl(capacity: int, refill_rate: float) -> int:
        # Time to fully refill an empty bucket + 10% buffer
        return int(capacity / refill_rate * 1.1) + 1

    @staticmethod
    def fixed_window_ttl(window_seconds: int) -> int:
        # Exactly the window size; key auto-expires at window end
        return window_seconds

    @staticmethod
    def sliding_window_log_ttl(window_ms: int) -> int:
        # Window size in seconds + small buffer
        return int(window_ms / 1000) + 1

    @staticmethod
    def sliding_window_counter_ttl(window_seconds: int) -> int:
        # Keep 2 windows: current + previous
        return window_seconds * 2
```

### Memory Estimation

```text
Sliding Window Counter:
  - Per user: 2 keys × ~50 bytes = ~100 bytes
  - 10M users: 10M × 100 bytes = ~1 GB

Sliding Window Log (worst case):
  - Per user: 1000 requests × 16 bytes = ~16 KB
  - 10M users: 10M × 16 KB = ~160 GB  ← impractical at scale!

Token Bucket:
  - Per user: 1 hash × ~80 bytes = ~80 bytes
  - 10M users: 10M × 80 bytes = ~800 MB
```

---

## 8. Scaling Strategy

### Redis Cluster

**Architecture**:
```text
                    ┌─────────────────────────────────────┐
                    │         Redis Cluster                │
                    │                                     │
                    │  Shard 1      Shard 2      Shard 3  │
                    │  ┌───────┐   ┌───────┐   ┌───────┐ │
                    │  │Master │   │Master │   │Master │ │
                    │  │Slots  │   │Slots  │   │Slots  │ │
                    │  │0-5460 │   │5461-  │   │10923- │ │
                    │  │       │   │10922  │   │16383  │ │
                    │  └───┬───┘   └───┬───┘   └───┬───┘ │
                    │      │           │            │     │
                    │  ┌───▼───┐   ┌───▼───┐   ┌───▼───┐ │
                    │  │Replica│   │Replica│   │Replica│ │
                    │  └───────┘   └───────┘   └───────┘ │
                    └─────────────────────────────────────┘
```

**Key Sharding**:
```python
# Redis Cluster uses CRC16 hash of key to determine slot
# user_id → CRC16(user_id) % 16384 → shard

# Use hash tags to co-locate related keys on same shard
# {user123} ensures all keys for user123 go to same slot
curr_key = f"{{rl:{user_id}}}:curr:{window_start}"
prev_key = f"{{rl:{user_id}}}:prev:{prev_window_start}"
# Both keys hash on "rl:{user_id}" → same slot → Lua script works!
```

**Cluster Configuration**:
```yaml
# redis-cluster.conf
cluster-enabled yes
cluster-config-file nodes.conf
cluster-node-timeout 5000
cluster-require-full-coverage no  # allow partial cluster operation
maxmemory 8gb
maxmemory-policy allkeys-lru      # evict LRU keys when memory full
```

**Replication for HA**:
```text
Each shard: 1 master + 2 replicas (across availability zones)
Write to master → async replication to replicas
On master failure → replica promoted automatically (Sentinel or Cluster)
```

### Sticky Sessions Alternative

**Problem**: Without shared state, each server has its own counter.

**Sticky Sessions Solution**:
```text
[Load Balancer with consistent hashing]
  user_id → hash → always routes to Server N
  Server N maintains local counter for that user
```

**Pros**: No Redis dependency; very fast (in-memory).
**Cons**:
- Uneven load distribution (hot users → hot servers).
- Counter lost on server restart.
- Doesn't work with auto-scaling (new servers don't have history).
- **Not recommended for production** — use Redis instead.

### Caching Rate Limit Rules

```python
import functools
import time

class RateLimitRuleCache:
    """Cache rate limit rules locally to avoid DB lookups on every request."""

    def __init__(self, redis_client, ttl=60):
        self.redis = redis_client
        self.local_cache = {}
        self.ttl = ttl

    def get_rule(self, user_id: str) -> dict:
        # Check local in-process cache first (fastest)
        if user_id in self.local_cache:
            rule, expiry = self.local_cache[user_id]
            if time.time() < expiry:
                return rule

        # Fall back to Redis (shared cache)
        rule_json = self.redis.get(f"rule:{user_id}")
        if rule_json:
            rule = json.loads(rule_json)
            self.local_cache[user_id] = (rule, time.time() + self.ttl)
            return rule

        # Fall back to database (slowest)
        rule = self.fetch_from_db(user_id)
        self.redis.setex(f"rule:{user_id}", self.ttl, json.dumps(rule))
        return rule
```

### Horizontal Scaling Numbers

```text
Target: 1M requests/second

Redis throughput: ~100K ops/second per node
Each request needs: 1 Lua script call (2-3 Redis ops internally)
Redis nodes needed: 1M / 100K = 10 nodes minimum

With 3x headroom: 30 Redis nodes in cluster (10 shards × 3 replicas)

App servers: 1M req/s ÷ 10K req/s per server = 100 app servers
```

---

## 9. Trade-offs

### 9.1 Accuracy vs Performance

| Approach                  | Accuracy | Latency | Memory | Recommendation              |
|---------------------------|----------|---------|--------|-----------------------------|
| Sliding Window Log        | Perfect  | ~2ms    | High   | Low-volume, high-value APIs |
| Sliding Window Counter    | ~99%     | ~0.5ms  | Low    | **Default choice**          |
| Fixed Window Counter      | ~50%     | ~0.3ms  | Low    | Internal/non-critical       |
| Local counter + async sync| ~90%     | ~0.1ms  | Low    | Ultra-high throughput       |

**The fundamental trade-off**:
- More accuracy → more Redis operations → higher latency.
- Less accuracy → fewer operations → lower latency.
- For most APIs, 99% accuracy (sliding window counter) is sufficient.

### 9.2 Hard vs Soft Rate Limiting

**Hard Rate Limiting**:
```text
Limit: 100 req/min
At request 101: REJECT immediately with 429
```
- Strict enforcement; no exceptions.
- Use for: security-sensitive endpoints, billing-based limits, abuse prevention.

**Soft Rate Limiting**:
```text
Limit: 100 req/min
At request 101-110: ALLOW but add warning header
At request 111+: REJECT with 429
```
- Allows small bursts beyond the limit.
- Use for: user-facing APIs where UX matters, gradual enforcement.

```python
def soft_rate_limit(count, limit, soft_threshold=1.1):
    if count <= limit:
        return "ALLOW"
    elif count <= limit * soft_threshold:
        return "ALLOW_WITH_WARNING"  # Add X-RateLimit-Warning header
    else:
        return "REJECT"
```

**Fail Open vs Fail Closed**:
```python
def check_rate_limit(user_id):
    try:
        return redis_check(user_id)
    except RedisConnectionError:
        if FAIL_OPEN:
            return True   # Allow traffic when Redis is down (availability > security)
        else:
            return False  # Block traffic when Redis is down (security > availability)
```
- **Fail Open**: Better for user-facing APIs (don't block users due to infrastructure issues).
- **Fail Closed**: Better for security-critical endpoints (authentication, payments).

### 9.3 Per-User vs Per-IP vs Per-Endpoint

| Scope       | Identifier          | Pros                              | Cons                                    | Use Case                        |
|-------------|---------------------|-----------------------------------|-----------------------------------------|---------------------------------|
| Per-User    | user_id / API key   | Fair per-account limits           | Requires authentication                 | Authenticated APIs              |
| Per-IP      | IP address          | Works without auth                | NAT/proxies share IPs; IPv6 issues      | Public endpoints, login pages   |
| Per-Endpoint| path + method       | Protects expensive operations     | Doesn't prevent total abuse             | Search, export, heavy queries   |
| Per-Tenant  | org_id              | Fair multi-tenant isolation       | Requires tenant identification          | B2B SaaS platforms              |
| Global      | N/A                 | Protects overall system capacity  | Doesn't prevent single-user abuse       | DDoS protection                 |
| Composite   | user_id + endpoint  | Most granular control             | More Redis keys; complex rule matching  | Production APIs                 |

**Composite Rate Limiting (Recommended)**:
```python
def get_rate_limit_keys(request) -> list[str]:
    """Apply multiple rate limits simultaneously."""
    keys = []

    # Global limit (protect entire system)
    keys.append(("global", 1_000_000, 60))

    # Per-IP limit (prevent IP-based abuse)
    keys.append((f"ip:{request.ip}", 500, 60))

    # Per-user limit (if authenticated)
    if request.user_id:
        tier = get_user_tier(request.user_id)
        limit = {"free": 100, "pro": 10000, "enterprise": 100000}[tier]
        keys.append((f"user:{request.user_id}", limit, 3600))

    # Per-endpoint limit (protect expensive operations)
    if request.path in EXPENSIVE_ENDPOINTS:
        keys.append((f"endpoint:{request.path}:{request.user_id}", 10, 60))

    return keys

def is_allowed(request) -> bool:
    """All applicable limits must pass."""
    for key, limit, window in get_rate_limit_keys(request):
        if not check_single_limit(key, limit, window):
            return False
    return True
```

---

## 10. Interview Discussion Points

### Follow-Up Questions to Expect

**Q1: How do you handle Redis going down?**
> "We implement a circuit breaker pattern. If Redis is unavailable, we fail open (allow traffic) for user-facing APIs to maintain availability, but fail closed for security-critical endpoints like authentication. We also maintain a local in-memory fallback counter with a shorter window as a degraded mode."

**Q2: How do you handle distributed rate limiting across data centers?**
> "For global rate limiting across DCs, we have two options: (1) Route all rate limit checks to a single global Redis cluster — adds latency for distant DCs. (2) Use per-DC limits (e.g., each DC gets 1/N of the global quota) — less accurate but lower latency. For most use cases, per-DC limits with eventual global reconciliation is the right trade-off."

**Q3: What if a user has 1000 API keys — do you rate limit per key or per user?**
> "Both. We apply per-key limits to prevent any single key from being abused, and per-user aggregate limits to prevent a user from circumventing limits by creating many keys. The composite approach: `min(per_key_remaining, per_user_remaining)`."

**Q4: How do you rate limit WebSocket connections?**
> "WebSockets are long-lived connections, so we rate limit at two levels: (1) Connection establishment — limit new connections per IP/user per minute. (2) Message rate — limit messages per second per connection using a token bucket maintained in memory on the server handling that connection."

**Q5: How do you prevent rate limit bypass via IP rotation?**
> "Layer multiple identifiers: user account (if authenticated), device fingerprint, behavioral patterns. For unauthenticated endpoints, use CAPTCHA challenges when IP-based limits are hit. For authenticated users, IP rotation doesn't help since we rate limit by user_id."

**Q6: How do you handle clock skew in distributed systems?**
> "Use Redis server time (`TIME` command) as the authoritative clock source rather than application server time. This ensures all servers use the same time reference for window calculations."

```lua
-- Use Redis server time, not application server time
local time = redis.call('TIME')
local now_ms = tonumber(time[1]) * 1000 + math.floor(tonumber(time[2]) / 1000)
```

**Q7: How would you design rate limiting for a GraphQL API?**
> "GraphQL is tricky because a single request can be arbitrarily complex. Options: (1) Rate limit by query complexity score (assign costs to fields/resolvers). (2) Rate limit by query depth. (3) Rate limit by execution time. (4) Persisted queries — only allow pre-registered queries. Typically combine request-count limits with complexity-based limits."

**Q8: How do you handle rate limiting for batch APIs?**
> "Batch requests should consume tokens proportional to their size. For a batch of N items, consume N tokens from the bucket. This prevents users from circumventing per-request limits by batching."

```python
def check_batch_rate_limit(user_id, batch_size, limit, window):
    # A batch of 100 items costs 100 tokens
    return check_rate_limit(user_id, tokens_needed=batch_size, limit=limit, window=window)
```

### Common Mistakes to Avoid

1. **Not using atomic operations**: Using GET + SET without Lua scripts or transactions leads to race conditions. Always use atomic operations.

2. **Forgetting TTL**: Without TTL, Redis memory fills up with stale counters. Always set TTL on rate limit keys.

3. **Using application server time**: Clock skew between servers causes inconsistent window boundaries. Use Redis `TIME` command.

4. **Single Redis instance**: No replication means data loss on failure. Always use Redis Sentinel or Cluster.

5. **Not returning Retry-After header**: Clients need to know when to retry. Always include `Retry-After` in 429 responses.

6. **Rate limiting after authentication**: For login endpoints, rate limit BEFORE authentication to prevent credential stuffing. Don't let attackers make unlimited auth attempts.

7. **Ignoring the thundering herd**: When a rate limit window resets, all blocked clients retry simultaneously. Use jitter in Retry-After: `Retry-After: base_wait + random(0, jitter)`.

8. **Not monitoring rate limit violations**: Rate limit hits are a signal of abuse or misconfiguration. Always emit metrics and alerts.

```python
# Good: emit metrics on rate limit decisions
def check_rate_limit(user_id, endpoint):
    result = redis_check(user_id, endpoint)

    metrics.increment('rate_limit.checked', tags=[f'endpoint:{endpoint}'])
    if not result.allowed:
        metrics.increment('rate_limit.rejected', tags=[
            f'endpoint:{endpoint}',
            f'user:{user_id}',
            f'reason:limit_exceeded'
        ])
        logger.warning(f"Rate limit exceeded: user={user_id} endpoint={endpoint}")

    return result
```

9. **Hardcoding rate limits**: Limits should be configurable without code deployments. Store in Redis/config service and cache locally.

10. **Not testing rate limiting**: Write integration tests that actually hit the rate limit and verify 429 responses and headers.

```python
def test_rate_limit_enforcement():
    client = APIClient(user_id="test_user")
    limit = 10

    # Send exactly `limit` requests — all should succeed
    for i in range(limit):
        response = client.get("/api/resource")
        assert response.status_code == 200
        assert int(response.headers['X-RateLimit-Remaining']) == limit - i - 1

    # Next request should be rejected
    response = client.get("/api/resource")
    assert response.status_code == 429
    assert 'Retry-After' in response.headers
    assert response.json()['error']['code'] == 'RATE_LIMIT_EXCEEDED'
```

### Key Numbers to Remember

| Metric                          | Value                    |
|---------------------------------|--------------------------|
| Redis single-node throughput    | ~100K ops/sec            |
| Redis Lua script latency        | ~0.1-0.5ms               |
| Redis memory per counter        | ~50-100 bytes            |
| Typical API rate limit          | 100-1000 req/min         |
| Stripe rate limit               | 100 req/sec per key      |
| Twitter API rate limit          | 15 req/15min (free tier) |
| GitHub API rate limit           | 5000 req/hour            |
| HTTP 429 retry window           | 1 sec to 24 hours        |

---

*Document prepared for FAANG-level system design interviews. Covers all major algorithms, distributed challenges, and production considerations.*
