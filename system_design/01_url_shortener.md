# System Design: URL Shortener

> **Interview Difficulty:** Medium-Hard | **Commonly asked at:** Google, Meta, Amazon, Twitter, Uber

---

## 1. Requirements

### Functional Requirements

1. **Shorten URL:** Given a long URL, generate a unique short URL (e.g., `https://short.ly/aB3xYz`).
2. **Redirect:** When a user visits the short URL, redirect them to the original long URL.
3. **Custom Aliases:** Users can optionally specify a custom short code (e.g., `short.ly/my-brand`).
4. **Expiration:** URLs can have an optional TTL (time-to-live); expired URLs return 404.
5. **Delete URL:** Users can delete their shortened URLs.
6. **Analytics (optional):** Track click counts, geographic data, referrer, device type per short URL.

### Non-Functional Requirements

1. **High Availability:** The redirect service must be 99.99% available (< 52 min downtime/year). Shortening can tolerate slightly lower availability.
2. **Low Latency:** Redirects must complete in < 10ms (P99 < 50ms). Users should not notice the indirection.
3. **Durability:** No URL mappings should ever be lost once created.
4. **Scalability:** Must handle 100M+ DAU and traffic spikes (viral URLs).
5. **Uniqueness:** No two long URLs should map to the same short code (unless intentional deduplication).
6. **Security:** Prevent abuse (spam, phishing). Short codes should not be guessable/enumerable.
7. **Consistency:** Eventual consistency is acceptable for analytics; strong consistency required for URL creation (no duplicate short codes).
8. **Idempotency:** Shortening the same URL twice by the same user returns the same short code.

---

## 2. Capacity Estimation

### Assumptions

| Parameter | Value |
|---|---|
| Daily Active Users (DAU) | 100 million |
| Read:Write ratio | 100:1 (heavy reads) |
| Average URL length (long) | 200 bytes |
| Short code length | 7 characters |
| URL retention period | 5 years |
| Analytics events per redirect | 1 event |

### QPS (Queries Per Second)

```text
Write QPS (URL creation):
  100M DAU × 1 write/day ÷ 86,400 sec/day ≈ 1,160 writes/sec
  Peak (3× average)                         ≈ 3,500 writes/sec

Read QPS (URL redirects):
  Read:Write = 100:1
  100M DAU × 100 reads/day ÷ 86,400        ≈ 115,700 reads/sec
  Peak (3× average)                         ≈ 350,000 reads/sec
```

### Storage Estimation

```text
Per URL record:
  short_code:   7  bytes
  long_url:     200 bytes
  user_id:      8  bytes
  created_at:   8  bytes
  expires_at:   8  bytes
  metadata:     ~50 bytes (padding, flags)
  Total:        ~281 bytes ≈ 300 bytes/record

Daily new URLs:
  1,160 writes/sec × 86,400 sec = ~100M URLs/day

5-year storage:
  100M URLs/day × 365 × 5 × 300 bytes
  = 182.5 billion records × 300 bytes
  ≈ 54.75 TB raw storage

With replication (3×):
  ≈ 164 TB total storage
```

### Bandwidth Estimation

```text
Inbound (writes):
  1,160 writes/sec × 300 bytes = ~348 KB/s ≈ 0.35 MB/s

Outbound (reads/redirects):
  115,700 reads/sec × 300 bytes = ~34.7 MB/s
  (Actual HTTP redirect response is ~500 bytes with headers)
  115,700 × 500 bytes = ~57.8 MB/s ≈ 58 MB/s

Analytics events:
  115,700 events/sec × 200 bytes = ~23 MB/s
```

### Cache Estimation

```text
80/20 rule: 20% of URLs generate 80% of traffic
  20% of daily URLs = 20M URLs
  20M × 300 bytes = 6 GB cache needed per day

With 1-day TTL cache: ~6 GB RAM per cache node
Use 3 cache nodes with consistent hashing: ~18 GB total
```

---

## 3. API Design

### Base URL: `https://api.short.ly/v1`

---

#### 3.1 Create Short URL

```text
POST /urls
Content-Type: application/json
Authorization: Bearer <token>

Request Body:
{
  "long_url":    "https://www.example.com/very/long/path?param=value&other=123",
  "custom_alias": "my-brand",          // optional
  "expires_at":  "2025-12-31T23:59:59Z" // optional, ISO 8601
}

Response 201 Created:
{
  "short_url":   "https://short.ly/aB3xYz",
  "short_code":  "aB3xYz",
  "long_url":    "https://www.example.com/very/long/path?param=value&other=123",
  "created_at":  "2024-01-15T10:30:00Z",
  "expires_at":  "2025-12-31T23:59:59Z",
  "user_id":     "usr_abc123"
}

Response 409 Conflict (custom alias taken):
{
  "error": "ALIAS_TAKEN",
  "message": "The custom alias 'my-brand' is already in use."
}

Response 400 Bad Request (invalid URL):
{
  "error": "INVALID_URL",
  "message": "The provided URL is not valid."
}
```

