# System Design: News Feed

> **Scope:** A scalable news feed system similar to Facebook/Twitter — users can post content, follow others, and see a personalized, ranked feed of posts from people they follow.

---

## 1. Requirements

### Functional Requirements

1. **Post Creation** — Users can create posts (text, images, videos, links).
2. **Follow/Unfollow** — Users can follow/unfollow other users.
3. **Feed Retrieval** — Users can fetch a paginated, personalized feed of posts from people they follow.
4. **Like & Comment** — Users can like and comment on posts.
5. **Feed Ranking** — Feed is ranked (not purely chronological) based on relevance signals.
6. **Notifications** — Users receive notifications for likes, comments, and new followers (out of scope for deep dive, but acknowledged).
7. **Media Support** — Posts can contain images and videos.

### Non-Functional Requirements

| Property | Target |
|---|---|
| **Availability** | 99.99% uptime (< 52 min downtime/year) |
| **Latency** | Feed load < 200ms (p99), post creation < 500ms |
| **Consistency** | Eventual consistency acceptable for feed; strong consistency for post creation |
| **Scalability** | Support 500M DAU, 10B feed reads/day |
| **Durability** | Posts must never be lost (durable writes) |
| **Read-heavy** | Read:Write ratio ≈ 100:1 |

---

## 2. Capacity Estimation

### Users & Activity

```text
Daily Active Users (DAU):          500 million
Posts created per day:             50 million     (1 in 10 users posts daily)
Average post size (text):          ~500 bytes
Average image size:                ~1 MB
Average video size:                ~50 MB
% posts with images:               30%
% posts with videos:               10%

Feed reads per day:                10 billion     (20 reads/user/day)
Likes per day:                     2 billion
Comments per day:                  500 million
```

### Storage Estimation

```text
Text storage per day:
  50M posts × 500 bytes = 25 GB/day

Image storage per day:
  50M × 30% × 1 MB = 15 TB/day

Video storage per day:
  50M × 10% × 50 MB = 250 TB/day

Total media storage per day:       ~265 TB/day
Total media storage per year:      ~97 PB/year

Post metadata (DB) per day:
  50M × 1 KB (metadata row) = 50 GB/day
```

### Throughput Estimation

```text
Post writes:
  50M / 86,400s ≈ 580 writes/sec (avg), ~5,800 writes/sec (peak 10x)

Feed reads:
  10B / 86,400s ≈ 115,000 reads/sec (avg), ~1.15M reads/sec (peak)

Fan-out writes (push model):
  Avg followers per user: 200
  580 posts/sec × 200 = 116,000 fan-out writes/sec (avg)
  Peak: ~1.16M fan-out writes/sec
```

### Bandwidth Estimation

```text
Feed reads (text only):
  115,000 reads/sec × 20 posts × 500 bytes = ~1.15 GB/s

Feed reads (with media thumbnails):
  115,000 reads/sec × 20 posts × 50 KB (thumbnail) = ~115 GB/s
  → Offloaded to CDN
```

---

## 3. API Design

### 3.1 Post Creation

```text
POST /v1/posts
Authorization: Bearer <token>

Request Body:
{
  "content":    "string (max 2000 chars)",
  "media_ids":  ["uuid", ...],          // pre-uploaded media IDs
  "visibility": "public | friends | private",
  "location":   { "lat": float, "lng": float }  // optional
}

Response 201:
{
  "post_id":    "uuid",
  "author_id":  "uuid",
  "created_at": "ISO8601",
  "status":     "published"
}
```

**Media Upload Flow (separate):**
```text
POST /v1/media/upload-url
→ Returns a pre-signed S3 URL
→ Client uploads directly to S3
→ Client sends media_id in post creation
```

### 3.2 Feed Retrieval

```text
GET /v1/feed?cursor=<opaque_cursor>&limit=20&feed_type=home
Authorization: Bearer <token>

Response 200:
{
  "posts": [
    {
      "post_id":       "uuid",
      "author": {
        "user_id":     "uuid",
        "username":    "string",
        "avatar_url":  "string"
      },
      "content":       "string",
      "media_urls":    ["string", ...],
      "like_count":    integer,
      "comment_count": integer,
      "share_count":   integer,
      "created_at":    "ISO8601",
      "rank_score":    float,           // internal, may be omitted
      "viewer_liked":  boolean
    }
  ],
  "next_cursor": "opaque_string",       // null if no more results
  "has_more":    boolean
}
```

> **Cursor-based pagination** is preferred over offset-based to avoid the "moving window" problem where new posts shift offsets.

### 3.3 Like a Post

```text
POST /v1/posts/{post_id}/likes
Authorization: Bearer <token>

Response 200:
{
  "post_id":    "uuid",
  "like_count": integer,
  "liked":      true
}

DELETE /v1/posts/{post_id}/likes
→ Unlike a post
```

### 3.4 Comment on a Post

```text
POST /v1/posts/{post_id}/comments
Authorization: Bearer <token>

Request Body:
{
  "content":    "string (max 1000 chars)",
  "parent_id":  "uuid | null"           // for nested replies
}

Response 201:
{
  "comment_id": "uuid",
  "post_id":    "uuid",
  "author_id":  "uuid",
  "content":    "string",
  "created_at": "ISO8601"
}
```

### 3.5 Follow / Unfollow

```text
POST   /v1/users/{user_id}/follow    → Follow a user
DELETE /v1/users/{user_id}/follow    → Unfollow a user

Response 200:
{
  "follower_id":  "uuid",
  "followee_id":  "uuid",
  "status":       "following | unfollowed"
}
```

---

## 4. High-Level Architecture

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                              CLIENTS                                        │
│              (Mobile App / Web Browser / Third-party API)                   │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │ HTTPS
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                           CDN (CloudFront / Akamai)                         │
│              Static assets, media thumbnails, cached feed responses         │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │
                               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                        API GATEWAY / LOAD BALANCER                          │
│              Rate limiting, Auth token validation, SSL termination          │
│              Routing to microservices                                        │
└────┬──────────────┬──────────────┬──────────────┬───────────────────────────┘
     │              │              │              │
     ▼              ▼              ▼              ▼
┌─────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐
│  Post   │  │  Feed    │  │  User    │  │  Media       │
│ Service │  │ Service  │  │ Service  │  │  Service     │
│         │  │          │  │          │  │              │
│ Create  │  │ Generate │  │ Follow/  │  │ Upload/      │
│ Delete  │  │ Retrieve │  │ Unfollow │  │ Transcode    │
│ Edit    │  │ Rank     │  │ Profile  │  │              │
└────┬────┘  └────┬─────┘  └────┬─────┘  └──────┬───────┘
     │            │             │               │
     ▼            ▼             ▼               ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         MESSAGE QUEUE (Kafka)                               │
│   Topics: post.created, post.liked, user.followed, feed.fanout              │
└──────────────────────────────┬──────────────────────────────────────────────┘
                               │
              ┌────────────────┼────────────────┐
              ▼                ▼                ▼
       ┌────────────┐  ┌─────────────┐  ┌──────────────┐
       │  Fan-out   │  │Notification │  │  Analytics   │
       │  Worker    │  │  Worker     │  │  Worker      │
       │  Service   │  │             │  │              │
       └─────┬──────┘  └─────────────┘  └──────────────┘
             │
             ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         DATA STORES                                         │
│                                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌────────────────┐  │
│  │  PostgreSQL  │  │    Redis     │  │  Cassandra   │  │   S3 / Blob    │  │
│  │  (Users,     │  │  (Feed       │  │  (Feed       │  │   Storage      │  │
│  │   Posts,     │  │   Cache,     │  │   Timeline,  │  │   (Images,     │  │
│  │   Follows)   │  │   Sessions,  │  │   Activity   │  │    Videos)     │  │
│  │              │  │   Counters)  │  │   Log)       │  │                │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  └────────────────┘  │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Service Responsibilities

| Service | Responsibility |
|---|---|
| **Post Service** | CRUD for posts, triggers `post.created` event |
| **Feed Service** | Reads pre-computed feed from cache/Cassandra, applies ranking |
| **User Service** | User profiles, follow graph management |
| **Media Service** | Generates pre-signed upload URLs, triggers transcoding |
| **Fan-out Worker** | Consumes `post.created`, writes to followers' feed timelines |
| **Notification Worker** | Sends push/email notifications |

---

## 5. Feed Generation Approaches

### 5.1 Pull Model (Fan-out on Read)

**How it works:**
When a user requests their feed, the system:
1. Fetches the list of users they follow (from Follow table)
2. Queries the Post table for recent posts from each followee
3. Merges, sorts, and ranks the results in real-time

```text
User requests feed
       │
       ▼
Feed Service
       │
       ├── Get followees (User Service / Follow DB)
       │
       ├── Fetch recent posts for each followee (Post DB)
       │
       └── Merge + Rank → Return feed
```