---

#### 3.2 Redirect (Core Feature)

```text
GET /{short_code}
Host: short.ly

Response 301 Moved Permanently (cacheable, for static URLs):
  Location: https://www.example.com/very/long/path?param=value&other=123

Response 302 Found (non-cacheable, for analytics tracking):
  Location: https://www.example.com/very/long/path?param=value&other=123

Response 404 Not Found:
{
  "error": "URL_NOT_FOUND",
  "message": "The short URL does not exist or has expired."
}

Response 410 Gone (expired):
{
  "error": "URL_EXPIRED",
  "message": "This short URL has expired."
}
```

> **301 vs 302 Trade-off:**
> - **301 (Permanent):** Browser caches the redirect → fewer server hits, lower latency, but analytics are lost after first visit.
> - **302 (Temporary):** Every request hits the server → accurate analytics, but higher load.
> - **Recommendation:** Use 302 if analytics matter; 301 if minimizing server load is priority.

---

#### 3.3 Get URL Info

```text
GET /urls/{short_code}
Authorization: Bearer <token>

Response 200 OK:
{
  "short_code":  "aB3xYz",
  "short_url":   "https://short.ly/aB3xYz",
  "long_url":    "https://www.example.com/...",
  "created_at":  "2024-01-15T10:30:00Z",
  "expires_at":  "2025-12-31T23:59:59Z",
  "click_count": 14823,
  "user_id":     "usr_abc123"
}
```

---

#### 3.4 Delete URL

```text
DELETE /urls/{short_code}
Authorization: Bearer <token>

Response 204 No Content

Response 403 Forbidden:
{
  "error": "FORBIDDEN",
  "message": "You do not own this short URL."
}
```

---

#### 3.5 Get Analytics

```text
GET /urls/{short_code}/analytics?from=2024-01-01&to=2024-01-31&granularity=day
Authorization: Bearer <token>

Response 200 OK:
{
  "short_code": "aB3xYz",
  "total_clicks": 14823,
  "unique_visitors": 9201,
  "time_series": [
    { "date": "2024-01-01", "clicks": 423 },
    { "date": "2024-01-02", "clicks": 891 },
    ...
  ],
  "top_countries": [
    { "country": "US", "clicks": 6200 },
    { "country": "IN", "clicks": 2100 }
  ],
  "top_referrers": [
    { "referrer": "twitter.com", "clicks": 4500 }
  ],
  "devices": {
    "mobile": 8900,
    "desktop": 5200,
    "tablet": 723
  }
}
```

---

## 4. High-Level Architecture

```text
                              ┌─────────────────────────────────────────────────────┐
                              │                   CLIENTS                           │
                              │   Web Browser / Mobile App / API Consumer           │
                              └──────────────────────┬──────────────────────────────┘
                                                     │ HTTPS
                                                     ▼
                              ┌─────────────────────────────────────────────────────┐
                              │                    CDN                              │
                              │         (CloudFront / Cloudflare)                  │
                              │   Caches 301 redirects for popular short URLs       │
                              └──────────────────────┬──────────────────────────────┘
                                                     │ Cache miss
                                                     ▼
                              ┌─────────────────────────────────────────────────────┐
                              │               Load Balancer (L7)                   │
                              │         (AWS ALB / NGINX / HAProxy)                │
                              │    Routes: /shorten → Write Service                │
                              │            /{code}  → Redirect Service             │
                              └──────┬──────────────────────────┬───────────────────┘
                                     │                          │
                    ┌────────────────▼──────┐      ┌───────────▼────────────────┐
                    │   URL Write Service   │      │   URL Redirect Service     │
                    │   (Create/Delete)     │      │   (Read-heavy, ~350K QPS)  │
                    │   ~3,500 QPS          │      │   Stateless, horizontally  │
                    │   Stateless pods      │      │   scalable pods            │
                    └────────────┬──────────┘      └───────────┬────────────────┘
                                 │                             │
                                 │                    ┌────────▼────────────────┐
                                 │                    │   Distributed Cache     │
                                 │                    │   (Redis Cluster)       │
                                 │                    │   short_code → long_url │
                                 │                    │   TTL: 24 hours         │
                                 │                    │   ~6 GB working set     │
                                 │                    └────────┬────────────────┘
                                 │                             │ Cache miss
                                 │                             ▼
                                 │              ┌──────────────────────────────┐
                                 └─────────────►│       Primary Database       │
                                                │   (Cassandra / DynamoDB)     │
                                                │   Partition key: short_code  │
                                                └──────────────┬───────────────┘
                                                               │ Replication
                                                    ┌──────────▼──────────┐
                                                    │   Read Replicas     │
                                                    │   (3 replicas,      │
                                                    │    multi-region)    │
                                                    └─────────────────────┘

                    ┌──────────────────────────────────────────────────────────────┐
                    │                  Supporting Services                         │
                    │                                                              │
                    │  ┌─────────────────┐   ┌──────────────┐  ┌───────────────┐ │
                    │  │  ID Generator   │   │  Analytics   │  │  Cleanup Job  │ │
                    │  │  (Snowflake /   │   │  Service     │  │  (Expired URL │ │
                    │  │   ZooKeeper     │   │  (Kafka +    │  │   deletion)   │ │
                    │  │   counter)      │   │   Flink)     │  │               │ │
                    │  └─────────────────┘   └──────────────┘  └───────────────┘ │
                    └──────────────────────────────────────────────────────────────┘
```

### Component Responsibilities

| Component | Role |
|---|---|
| **CDN** | Cache popular 301 redirects at edge; reduce origin load |
| **Load Balancer** | Route traffic, SSL termination, health checks |
| **Write Service** | Validate URL, generate short code, write to DB + cache |
| **Redirect Service** | Look up short code in cache → DB, issue HTTP redirect |
| **Redis Cluster** | Cache hot URL mappings; reduce DB reads by ~99% |
| **Primary DB** | Source of truth for all URL mappings |
| **ID Generator** | Produce unique IDs for short code generation |
| **Analytics Service** | Async event processing via Kafka; no impact on redirect latency |
| **Cleanup Job** | Periodic batch job to purge expired URLs |

---

## 5. Database Design

### Schema

#### URLs Table (Primary)

```sql
-- Relational representation (actual storage: NoSQL key-value)
CREATE TABLE urls (
    short_code      VARCHAR(10)     PRIMARY KEY,    -- e.g., "aB3xYz"
    long_url        TEXT            NOT NULL,        -- original URL (up to 2048 chars)
    user_id         BIGINT,                          -- NULL for anonymous
    created_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    expires_at      TIMESTAMP,                       -- NULL = never expires
    is_active       BOOLEAN         NOT NULL DEFAULT TRUE,
    is_custom       BOOLEAN         NOT NULL DEFAULT FALSE,
    click_count     BIGINT          NOT NULL DEFAULT 0  -- approximate, updated async
);

-- Index for user's URL listing
CREATE INDEX idx_urls_user_id ON urls(user_id, created_at DESC);

-- Index for expiration cleanup job
CREATE INDEX idx_urls_expires_at ON urls(expires_at) WHERE expires_at IS NOT NULL;
```

#### Users Table

```sql
CREATE TABLE users (
    user_id         BIGINT          PRIMARY KEY,
    email           VARCHAR(255)    UNIQUE NOT NULL,
    api_key         VARCHAR(64)     UNIQUE NOT NULL,
    plan            VARCHAR(20)     NOT NULL DEFAULT 'free',  -- free, pro, enterprise
    created_at      TIMESTAMP       NOT NULL DEFAULT NOW(),
    url_count       INT             NOT NULL DEFAULT 0,
    rate_limit_qps  INT             NOT NULL DEFAULT 10
);
```

#### Analytics Events Table (separate analytics store)

```sql
-- Stored in columnar DB (ClickHouse / BigQuery) for OLAP queries
CREATE TABLE click_events (
    event_id        UUID            DEFAULT gen_random_uuid(),
    short_code      VARCHAR(10)     NOT NULL,
    clicked_at      TIMESTAMP       NOT NULL,
    ip_address      INET,
    country_code    CHAR(2),
    city            VARCHAR(100),
    user_agent      TEXT,
    referrer        TEXT,
    device_type     VARCHAR(20),    -- mobile, desktop, tablet
    browser         VARCHAR(50),
    os              VARCHAR(50)
) PARTITION BY RANGE (clicked_at);  -- monthly partitions
```

---

### Database Choice: SQL vs NoSQL

#### Primary URL Store → **NoSQL (Apache Cassandra or AWS DynamoDB)**

**Justification:**