**Pros:**
- No storage overhead — no pre-computed feed tables
- Always fresh — no staleness
- Simple write path (just write the post once)

**Cons:**
- High read latency — N queries for N followees (fan-out on read)
- Expensive for users with many followees (e.g., following 5,000 accounts)
- Hard to rank without fetching large amounts of data

**Best for:** Low-follower-count users, small-scale systems

---

### 5.2 Push Model (Fan-out on Write)

**How it works:**
When a user creates a post, the system:
1. Writes the post to the Post table
2. Asynchronously fans out the post ID to every follower's feed timeline

```text
User creates post
       │
       ▼
Post Service → Kafka (post.created)
                       │
                       ▼
               Fan-out Worker
                       │
                       ├── Get all followers (Follow DB)
                       │
                       └── Write post_id to each follower's
                           feed timeline (Cassandra/Redis)

User requests feed
       │
       ▼
Feed Service → Read pre-computed feed → Return (fast!)
```

**Feed Timeline Table (Cassandra):**
```text
feed_timeline:
  user_id    (partition key)
  post_id    (clustering key, DESC)
  score      (ranking score)
  created_at
```

**Pros:**
- Very fast feed reads — O(1) lookup from pre-computed timeline
- Feed is already assembled; just paginate and return
- Scales read path easily

**Cons:**
- **Celebrity Problem** — A user with 10M followers creates a post → 10M writes immediately
- Storage amplification — same post_id stored in millions of timelines
- Feed can be stale if fan-out is slow (eventual consistency)
- Wasted writes for inactive users

**Best for:** Most users with moderate follower counts

---

### 5.3 Hybrid Model (Recommended for Production)

**The Celebrity Problem Solution:**

Classify users into two tiers:
- **Regular users** (< 10,000 followers): Use **push model** — fan-out on write
- **Celebrity users** (≥ 10,000 followers): Use **pull model** — fan-out on read

```text
User requests feed
       │
       ▼
Feed Service
       │
       ├── Read pre-computed feed from timeline (push model posts)
       │
       ├── Identify celebrities the user follows
       │
       ├── Fetch recent posts from celebrity accounts (pull)
       │
       └── Merge + Rank → Return unified feed
```

**Threshold tuning:**
- The celebrity threshold (e.g., 10K followers) is tunable
- Can be dynamic: if fan-out queue depth spikes, temporarily raise threshold
- Inactive users' timelines can be skipped (don't fan-out to users inactive > 30 days)

**Additional optimizations:**
- **Lazy fan-out:** Only fan-out to online/recently-active users; pull for the rest on demand
- **Batch fan-out:** Group fan-out writes into batches to reduce DB pressure
- **Priority queues:** High-engagement posts get priority fan-out

---

### 5.4 When to Use Each

| Scenario | Recommended Model |
|---|---|
| Small social network (< 1M users) | Pull (simpler) |
| Most users have < 1K followers | Push |
| Celebrity accounts (millions of followers) | Pull (hybrid) |
| Real-time feed freshness critical | Pull or Hybrid |
| Storage cost is a concern | Pull |
| Read latency is the top priority | Push |
| Mixed workload (production FAANG) | **Hybrid** |

---

## 6. Database Design

### 6.1 Schema

#### Users Table (PostgreSQL)
```sql
CREATE TABLE users (
    user_id       UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username      VARCHAR(50) UNIQUE NOT NULL,
    email         VARCHAR(255) UNIQUE NOT NULL,
    display_name  VARCHAR(100),
    bio           TEXT,
    avatar_url    VARCHAR(500),
    follower_count INT DEFAULT 0,
    following_count INT DEFAULT 0,
    is_celebrity  BOOLEAN DEFAULT FALSE,   -- cached flag for hybrid model
    created_at    TIMESTAMP DEFAULT NOW(),
    updated_at    TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_username ON users(username);
```

#### Posts Table (PostgreSQL)
```sql
CREATE TABLE posts (
    post_id       UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    author_id     UUID NOT NULL REFERENCES users(user_id),
    content       TEXT,
    media_urls    JSONB,                   -- ["url1", "url2"]
    visibility    VARCHAR(20) DEFAULT 'public',
    like_count    INT DEFAULT 0,
    comment_count INT DEFAULT 0,
    share_count   INT DEFAULT 0,
    is_deleted    BOOLEAN DEFAULT FALSE,
    created_at    TIMESTAMP DEFAULT NOW(),
    updated_at    TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_posts_author_created ON posts(author_id, created_at DESC);
CREATE INDEX idx_posts_created ON posts(created_at DESC);
```