| Factor | SQL (PostgreSQL) | NoSQL (Cassandra/DynamoDB) | Winner |
|---|---|---|---|
| **Read QPS** | ~10K-50K/node | ~100K-500K/node | NoSQL ✓ |
| **Write QPS** | ~5K-10K/node | ~50K-100K/node | NoSQL ✓ |
| **Horizontal scaling** | Complex (sharding) | Native | NoSQL ✓ |
| **Schema flexibility** | Rigid | Flexible | NoSQL ✓ |
| **ACID transactions** | Full support | Limited | SQL ✓ |
| **Complex queries** | Full SQL | Limited | SQL ✓ |
| **Operational complexity** | Lower | Higher | SQL ✓ |

**Decision:** NoSQL wins because:
1. Access pattern is simple: `GET url WHERE short_code = ?` — no joins needed.
2. Need to scale to 350K reads/sec — NoSQL handles this natively.
3. The data model is a simple key-value lookup (short_code → long_url).
4. Cassandra's multi-datacenter replication gives us geographic distribution for free.

**Cassandra Partition Key:** `short_code` — ensures even distribution across nodes.

#### Analytics Store → **ClickHouse or Apache Druid**

- Columnar storage optimized for aggregation queries.
- Handles billions of events with sub-second query response.
- Separate from the hot path — analytics writes are async via Kafka.

#### User/Auth Store → **PostgreSQL**

- User data requires ACID transactions (billing, plan changes).
- Low volume (~100M users, but infrequent writes).
- Complex queries needed (user dashboards, admin reports).

---

## 6. Core Algorithm

### Short Code Generation

A short code must be:
- **Unique** across all URLs
- **Short** (7 characters → 62^7 ≈ 3.5 trillion combinations)
- **URL-safe** (Base62: `[a-zA-Z0-9]`)
- **Non-guessable** (avoid sequential codes)

---

#### Approach 1: MD5/SHA256 Hash + Base62 Encoding

```text
Algorithm:
1. Compute MD5(long_url) → 128-bit hash
2. Take first 43 bits (7 Base62 chars = 7 × log2(62) ≈ 41.7 bits)
3. Base62 encode → 7-character short code
4. Check DB for collision; if collision, take next 43 bits (shift by 1)

Example:
  long_url = "https://www.example.com/path"
  MD5      = "1a79a4d60de6718e8e5b326e338ae533"
  First 7 Base62 chars → "dZx9Kp2"

Pros:
  ✓ Deterministic: same URL always produces same code (deduplication)
  ✓ No central coordinator needed
  ✓ Stateless — any server can generate codes

Cons:
  ✗ Collision probability: ~1 in 3.5 trillion per URL (low but non-zero)
  ✗ Hash computation overhead (minor)
  ✗ Two different users shortening same URL get same code (may be desired)
```

---

#### Approach 2: Counter-Based + Base62 Encoding ⭐ (Recommended)

```text
Algorithm:
1. Maintain a global atomic counter (starts at 1)
2. Increment counter for each new URL → get unique integer ID
3. Base62 encode the integer → short code

Base62 Encoding:
  charset = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

  def base62_encode(num):
      if num == 0: return charset[0]
      result = []
      while num > 0:
          result.append(charset[num % 62])
          num //= 62
      return ''.join(reversed(result))

Example:
  ID = 125          → base62 = "2B"
  ID = 11,157,625   → base62 = "aaaa"
  ID = 56,800,235,584 → base62 = "aaaaaaa" (7 chars)

Counter Storage Options:
  a) Single Redis INCR (fast, but SPOF)
  b) ZooKeeper distributed counter
  c) Database auto-increment with range pre-allocation
  d) Twitter Snowflake ID (timestamp + machine_id + sequence)

Pros:
  ✓ Guaranteed uniqueness (no collisions)
  ✓ Predictable short code length
  ✓ Simple and fast

Cons:
  ✗ Sequential codes are guessable/enumerable (security concern)
  ✗ Central counter is a bottleneck (mitigated by range pre-allocation)
  ✗ Counter service is a SPOF (mitigated by replication)
```

**Mitigation for guessability:** After Base62 encoding, apply a deterministic shuffle using a secret key (Fisher-Yates with seeded RNG), or XOR the integer with a secret mask before encoding.

---

#### Approach 3: Pre-Generated Code Pool

```text
Algorithm:
1. Offline job pre-generates millions of random 7-char Base62 codes
2. Stores them in a "key pool" table with status: AVAILABLE / USED
3. Write service atomically claims a code:
   UPDATE key_pool SET status='USED' WHERE code=(SELECT code FROM key_pool
   WHERE status='AVAILABLE' LIMIT 1) RETURNING code;

Pros:
  ✓ No collision possible (pre-validated unique set)
  ✓ O(1) code assignment
  ✓ No hash computation

Cons:
  ✗ Requires pre-generation infrastructure
  ✗ Key pool can be exhausted (needs monitoring + refill)
  ✗ Claiming a key requires a DB write (contention at scale)
```

---

### Collision Handling

```text
For hash-based approach:
  1. Generate code from hash
  2. Check if code exists in DB (or Bloom filter for fast negative lookup)
  3. If collision: append salt (e.g., user_id or timestamp) and re-hash
  4. Retry up to 5 times; if still colliding, fall back to counter approach
  5. Log collision for monitoring (should be extremely rare)

Bloom Filter Optimization:
  - Maintain a Bloom filter of all existing short codes in memory
  - False positive rate: ~1% with 10 bits/element
  - For 182.5B URLs over 5 years: ~228 GB (too large for single node)
  - Use partitioned Bloom filter or Cuckoo filter instead
  - Only check DB on Bloom filter positive (reduces DB reads by ~99%)
```

---

### Custom Alias Handling

```text
1. User requests custom alias "my-brand"
2. Validate: alphanumeric + hyphens, 3-50 chars, not a reserved word
3. Attempt INSERT with short_code = "my-brand"
4. If UNIQUE constraint violation → return 409 Conflict
5. If success → return the custom short URL

Reserved words: ["api", "admin", "login", "logout", "health", "metrics", ...]
```

---

## 7. Scaling Strategy

### Read Scaling (350K QPS)

#### Caching Layer (Redis Cluster)

```text
Cache Strategy: Cache-Aside (Lazy Loading)

On redirect request:
  1. Check Redis: GET short_code
  2. Cache HIT  → return long_url immediately (< 1ms)
  3. Cache MISS → query DB, store in Redis with TTL, return long_url

Cache Key:   "url:{short_code}"
Cache Value: long_url (plain string)
TTL:         24 hours (sliding window on access)

What to cache:
  ✓ short_code → long_url mappings (primary use case)
  ✓ Negative cache: "url:{code}:404" with 5-min TTL (prevent DB hammering)
  ✗ Do NOT cache analytics data (stale, high churn)
  ✗ Do NOT cache user data (security sensitive)

Eviction Policy: allkeys-lru (evict least recently used when memory full)
  - Ensures hot URLs stay in cache
  - Cold URLs naturally evicted

Cache Invalidation:
  - On URL deletion: DEL "url:{short_code}"
  - On URL expiration: Let TTL expire naturally, or proactive DEL
  - On URL update: DEL + re-populate on next request

Redis Cluster Setup:
  - 3 master nodes + 3 replica nodes
  - Consistent hashing for key distribution
  - Each master handles ~1/3 of keyspace
  - Replicas provide read scaling + failover
```

#### Read Replicas

```text
Database Read Replicas:
  - 1 primary (writes only)
  - 3 read replicas (reads only)
  - Replication lag: < 100ms (acceptable for URL lookups)
  - Load balancer distributes reads across replicas

Geographic Distribution:
  - Deploy replicas in US-East, US-West, EU-West, AP-Southeast
  - Route users to nearest replica (GeoDNS)
  - Reduces latency from ~100ms to ~10ms for international users
```

### Write Scaling (3,500 QPS)

```text
Counter Service Scaling:
  - Use range pre-allocation: each Write Service pod claims a range of 1000 IDs
  - Pod uses IDs locally until exhausted, then claims next range
  - Reduces counter service calls by 1000×
  - Counter service: Redis INCRBY 1000 → returns [start, start+999]

Write Service Scaling:
  - Stateless pods → horizontal scaling
  - Each pod holds a pre-allocated ID range in memory
  - No coordination needed between pods during normal operation
```

### CDN Usage

```text
CDN Strategy:
  - Deploy edge nodes in 50+ PoPs globally
  - Cache 301 redirects for popular URLs at edge
  - Cache-Control: max-age=86400 (24 hours) for permanent redirects
  - Bypass CDN for 302 redirects (analytics tracking)
  - CDN handles ~60% of redirect traffic for popular URLs
  - Reduces origin load from 350K to ~140K QPS

CDN Cache Key: full short URL (e.g., https://short.ly/aB3xYz)
CDN Invalidation: On URL deletion, call CDN purge API
```

### Rate Limiting

```text
Per-user rate limits (enforced at API Gateway):
  Free tier:    10 creates/min,  1,000 redirects/min
  Pro tier:     100 creates/min, 10,000 redirects/min
  Enterprise:   Custom limits

Implementation: Token bucket algorithm in Redis
  Key: "ratelimit:{user_id}:{endpoint}"
  INCR + EXPIRE in Lua script (atomic)
```

---