#### Follows Table (PostgreSQL)
```sql
CREATE TABLE follows (
    follower_id   UUID NOT NULL REFERENCES users(user_id),
    followee_id   UUID NOT NULL REFERENCES users(user_id),
    created_at    TIMESTAMP DEFAULT NOW(),
    PRIMARY KEY (follower_id, followee_id)
);

-- Efficiently find: "who does user X follow?"
CREATE INDEX idx_follows_follower ON follows(follower_id);

-- Efficiently find: "who follows user X?" (for fan-out)
CREATE INDEX idx_follows_followee ON follows(followee_id);
```

#### Likes Table (PostgreSQL)
```sql
CREATE TABLE likes (
    user_id    UUID NOT NULL REFERENCES users(user_id),
    post_id    UUID NOT NULL REFERENCES posts(post_id),
    created_at TIMESTAMP DEFAULT NOW(),
    PRIMARY KEY (user_id, post_id)
);

CREATE INDEX idx_likes_post ON likes(post_id);
```

#### Comments Table (PostgreSQL)
```sql
CREATE TABLE comments (
    comment_id  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    post_id     UUID NOT NULL REFERENCES posts(post_id),
    author_id   UUID NOT NULL REFERENCES users(user_id),
    parent_id   UUID REFERENCES comments(comment_id),  -- for threading
    content     TEXT NOT NULL,
    like_count  INT DEFAULT 0,
    is_deleted  BOOLEAN DEFAULT FALSE,
    created_at  TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_comments_post ON comments(post_id, created_at DESC);
```

#### Feed Timeline Table (Cassandra — for push model)
```text
CREATE TABLE feed_timeline (
    user_id    UUID,
    score      DOUBLE,          -- ranking score (higher = more relevant)
    post_id    UUID,
    author_id  UUID,
    created_at TIMESTAMP,
    PRIMARY KEY (user_id, score, post_id)
) WITH CLUSTERING ORDER BY (score DESC, post_id DESC)
  AND default_time_to_live = 604800;  -- 7-day TTL
```

> **Why Cassandra for feed timeline?**
> - Write-heavy workload (fan-out writes)
> - Partition by `user_id` → all of a user's feed on one node
> - Excellent sequential read performance for paginated feed
> - Built-in TTL to auto-expire old feed entries
> - Linear horizontal scalability

---

### 6.2 Database Choices & Justification

| Store | Technology | Justification |
|---|---|---|
| **User/Post/Follow data** | PostgreSQL | ACID transactions, complex joins, strong consistency for social graph |
| **Feed Timeline** | Apache Cassandra | High write throughput for fan-out, partition by user_id, TTL support |
| **Feed Cache** | Redis (sorted sets) | Sub-millisecond reads, sorted set for ranked feed, TTL eviction |
| **Session/Auth** | Redis | Fast key-value lookups for token validation |
| **Media Storage** | AWS S3 / GCS | Infinitely scalable blob storage, CDN integration |
| **Search** | Elasticsearch | Full-text search on posts, user discovery |
| **Analytics** | Apache Kafka + ClickHouse | Event streaming, OLAP queries on engagement data |

---

## 7. Caching Strategy

### 7.1 What to Cache

#### Feed Cache (Redis Sorted Sets)
```text
Key:   feed:{user_id}
Type:  Sorted Set
Score: ranking_score (float)
Value: post_id

TTL:   10 minutes (active users), 1 hour (less active)

Operations:
  ZADD feed:{user_id} {score} {post_id}   → Add post to feed
  ZREVRANGE feed:{user_id} 0 19           → Get top 20 posts
  ZREMRANGEBYRANK feed:{user_id} 200 -1   → Trim to 200 entries
```

#### Post Data Cache (Redis Hash)
```text
Key:   post:{post_id}
Type:  Hash
TTL:   1 hour

Fields:
  author_id, content, media_urls, like_count,
  comment_count, share_count, created_at

Invalidation: On post update/delete, on like/comment count change
```

#### User Profile Cache (Redis Hash)
```text
Key:   user:{user_id}
Type:  Hash
TTL:   5 minutes

Fields:
  username, display_name, avatar_url, follower_count,
  following_count, is_celebrity

Invalidation: On profile update, on follow/unfollow
```

#### Follow Graph Cache (Redis Set)
```text
Key:   following:{user_id}    → Set of user_ids this user follows
Key:   followers:{user_id}    → Set of user_ids following this user
TTL:   30 minutes

Used by: Fan-out worker to get follower list without DB query
```

#### Counter Cache (Redis)
```text
Key:   likes:{post_id}        → Integer counter
Key:   comments:{post_id}     → Integer counter

Strategy: Increment in Redis, async flush to DB every 30 seconds
          (write-behind caching for high-frequency counters)
```

### 7.2 Cache Invalidation Strategies

| Strategy | Use Case | Mechanism |
|---|---|---|
| **TTL-based expiry** | Feed cache, user profiles | Set TTL on write; stale data auto-expires |
| **Write-through** | Post data | Write to cache and DB simultaneously on post creation |
| **Write-behind (async)** | Like/comment counters | Write to cache immediately, flush to DB periodically |
| **Cache-aside (lazy)** | User profiles | Read from DB on cache miss, populate cache |
| **Event-driven invalidation** | Follow graph | Kafka event triggers cache delete on follow/unfollow |

### 7.3 Cache Sizing

```text
Feed cache per user:
  200 post_ids × 16 bytes (UUID) = 3.2 KB/user

Active users in cache (10% of DAU):
  50M users × 3.2 KB = 160 GB

Post cache:
  50M posts/day × 1 KB = 50 GB/day (with TTL, steady state ~500 GB)

Total Redis cluster: ~1-2 TB (distributed across Redis Cluster nodes)
```

---

## 8. Ranking Algorithm

### 8.1 Chronological vs. Ranked Feed

| Approach | Pros | Cons |
|---|---|---|
| **Chronological** | Simple, predictable, no filter bubble | Misses relevant content, high-volume followees dominate |
| **Ranked** | Surfaces most relevant content, better engagement | Complex, opaque, potential filter bubble |

**Production systems (Facebook, Twitter, Instagram) use ranked feeds** with chronological as an optional toggle.

---

### 8.2 Ranking Signals

#### Primary Signals

```text
rank_score = w1 × recency_score
           + w2 × engagement_score
           + w3 × relationship_score
           + w4 × content_affinity_score
           + w5 × diversity_penalty
```

#### 1. Recency Score
```text
recency_score = exp(-λ × age_in_hours)

λ = decay constant (e.g., 0.1 → half-life ≈ 7 hours)

Examples:
  0 hours old  → score = 1.0
  7 hours old  → score = 0.5
  24 hours old → score = 0.09
  72 hours old → score = 0.001
```

#### 2. Engagement Score
```text
engagement_score = (likes × 1.0 + comments × 2.0 + shares × 3.0)
                   / (1 + age_in_hours)^gravity

gravity = 1.8  (controls how fast engagement decays with age)

Rationale:
  - Comments weighted higher than likes (more intent)
  - Shares weighted highest (strongest signal of value)
  - Normalized by age to prevent old viral posts dominating
```

#### 3. Relationship Strength Score
```text
relationship_score = f(interaction_history)

Factors:
  - How often viewer likes/comments on author's posts
  - How recently viewer interacted with author
  - Whether author is a close friend (mutual follow)
  - Whether viewer has searched for author

Score range: [0.0, 1.0]
  0.0 = no prior interaction
  1.0 = frequent mutual interaction
```

#### 4. Content Affinity Score
```text
content_affinity_score = cosine_similarity(
    user_interest_vector,
    post_topic_vector
)

User interest vector: derived from past engagement history
Post topic vector: derived from NLP topic modeling on post content

Topics: sports, politics, tech, entertainment, food, travel, etc.
```

#### 5. Diversity Penalty
```text
diversity_penalty = -α × consecutive_posts_from_same_author

Prevents feed from being dominated by one prolific author.
α = 0.1 per consecutive post from same author
```

---

### 8.3 Ranking Pipeline

```text
1. CANDIDATE GENERATION
   ├── Pull top 500 post_ids from pre-computed feed timeline
   └── Add recent celebrity posts (pull model)

2. FEATURE EXTRACTION (parallel)
   ├── Fetch post metadata (from cache)
   ├── Compute recency scores
   ├── Fetch engagement counts (from Redis counters)
   └── Fetch user relationship scores (from ML feature store)

3. SCORING
   └── Apply ranking formula to each candidate post

4. FILTERING
   ├── Remove already-seen posts (bloom filter per user)
   ├── Remove blocked/muted users' posts
   └── Apply content safety filters

5. DIVERSITY RERANKING
   └── Interleave posts from different authors

6. RETURN TOP 20
   └── Paginate with cursor
```