## 8. Bottlenecks & Solutions

### 8.1 Single Point of Failure (SPOF)

| Component | SPOF Risk | Solution |
|---|---|---|
| **Load Balancer** | High | Active-active pair with VIP failover (keepalived) |
| **Redis** | High | Redis Sentinel or Redis Cluster with automatic failover |
| **Counter Service** | High | ZooKeeper ensemble (3-5 nodes) or Redis Cluster |
| **Primary DB** | High | Multi-AZ deployment, automatic failover (< 30s) |
| **DNS** | Medium | Multiple DNS providers, low TTL |
| **Single Region** | High | Multi-region active-active or active-passive |

```text
Multi-Region Architecture:
  Region A (Primary):  US-East-1
  Region B (Secondary): US-West-2
  Region C (DR):        EU-West-1

  - Writes go to primary region, async replicated to others
  - Reads served from nearest region
  - Failover: DNS update + promote secondary to primary (< 5 min RTO)
  - RPO: < 1 minute (async replication lag)
```

### 8.2 Hot URLs (Thundering Herd)

```text
Problem: A viral URL (e.g., tweeted by a celebrity) gets 1M requests/second.
  - Cache miss storm: all requests hit DB simultaneously on first access
  - Single cache key becomes a hotspot

Solutions:

1. Cache Warming:
   - Detect trending URLs via analytics stream
   - Pre-populate cache before traffic spike
   - Use Kafka consumer to watch click velocity

2. Request Coalescing (Cache Stampede Prevention):
   - Use Redis SET NX (set if not exists) with short TTL as a lock
   - First request acquires lock, fetches from DB, populates cache
   - Subsequent requests wait briefly, then read from cache
   - Implementation: Redis SETNX "lock:{short_code}" 1 EX 5

3. Local In-Process Cache:
   - Each Redirect Service pod maintains a small LRU cache (1000 entries)
   - Absorbs repeated requests for same URL within a pod
   - TTL: 60 seconds (short to avoid stale data)
   - Reduces Redis load for ultra-hot URLs

4. CDN for Viral URLs:
   - Automatically cache at CDN edge when click velocity exceeds threshold
   - CDN absorbs 99%+ of traffic for truly viral URLs
```

### 8.3 Database Bottleneck

```text
Problem: Even with caching, cache misses + writes can overwhelm DB.

Solutions:

1. Connection Pooling:
   - PgBouncer (for PostgreSQL) or built-in Cassandra connection pools
   - Limit: 100 connections per DB node
   - Pool size: 10× connection count per app server

2. Write Buffering:
   - Batch analytics writes via Kafka (don't write every click to DB)
   - Buffer click_count updates: flush every 60 seconds or 1000 events
   - Use Redis INCR for real-time count, sync to DB periodically

3. Database Sharding:
   - Shard by short_code (first character → 62 shards, or hash-based)
   - Each shard handles 1/N of the total load
   - Cassandra handles this natively via consistent hashing

4. Read Replica Offloading:
   - All reads go to replicas; primary handles writes only
   - Analytics queries go to dedicated analytics replica (no impact on hot path)

5. Async URL Expiration:
   - Don't check expiration on every read (adds latency)
   - Store expires_at in cache; check in application layer
   - Background job deletes expired records in batches (off-peak hours)
```

### 8.4 Analytics at Scale

```text
Problem: Writing 115,700 analytics events/sec to DB is infeasible.

Solution: Event Streaming Pipeline

  Redirect Service
       │
       ▼ (async, fire-and-forget)
  Kafka Topic: "click-events"
  (Partitioned by short_code, 100 partitions)
       │
       ▼
  Apache Flink / Spark Streaming
  (Aggregates: count by code, country, device per minute)
       │
       ├──► ClickHouse (raw events, queryable)
       └──► Redis (real-time counters: INCR "clicks:{short_code}")

Benefits:
  - Redirect latency unaffected (async write to Kafka < 1ms)
  - Kafka buffers traffic spikes
  - Flink provides real-time aggregations
  - ClickHouse handles complex analytical queries
```

---

## 9. Trade-offs

### 9.1 Consistency vs Availability (CAP Theorem)

```text
For URL Redirects (Read Path):
  Choice: Availability > Consistency

  Rationale: It's better to serve a slightly stale URL (eventual consistency)
  than to return an error. A URL that was deleted 30 seconds ago still
  redirecting is acceptable; a 503 error is not.

  Implementation:
  - Cassandra with consistency level ONE (fastest, eventual consistency)
  - Cache TTL means deleted URLs may still redirect for up to 24 hours
  - Mitigation: On delete, explicitly invalidate cache + CDN

For URL Creation (Write Path):
  Choice: Consistency > Availability

  Rationale: Duplicate short codes would be catastrophic (two URLs sharing
  a code). We must ensure uniqueness even at the cost of occasional write failures.

  Implementation:
  - Cassandra with consistency level QUORUM for writes
  - Unique constraint enforced at DB level
  - Optimistic locking: retry on conflict
```