---

## 9. Scaling Strategy

### 9.1 Sharding Strategy

#### Post Table Sharding
```text
Shard key: author_id (hash-based)

Rationale:
  - All posts by a user land on the same shard
  - Efficient "get all posts by user" queries
  - Even distribution (assuming uniform user activity)

Number of shards: Start with 16, scale to 256+
Shard routing: Consistent hashing ring (minimizes resharding impact)
```

#### Follow Table Sharding
```text
Shard key: follower_id

Rationale:
  - "Who does user X follow?" is the most common query
  - All follow relationships for a user on one shard

Alternative: Dual-write (shard by both follower_id and followee_id)
  - Enables efficient "who follows user X?" without cross-shard scatter
  - 2× storage cost, but eliminates fan-out scatter queries
```

#### Feed Timeline Sharding (Cassandra)
```text
Partition key: user_id

Cassandra automatically distributes partitions across nodes.
Each user's feed is a single partition → no cross-node reads.

Hot partition mitigation:
  - Celebrity users' timelines are NOT stored (hybrid model)
  - Inactive users' timelines expire via TTL
```

### 9.2 Read Replicas

```text
PostgreSQL Setup:
  ┌─────────────────┐
  │  Primary (RW)   │ ← All writes go here
  └────────┬────────┘
           │ Replication (async, < 100ms lag)
    ┌──────┴──────┐
    ▼             ▼
┌────────┐   ┌────────┐
│Replica │   │Replica │  ← All reads go here
│  (RO)  │   │  (RO)  │
└────────┘   └────────┘

Read routing:
  - Feed reads → Read replicas
  - Post creation → Primary
  - Follow/unfollow → Primary (then async replicate)

Replication lag handling:
  - After a user creates a post, route their own feed reads
    to primary for 5 seconds (read-your-writes consistency)
  - Use session stickiness or version tokens
```

### 9.3 CDN for Media

```text
Media Delivery Architecture:

User uploads image
       │
       ▼
Pre-signed S3 URL → Direct upload to S3 (bypasses app servers)
       │
       ▼
S3 triggers Lambda → Generate thumbnails (multiple sizes)
       │
       ▼
Thumbnails stored in S3 → CloudFront CDN distribution

User requests feed with images:
  App returns CDN URLs (not S3 URLs directly)
  CDN serves from edge cache (< 10ms globally)
  Cache-Control: max-age=31536000 (1 year, immutable content)

CDN Strategy:
  - Images: Immutable (content-addressed URLs with hash)
  - Videos: Adaptive bitrate streaming (HLS/DASH) via CDN
  - Profile avatars: Short TTL (1 hour) to reflect updates
```

### 9.4 Horizontal Scaling

```text
Service Scaling:
  ┌─────────────────────────────────────────────────────┐
  │ Service          │ Scaling Strategy                  │
  ├─────────────────────────────────────────────────────┤
  │ API Gateway      │ Stateless, auto-scale on CPU/RPS  │
  │ Post Service     │ Stateless, horizontal scale       │
  │ Feed Service     │ Stateless, horizontal scale       │
  │ Fan-out Worker   │ Scale by Kafka partition count    │
  │ Redis            │ Redis Cluster (16-64 shards)      │
  │ Cassandra        │ Add nodes, auto-rebalance         │
  │ PostgreSQL       │ Read replicas + connection pool   │
  └─────────────────────────────────────────────────────┘

Kafka Partitioning:
  Topic: post.created
  Partition key: author_id
  Partitions: 256 (allows 256 parallel fan-out workers)
  Retention: 7 days
```

### 9.5 Rate Limiting

```text
Limits (per user):
  - Post creation:    10 posts/minute
  - Feed reads:       60 reads/minute
  - Likes:            100 likes/minute
  - API calls:        1000 requests/minute

Implementation:
  - Token bucket algorithm in Redis
  - Key: ratelimit:{user_id}:{action}
  - Sliding window counter
  - Return 429 Too Many Requests with Retry-After header
```

---

## 10. Trade-offs

### 10.1 Consistency vs. Latency

| Decision | Trade-off | Choice |
|---|---|---|
| **Feed freshness** | Strong consistency (always latest) vs. low latency (cached) | **Eventual consistency** — 10-min cache TTL acceptable |
| **Like counts** | Exact counts (DB reads) vs. approximate (Redis counters) | **Approximate** — Redis counters, flush every 30s |
| **Follow graph** | Immediate consistency vs. cached graph | **Cached** — 30-min TTL, stale follow graph acceptable |
| **Post visibility** | Immediate fan-out vs. async fan-out | **Async** — post appears in feeds within seconds, not milliseconds |
| **Read-your-writes** | Route to primary (slow) vs. replica (fast, stale) | **Hybrid** — primary for 5s after write, then replica |

### 10.2 Storage Cost of Fan-out on Write

```text
Problem:
  User with 10M followers posts → 10M rows written to feed_timeline

Storage calculation:
  10M followers × 50 bytes per feed entry = 500 MB per celebrity post
  Top 1000 celebrities × 10 posts/day = 5 TB/day just for celebrity fan-out

Mitigation strategies:
  1. Hybrid model — don't fan-out for celebrities (saves ~80% storage)
  2. TTL on feed entries — 7-day TTL auto-expires old entries
  3. Store only post_id (not full post) — 16 bytes vs. 500 bytes
  4. Skip inactive users — don't fan-out to users inactive > 30 days
  5. Compress feed entries — use integer IDs instead of UUIDs where possible

With mitigations:
  Regular users (< 10K followers): Fan-out on write
  Celebrity users (≥ 10K followers): Fan-out on read (hybrid)
  Inactive users: Skipped from fan-out

  Estimated storage reduction: 90%+ vs. naive push model
```

### 10.3 Fan-out Latency vs. Feed Freshness

```text
Push model fan-out time:
  User with 1M followers:
    1M writes / 100K writes/sec = 10 seconds to complete fan-out

  During fan-out, some followers see the post, others don't.
  This is acceptable (eventual consistency).

Mitigation:
  - Priority queue: Fan-out to online users first
  - Parallel fan-out workers (scale Kafka consumers)
  - Batch writes to Cassandra (reduce round trips)
```

### 10.4 Hot Spots

```text
Problem: A viral post gets millions of likes/comments simultaneously
         → Hot partition in DB

Solutions:
  1. Counter sharding: Split like_count across N shards, aggregate on read
  2. Redis as write buffer: All increments go to Redis, periodic DB flush
  3. Approximate counting: HyperLogLog for unique viewers
  4. Read from cache: Never read counters from DB directly
```

---

## 11. Interview Discussion Points

### 11.1 Key Design Decisions to Justify

**Q: Why Cassandra for feed timeline instead of Redis?**
> Redis is great for hot feed cache (top 200 posts per user), but storing the full feed timeline for 500M users in Redis would require ~160 TB of RAM — prohibitively expensive. Cassandra provides disk-based storage with excellent write throughput and partition-by-user-id semantics, making it ideal for the durable feed timeline. Redis sits in front of Cassandra as a cache layer.

**Q: How do you handle the celebrity problem?**
> We use a hybrid model: users with fewer than 10,000 followers use fan-out on write (push model), while celebrity accounts use fan-out on read (pull model). When a user requests their feed, we merge their pre-computed timeline (push posts) with real-time fetches from celebrity accounts they follow (pull posts), then rank the combined set. The celebrity threshold is configurable and can be adjusted dynamically based on system load.

**Q: How do you ensure a user sees their own post immediately after creating it?**
> We implement read-your-writes consistency by routing the post author's feed reads to the primary database (or their own feed cache) for a short window (5 seconds) after post creation. We can use a version token or session cookie to track this. After the window, reads fall back to replicas/cache.