### 9.2 Custom Aliases

```text
Trade-offs:
  Pro: Better user experience, branding, memorability
  Con:
    - Namespace pollution (reserved words, offensive content)
    - Uneven key distribution (custom keys cluster in certain ranges)
    - Abuse potential (typosquatting: "paypa1" vs "paypal")
    - Harder to shard (can't use hash-based distribution)

Mitigations:
  - Blocklist of reserved/offensive words (maintained manually + ML classifier)
  - Rate limit custom alias creation (Pro/Enterprise feature only)
  - Minimum length: 3 characters
  - Maximum length: 50 characters
  - Allowed characters: [a-zA-Z0-9-_] only
  - Abuse reporting mechanism
```

### 9.3 Analytics Trade-offs

```text
Real-time vs Batch Analytics:
  Real-time (Kafka + Flink):
    Pro: Instant click counts, live dashboards
    Con: Complex infrastructure, higher cost, eventual consistency in counts

  Batch (nightly Spark jobs):
    Pro: Simple, accurate, cheap
    Con: 24-hour delay in analytics data

Recommendation: Hybrid approach
  - Real-time: click counts (Redis INCR, ~1 second lag)
  - Near-real-time: geographic/device breakdown (Flink, ~1 minute lag)
  - Historical: detailed reports (ClickHouse, queryable at any time)

Privacy Trade-offs:
  - Storing IP addresses: enables geo-analytics but raises GDPR concerns
  - Solution: Hash IP addresses (SHA256 + salt) for uniqueness counting
  - Store only country/city (derived from IP, then discard IP)
  - Comply with GDPR right-to-erasure: delete user's click events on request

Storage Trade-offs:
  - Full event log: 115,700 events/sec × 200 bytes = 2 TB/day
  - Aggregated only: ~1 GB/day (99.95% storage reduction)
  - Recommendation: Keep raw events for 30 days, aggregated forever
```

### 9.4 URL Deduplication

```text
Should two users shortening the same URL get the same short code?

Option A: Deduplication (same code for same URL)
  Pro: Saves storage, simpler analytics
  Con: User A can see User B's click analytics; privacy violation
       User A deletes URL → User B's link breaks

Option B: No deduplication (unique code per user per URL)
  Pro: Complete isolation between users
  Con: Storage waste (multiple records for same long URL)

Recommendation: No deduplication by default
  - Each user gets their own short code for their own URL
  - Optional: Same user shortening same URL twice gets same code (idempotent)
  - Implementation: Unique index on (user_id, long_url_hash)
```

---

## 10. Interview Discussion Points

### Follow-up Questions Interviewers Ask

#### On Capacity Estimation
- *"What if traffic is 10× your estimate?"*
  → Horizontal scaling of stateless services; Cassandra scales linearly; Redis cluster expansion.
- *"How would you handle a sudden 100× traffic spike (Super Bowl ad)?*
  → Auto-scaling groups with pre-warming; CDN absorbs most traffic; circuit breakers prevent cascade failures.

#### On Short Code Generation
- *"What's the probability of collision with your hash approach?"*
  → Birthday paradox: with 3.5T possible codes and 182.5B URLs over 5 years, collision probability ≈ 1 - e^(-n²/2m) ≈ 1 - e^(-0.0024) ≈ 0.24%. Mitigated by retry logic.
- *"Why Base62 and not Base64?"*
  → Base64 uses `+` and `/` which are not URL-safe without encoding. Base62 uses only alphanumeric characters.
- *"How do you prevent the counter from being a bottleneck?"*
  → Range pre-allocation: each server claims 1000 IDs at once, reducing counter service calls by 1000×.

#### On Caching
- *"What happens when Redis goes down?"*
  → Requests fall through to DB. With Redis Sentinel, failover in < 30 seconds. During outage, DB handles ~350K QPS — need read replicas to absorb this.
- *"How do you handle cache invalidation for deleted URLs?"*
  → Explicit DEL on delete + CDN purge API call. Accept up to 24-hour stale window for non-deleted URLs.

#### On Database
- *"Why not just use a relational database?"*
  → At 350K reads/sec, a single PostgreSQL instance maxes out at ~50K QPS. Would need complex sharding. Cassandra scales horizontally with simple configuration.