**Q: How do you rank the feed without making it too slow?**
> Ranking happens in two stages: (1) offline/near-real-time feature computation (relationship scores, user interest vectors) stored in a feature store, and (2) online scoring at request time using pre-computed features. The scoring itself is a simple weighted sum — no heavy ML inference at request time. For ML-based ranking (like Facebook's), we use a two-tower model with approximate nearest neighbor search for candidate retrieval, followed by a lightweight ranker.

**Q: How do you handle feed pagination?**
> We use cursor-based pagination instead of offset-based. The cursor encodes the last seen `(score, post_id)` tuple. This avoids the "shifting window" problem where new posts inserted at the top would cause offset-based pagination to skip or repeat posts. The cursor is opaque to the client (base64-encoded).

**Q: What happens when a user unfollows someone?**
> For the push model: we don't immediately remove the unfollowed user's posts from the feed timeline (too expensive). Instead, we filter them out at read time by checking the current follow graph. The feed timeline entries expire via TTL anyway. For the pull model: the follow graph update is immediate, so the next feed fetch naturally excludes the unfollowed user.

---

### 11.2 Failure Scenarios & Mitigations

| Failure | Impact | Mitigation |
|---|---|---|
| **Fan-out worker crashes** | Feed updates delayed | Kafka retains messages; worker restarts and resumes from last offset |
| **Redis cache failure** | Feed reads hit Cassandra/DB directly | Graceful degradation; circuit breaker; Redis Sentinel/Cluster for HA |
| **Cassandra node failure** | Some feed reads fail | Replication factor 3; reads succeed with RF=2 (quorum) |
| **DB primary failure** | Post writes fail | Automatic failover to replica (< 30s with Patroni/RDS Multi-AZ) |
| **CDN outage** | Media not loading | Fallback to S3 direct URLs; multi-CDN strategy |
| **Kafka lag spike** | Fan-out delayed | Auto-scale consumers; alert on consumer lag > 10K messages |

---

### 11.3 Monitoring & Observability

```text
Key Metrics to Track:
  ├── Feed load latency (p50, p95, p99)
  ├── Fan-out queue depth (Kafka consumer lag)
  ├── Cache hit rate (Redis)
  ├── Post creation success rate
  ├── DB replication lag
  ├── CDN cache hit rate
  └── Error rates by service

Alerting Thresholds:
  ├── Feed p99 latency > 500ms → PagerDuty alert
  ├── Fan-out lag > 100K messages → Scale consumers
  ├── Cache hit rate < 80% → Investigate cache sizing
  └── DB replication lag > 5s → Investigate primary load
```

---

### 11.4 Potential Follow-up Questions

1. **How would you implement "Stories" (24-hour ephemeral content)?**
   - Separate stories table with TTL; stories feed is simpler (just followees' stories, no ranking needed)

2. **How would you add a "trending posts" feature?**
   - Maintain a global sorted set in Redis: `ZADD trending {engagement_velocity} {post_id}`
   - Engagement velocity = likes+comments in last 1 hour
   - Computed by a streaming job (Kafka Streams / Flink)

3. **How would you implement content moderation?**
   - Async pipeline: post → Kafka → ML classifier → flag/remove
   - Human review queue for borderline cases
   - Hash-based deduplication for known bad content (PhotoDNA for images)

4. **How would you support multiple feed types (Home, Explore, Reels)?**
   - Separate feed pipelines per type
   - Explore feed: content from non-followed accounts, ranked by global engagement
   - Reels feed: video-only, separate ranking model optimized for watch time

5. **How would you handle a sudden 10× traffic spike (e.g., breaking news)?**
   - Auto-scaling groups for stateless services (Feed Service, Post Service)
   - Pre-warmed capacity for known events
   - Graceful degradation: serve stale cached feed if ranking service is overloaded
   - Shed load: return simplified chronological feed under extreme load

---

### 11.5 System Design Summary Card

```text
┌─────────────────────────────────────────────────────────────────┐
│                    NEWS FEED — QUICK REFERENCE                  │
├─────────────────────────────────────────────────────────────────┤
│ Scale:     500M DAU, 10B feed reads/day, 50M posts/day          │
│ Latency:   Feed < 200ms p99                                     │
│ Model:     Hybrid (push for regular, pull for celebrities)      │
├─────────────────────────────────────────────────────────────────┤
│ WRITE PATH:                                                     │
│   Client → API GW → Post Service → DB + Kafka                  │
│   Kafka → Fan-out Worker → Cassandra feed_timeline             │
│                                                                 │
│ READ PATH:                                                      │
│   Client → API GW → Feed Service                               │
│   → Redis cache (hit) → return                                 │
│   → Cassandra (miss) → rank → Redis → return                   │
│   + Merge celebrity posts (pull)                               │
├─────────────────────────────────────────────────────────────────┤
│ DATA STORES:                                                    │
│   PostgreSQL  → Users, Posts, Follows (source of truth)        │
│   Cassandra   → Feed timelines (write-heavy, TTL)              │
│   Redis       → Feed cache, counters, sessions                 │
│   S3 + CDN    → Media storage and delivery                     │
├─────────────────────────────────────────────────────────────────┤
│ KEY TRADE-OFFS:                                                 │
│   Consistency vs Latency → Eventual consistency for feed       │
│   Storage vs Latency     → Push model (more storage, faster)   │
│   Celebrity problem      → Hybrid model                        │
└─────────────────────────────────────────────────────────────────┘
```

---

*Document prepared for FAANG-level system design interviews. Review alongside: URL Shortener, Rate Limiter, Distributed Cache, and Search Autocomplete designs.*