- *"How do you handle the case where a user wants to see all their URLs?"*
  → Secondary index on user_id in Cassandra (or materialized view). Paginated API to avoid large result sets.

#### On Scaling
- *"How would you design this for 1 billion DAU?"*
  → Multi-region active-active; 10× more cache nodes; Cassandra with 100+ nodes; dedicated analytics cluster; edge computing for redirects.
- *"How do you prevent abuse (spam/phishing)?*
  → URL scanning (Google Safe Browsing API); rate limiting per IP/user; ML classifier for malicious URLs; CAPTCHA for anonymous users; abuse reporting.

---

### Common Mistakes Candidates Make

#### ❌ Mistake 1: Ignoring the Read:Write Ratio
```text
Wrong: Designing write-heavy infrastructure for a read-heavy system.
Right: Optimize for reads (caching, read replicas, CDN) since reads are 100× writes.
```

#### ❌ Mistake 2: Using SQL Without Justification
```text
Wrong: "I'll use MySQL because I know it."
Right: Justify NoSQL for the URL store (simple key-value, massive scale)
       and SQL for user data (ACID, complex queries).
```

#### ❌ Mistake 3: Forgetting Cache Invalidation
```text
Wrong: Only discussing cache population, not invalidation.
Right: Discuss what happens on URL deletion, expiration, and update.
       Mention the cache invalidation problem and your TTL strategy.
```

#### ❌ Mistake 4: Not Discussing 301 vs 302
```text
Wrong: Just saying "redirect the user."
Right: Discuss the trade-off: 301 (cached, no analytics) vs 302 (uncached, analytics).
       This shows depth of HTTP knowledge.
```

#### ❌ Mistake 5: Ignoring Security
```text
Wrong: Not mentioning abuse prevention.
Right: Discuss rate limiting, URL scanning, custom alias validation,
       and preventing enumeration attacks.
```

#### ❌ Mistake 6: Underestimating Storage
```text
Wrong: "We just store the URL mapping, it's tiny."
Right: 100M URLs/day × 300 bytes × 365 × 5 years = 54.75 TB.
       Always do the math and account for replication.
```

#### ❌ Mistake 7: Single Region Design
```text
Wrong: Designing everything in one data center.
Right: Discuss multi-region for availability and latency.
       Mention the consistency trade-offs of cross-region replication.
```

#### ❌ Mistake 8: Synchronous Analytics
```text
Wrong: Writing analytics to DB on every redirect (blocks the hot path).
Right: Fire-and-forget to Kafka; process asynchronously.
       Redirect latency must not depend on analytics write success.
```

#### ❌ Mistake 9: Not Handling Expiration Efficiently
```text
Wrong: Checking expiration on every DB read (adds latency + DB load).
Right: Store expiration in cache; check in application layer.
       Background job for cleanup; return 410 Gone for expired URLs.
```

#### ❌ Mistake 10: Forgetting the ID Generator is a SPOF
```text
Wrong: "We'll use a single counter in Redis."
Right: Discuss range pre-allocation, ZooKeeper ensemble, or Snowflake IDs
       to eliminate the counter as a single point of failure.
```

---

### Key Numbers to Memorize

| Metric | Value |
|---|---|
| Base62 7-char combinations | 62^7 ≈ 3.5 trillion |
| Target read QPS | ~350,000/sec (peak) |
| Target write QPS | ~3,500/sec (peak) |
| Storage (5 years) | ~55 TB raw, ~165 TB with replication |
| Cache size needed | ~6 GB/day working set |
| Redis throughput | ~100K-500K ops/sec per node |
| Cassandra throughput | ~100K-500K ops/sec per node |
| P99 redirect latency target | < 50ms |
| Cache hit rate target | > 99% |

---

### System Design Checklist

- [ ] Clarified functional and non-functional requirements
- [ ] Estimated DAU, QPS (read + write), storage, bandwidth
- [ ] Designed REST API with request/response examples
- [ ] Drew high-level architecture diagram
- [ ] Chose database with justification (SQL vs NoSQL)
- [ ] Explained short code generation algorithm
- [ ] Discussed collision handling
- [ ] Designed caching strategy (what, where, TTL, eviction, invalidation)
- [ ] Addressed single points of failure
- [ ] Discussed hot URL problem and thundering herd
- [ ] Explained analytics pipeline (async, not on hot path)
- [ ] Discussed 301 vs 302 trade-off
- [ ] Mentioned rate limiting and abuse prevention
- [ ] Discussed multi-region deployment
- [ ] Identified key trade-offs (consistency vs availability, etc.)

---

*Document prepared for FAANG-level system design interviews.*
*Last updated: 2024*
