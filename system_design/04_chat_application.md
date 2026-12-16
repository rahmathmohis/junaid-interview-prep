# System Design: Chat Application (WhatsApp/Slack)

---

## 1. Requirements

### Functional Requirements

**Core Features:**
- **1-on-1 Chat:** Users can send and receive text messages in real-time between two individuals
- **Group Chat:** Users can create groups (up to 1,000 members), send messages visible to all members
- **Online Status / Presence:** Users can see whether their contacts are online, offline, or "last seen at X"
- **Message History:** Users can scroll back through full conversation history; messages persist across sessions and devices
- **Message Status Indicators:** Sent (✓), Delivered (✓✓), Read (✓✓ blue) receipts
- **Media Sharing:** Send images, videos, documents (stored separately via object storage)
- **Typing Indicators:** Show "User is typing..." in real-time
- **Multi-device Support:** Same account accessible from phone and desktop simultaneously

**Out of Scope (for initial design):**
- Voice/video calls
- Payments
- Bots/integrations (Slack-specific)

---

### Non-Functional Requirements

| Requirement | Target |
|---|---|
| **Latency** | Message delivery < 100ms (P99) for online users |
| **Availability** | 99.99% uptime (< 52 min downtime/year) |
| **Consistency** | Eventual consistency acceptable; messages must arrive in order within a conversation |
| **Durability** | Zero message loss; messages persisted before acknowledgment |
| **Scalability** | Support 500M DAU, 100B messages/day |
| **Security** | End-to-end encryption (E2EE) for 1-on-1; TLS in transit |
| **Fault Tolerance** | No single point of failure; graceful degradation |

---

## 2. Capacity Estimation

### Traffic Estimation

```text
Daily Active Users (DAU):          500 million
Messages sent per user per day:    ~40 messages
Total messages per day:            500M × 40 = 20 billion messages/day
Messages per second (avg):         20B / 86,400 ≈ 231,000 msg/sec
Messages per second (peak 3×):     ~700,000 msg/sec
```

### Storage Estimation

```text
Average message size (text):       ~100 bytes (content + metadata)
Message metadata overhead:         ~50 bytes (IDs, timestamps, status flags)
Total per message:                 ~150 bytes

Daily storage (text only):         20B × 150 bytes = 3 TB/day
Media messages (~20% of total):    4B messages × avg 500 KB = 2 PB/day (object storage)
Text message storage per year:     3 TB × 365 = ~1.1 PB/year
Retention policy:                  7 years → ~7.7 PB (text), compressed ~3 PB

With replication factor 3:         ~9 PB total for text messages
```

### Bandwidth Estimation

```text
Ingress (uploads):
  Text:   231,000 msg/sec × 150 bytes = ~34 MB/s
  Media:  ~2 PB/day / 86,400 = ~23 GB/s peak

Egress (fan-out, avg 2 recipients per message):
  Text:   ~68 MB/s
  Media:  ~46 GB/s peak
```

### Connection Estimation

```text
Concurrent WebSocket connections:  500M DAU × 60% online at peak = 300M connections
WebSocket servers needed:          300M / 100K connections per server = 3,000 servers
```

---

## 3. API Design

### REST APIs (for non-real-time operations)

#### Send Message
```text
POST /v1/messages
Authorization: Bearer <JWT>

Request Body:
{
  "conversation_id": "conv_abc123",
  "content": "Hello, how are you?",
  "content_type": "text",          // text | image | video | document
  "client_message_id": "uuid-v4",  // idempotency key
  "reply_to_message_id": "msg_xyz" // optional, for threading
}

Response 201:
{
  "message_id": "snowflake_id",
  "conversation_id": "conv_abc123",
  "sender_id": "user_123",
  "content": "Hello, how are you?",
  "content_type": "text",
  "timestamp": "2024-01-15T10:30:00.000Z",
  "status": "sent"
}
```

#### Get Message History
```text
GET /v1/conversations/{conversation_id}/messages
Authorization: Bearer <JWT>
Query Params:
  before_message_id: <snowflake_id>  // cursor-based pagination
  limit: 50                          // max 100

Response 200:
{
  "messages": [
    {
      "message_id": "snowflake_id",
      "sender_id": "user_456",
      "content": "I'm good, thanks!",
      "content_type": "text",
      "timestamp": "2024-01-15T10:30:05.000Z",
      "status": "read",
      "reactions": []
    }
  ],
  "has_more": true,
  "next_cursor": "snowflake_id_of_oldest_in_page"
}
```

#### Create Group
```text
POST /v1/groups
Authorization: Bearer <JWT>

Request Body:
{
  "name": "Engineering Team",
  "description": "Backend engineering discussions",
  "member_ids": ["user_1", "user_2", "user_3"],
  "icon_url": "https://cdn.example.com/icons/group.png"
}

Response 201:
{
  "group_id": "grp_abc123",
  "conversation_id": "conv_grp_abc123",
  "name": "Engineering Team",
  "member_count": 4,
  "created_by": "user_123",
  "created_at": "2024-01-15T10:00:00.000Z"
}
```

#### Get Online Status
```text
GET /v1/users/presence?user_ids=user_1,user_2,user_3
Authorization: Bearer <JWT>

Response 200:
{
  "presence": [
    {
      "user_id": "user_1",
      "status": "online",
      "last_seen": null
    },
    {
      "user_id": "user_2",
      "status": "offline",
      "last_seen": "2024-01-15T09:45:00.000Z"
    },
    {
      "user_id": "user_3",
      "status": "away",
      "last_seen": "2024-01-15T10:25:00.000Z"
    }
  ]
}
```

### WebSocket Events (Real-time)

```text
// Client → Server
{ "type": "message.send",    "payload": { "conversation_id": "...", "content": "..." } }
{ "type": "message.read",    "payload": { "message_id": "...", "conversation_id": "..." } }
{ "type": "typing.start",    "payload": { "conversation_id": "..." } }
{ "type": "typing.stop",     "payload": { "conversation_id": "..." } }
{ "type": "presence.update", "payload": { "status": "away" } }

// Server → Client
{ "type": "message.new",       "payload": { ...message_object } }
{ "type": "message.delivered", "payload": { "message_id": "...", "delivered_at": "..." } }
{ "type": "message.read",      "payload": { "message_id": "...", "read_by": "user_id", "read_at": "..." } }
{ "type": "typing.indicator",  "payload": { "conversation_id": "...", "user_id": "...", "is_typing": true } }
{ "type": "presence.changed",  "payload": { "user_id": "...", "status": "online" } }
```

---

## 4. High-Level Architecture

```text
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              CLIENT LAYER                                        │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐                      │
│   │  Mobile App  │    │  Web Client  │    │ Desktop App  │                      │
│   │  (iOS/Android│    │  (React/Vue) │    │  (Electron)  │                      │
│   └──────┬───────┘    └──────┬───────┘    └──────┬───────┘                      │
└──────────┼────────────────────┼────────────────────┼──────────────────────────────┘
           │ WebSocket          │ WebSocket          │ WebSocket
           ▼                    ▼                    ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           LOAD BALANCER / API GATEWAY                            │
│              (Layer 7 - sticky sessions for WebSocket, JWT auth)                 │
│                    ┌─────────────────────────────┐                               │
│                    │   Nginx / AWS ALB / Envoy    │                               │
│                    └─────────────────────────────┘                               │
└──────────────────────────────────┬──────────────────────────────────────────────┘
                                   │
           ┌───────────────────────┼───────────────────────┐
           ▼                       ▼                       ▼
┌──────────────────┐   ┌──────────────────┐   ┌──────────────────┐
│  WebSocket Server│   │  WebSocket Server│   │  WebSocket Server│
│     (Node.js)    │   │     (Node.js)    │   │     (Node.js)    │
│  100K connections│   │  100K connections│   │  100K connections│
│  each            │   │  each            │   │  each            │
└────────┬─────────┘   └────────┬─────────┘   └────────┬─────────┘
         │                      │                      │
         └──────────────────────┼──────────────────────┘
                                │ Publish/Subscribe
                                ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                          MESSAGE BROKER (Apache Kafka)                           │
│   Topic: messages.inbound   Topic: messages.outbound   Topic: notifications     │
│   Partitioned by conversation_id for ordering guarantees                         │
└──────────────────────────────────┬──────────────────────────────────────────────┘
                                   │
           ┌───────────────────────┼───────────────────────┐
           ▼                       ▼                       ▼
┌──────────────────┐   ┌──────────────────┐   ┌──────────────────┐
│  Message Service │   │ Presence Service │   │  Notification    │
│  (Golang)        │   │  (Golang)        │   │  Service         │
│  - Persist msgs  │   │  - Track online  │   │  (Node.js)       │
│  - Fan-out logic │   │  - Heartbeats    │   │  - APNs/FCM      │
│  - Deduplication │   │  - Last seen     │   │  - Email alerts  │
└────────┬─────────┘   └────────┬─────────┘   └──────────────────┘
         │                      │
         ▼                      ▼
┌──────────────────┐   ┌──────────────────┐
│  Message Store   │   │  Presence Store  │
│  (Cassandra)     │   │  (Redis Cluster) │
│  - Sharded by    │   │  - TTL-based     │
│    conv_id       │   │  - Sub-second    │
│  - Time-ordered  │   │    updates       │
└──────────────────┘   └──────────────────┘
         │
         ▼
┌──────────────────┐   ┌──────────────────┐   ┌──────────────────┐
│  User/Group DB   │   │  Media Storage   │   │  Search Index    │
│  (PostgreSQL)    │   │  (S3 + CDN)      │   │  (Elasticsearch) │
│  - User profiles │   │  - Images/Videos │   │  - Message search│
│  - Group metadata│   │  - Documents     │   │  - User search   │
│  - Contacts      │   │  - Thumbnails    │   │                  │
└──────────────────┘   └──────────────────┘   └──────────────────┘
```

---

## 5. Real-time Communication

### Comparison: WebSocket vs Long Polling vs Server-Sent Events

| Feature | WebSocket | Long Polling | Server-Sent Events (SSE) |
|---|---|---|---|
| **Direction** | Full-duplex (bidirectional) | Simulated bidirectional | Server → Client only |
| **Latency** | Very low (~ms) | High (poll interval) | Low |
| **Connection overhead** | One persistent TCP connection | New HTTP request per poll | One persistent HTTP connection |
| **Server load** | Low (persistent conn) | High (many requests) | Medium |
| **Firewall/Proxy** | Sometimes blocked | Always works | Usually works |
| **Browser support** | Excellent | Universal | Good (not IE) |
| **Protocol** | ws:// / wss:// | HTTP | HTTP/EventSource |
| **Use case** | Chat, gaming, collaboration | Legacy fallback | Live feeds, notifications |

### Why WebSocket for Chat

1. **Full-duplex:** Both client and server can send messages at any time without waiting — essential for real-time chat
2. **Low overhead:** After the initial HTTP upgrade handshake, frames have only 2-14 bytes of overhead vs ~800 bytes for HTTP headers
3. **Low latency:** No polling delay; messages arrive as soon as they're sent
4. **Persistent connection:** Eliminates TCP handshake overhead for every message
5. **Server push:** Server can push typing indicators, presence updates, and new messages without client polling

### Connection Management

**WebSocket Lifecycle:**
```text
1. Client initiates HTTP GET with Upgrade: websocket header
2. Server responds 101 Switching Protocols
3. Persistent TCP connection established
4. Heartbeat ping/pong every 30 seconds to detect dead connections
5. On disconnect: client attempts reconnect with exponential backoff
   - Retry: 1s, 2s, 4s, 8s, 16s, 32s (max), then periodic 60s
6. On reconnect: client sends last_received_message_id to fetch missed messages
```

**Connection Registry (Redis):**
```text
Key:   "ws:user:{user_id}"
Value: { "server_id": "ws-server-42", "connection_id": "conn_xyz", "connected_at": timestamp }
TTL:   90 seconds (refreshed by heartbeat every 30s)
```

**Handling Reconnection:**
- Client stores the last received message ID locally
- On reconnect, sends `{ "type": "sync", "last_message_id": "snowflake_id" }`
- Server fetches all messages after that ID and delivers them in order

**Load Balancer Sticky Sessions:**
- Use consistent hashing on `user_id` to route to the same WebSocket server
- Fallback: if server is down, route to any server (connection registry handles routing)

---

## 6. Message Flow

### Step-by-Step: Sender → Server → Receiver

```text
ONLINE RECEIVER FLOW:
─────────────────────

1. Alice types message, client assigns client_message_id (UUID v4) for idempotency

2. Alice's client sends via WebSocket:
   { type: "message.send", payload: { conversation_id, content, client_message_id } }

3. Alice's WebSocket Server (WS-A) receives the message:
   a. Validates JWT token and rate limits
   b. Publishes to Kafka topic "messages.inbound" (partitioned by conversation_id)
   c. Immediately sends ACK to Alice: { type: "message.ack", status: "sent", message_id: snowflake_id }
   → Alice sees single checkmark ✓

4. Message Service consumes from Kafka:
   a. Deduplicates using client_message_id (check Redis cache, then DB)
   b. Persists message to Cassandra with status = "sent"
   c. Looks up Bob's connection in Redis: { server_id: "WS-B", connection_id: "conn_456" }
   d. Publishes to Kafka topic "messages.outbound" with routing info

5. WS-B consumes from "messages.outbound":
   a. Finds Bob's active WebSocket connection
   b. Pushes message to Bob's client
   c. Publishes delivery event to Kafka "messages.events"

6. Message Service processes delivery event:
   a. Updates message status to "delivered" in Cassandra
   b. Publishes delivery receipt to "messages.outbound" for Alice

7. WS-A delivers receipt to Alice:
   { type: "message.delivered", message_id: snowflake_id, delivered_at: timestamp }
   → Alice sees double checkmark ✓✓

8. Bob opens the conversation (or it's already open):
   a. Bob's client sends: { type: "message.read", message_id: snowflake_id }
   b. Message Service updates status to "read" in Cassandra
   c. Read receipt delivered to Alice via same fan-out path
   → Alice sees blue double checkmark ✓✓ (blue)
```

### Message Acknowledgment States

```text
CLIENT_SENT ──► SENT ──► DELIVERED ──► READ
    │             │           │           │
  (local)    (server       (recipient  (recipient
             received)     device      opened
                           received)   conversation)
    ○            ✓           ✓✓          ✓✓ (blue)
```

**Exactly-Once Delivery:**
- Client assigns `client_message_id` (UUID v4) before sending
- Server checks Redis cache (TTL 24h) for duplicate `client_message_id`
- If duplicate found: return existing `message_id` without re-processing
- Kafka consumer uses idempotent producers and exactly-once semantics

### Offline Message Delivery

```text
OFFLINE RECEIVER FLOW:
──────────────────────

1-3. Same as above (Alice sends, WS-A publishes to Kafka, ACK sent to Alice)

4. Message Service:
   a. Persists message to Cassandra with status = "sent"
   b. Checks Redis: Bob has no active WebSocket connection
   c. Publishes to Kafka "notifications" topic

5. Notification Service consumes from "notifications":
   a. Looks up Bob's device tokens (APNs token for iOS, FCM token for Android)
   b. Sends push notification: "Alice: Hello, how are you?"
   c. Push notification wakes Bob's device

6. Bob opens the app:
   a. Client establishes WebSocket connection
   b. Sends sync request: { type: "sync", last_message_id: "last_known_id" }
   c. Server fetches all undelivered messages from Cassandra
   d. Delivers messages in chronological order
   e. Updates message status to "delivered"
   f. Sends delivery receipts back to Alice
```

---

## 7. Database Design

### Message Storage Schema (Cassandra)

**Why Cassandra for Messages:**
- **Write-heavy workload:** Cassandra's LSM-tree storage engine handles high write throughput (100K+ writes/sec per node)
- **Time-series data:** Messages are naturally time-ordered; Cassandra's clustering columns enable efficient range scans
- **Horizontal scalability:** Linear scale-out by adding nodes; no single point of failure
- **Tunable consistency:** Can choose between AP (availability + partition tolerance) for reads and CP for writes
- **Wide rows:** Store all messages in a conversation as a single partition for efficient retrieval
- **No joins needed:** Denormalized schema fits the access pattern perfectly

```sql
-- Messages Table (Cassandra CQL)
CREATE TABLE messages (
    conversation_id  UUID,
    message_id       BIGINT,          -- Snowflake ID (time-ordered)
    sender_id        UUID,
    content          TEXT,
    content_type     TEXT,            -- 'text', 'image', 'video', 'document'
    media_url        TEXT,            -- null for text messages
    status           TEXT,            -- 'sent', 'delivered', 'read'
    reply_to_id      BIGINT,          -- null if not a reply
    is_deleted       BOOLEAN,
    created_at       TIMESTAMP,
    updated_at       TIMESTAMP,
    PRIMARY KEY ((conversation_id), message_id)
) WITH CLUSTERING ORDER BY (message_id DESC)
  AND compaction = {'class': 'TimeWindowCompactionStrategy',
                    'compaction_window_unit': 'DAYS',
                    'compaction_window_size': 1}
  AND gc_grace_seconds = 86400;

-- Message Status Table (for per-recipient status in group chats)
CREATE TABLE message_receipts (
    message_id       BIGINT,
    user_id          UUID,
    status           TEXT,            -- 'delivered', 'read'
    updated_at       TIMESTAMP,
    PRIMARY KEY ((message_id), user_id)
);

-- Conversation Inbox (for unread counts and last message)
CREATE TABLE conversation_inbox (
    user_id          UUID,
    conversation_id  UUID,
    last_message_id  BIGINT,
    last_message_at  TIMESTAMP,
    unread_count     COUNTER,
    PRIMARY KEY ((user_id), last_message_at, conversation_id)
) WITH CLUSTERING ORDER BY (last_message_at DESC);
```

**Partition Strategy:**
- Partition key: `conversation_id` — all messages in a conversation on the same partition
- Clustering key: `message_id` (Snowflake, time-ordered) — enables efficient range queries
- Hot partition mitigation: For very active groups, bucket by `(conversation_id, bucket)` where `bucket = message_id / 1_000_000`

---

### User & Group Metadata Schema (PostgreSQL)

**Why PostgreSQL for Metadata:**
- Strong ACID guarantees for user accounts and group membership
- Complex queries (joins, aggregations) for user search, group management
- Mature ecosystem, excellent for relational data with moderate write volume

```sql
-- Users Table
CREATE TABLE users (
    user_id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    phone_number     VARCHAR(20) UNIQUE NOT NULL,
    username         VARCHAR(50) UNIQUE,
    display_name     VARCHAR(100) NOT NULL,
    avatar_url       TEXT,
    bio              TEXT,
    created_at       TIMESTAMPTZ DEFAULT NOW(),
    updated_at       TIMESTAMPTZ DEFAULT NOW(),
    is_active        BOOLEAN DEFAULT TRUE,
    apns_token       TEXT,           -- iOS push token
    fcm_token        TEXT            -- Android push token
);

-- Conversations Table
CREATE TABLE conversations (
    conversation_id  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    type             VARCHAR(10) NOT NULL,  -- 'direct', 'group'
    created_by       UUID REFERENCES users(user_id),
    created_at       TIMESTAMPTZ DEFAULT NOW()
);

-- Groups Table
CREATE TABLE groups (
    group_id         UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id  UUID UNIQUE REFERENCES conversations(conversation_id),
    name             VARCHAR(100) NOT NULL,
    description      TEXT,
    icon_url         TEXT,
    max_members      INT DEFAULT 1000,
    created_by       UUID REFERENCES users(user_id),
    created_at       TIMESTAMPTZ DEFAULT NOW(),
    updated_at       TIMESTAMPTZ DEFAULT NOW()
);

-- Group Members Table
CREATE TABLE group_members (
    group_id         UUID REFERENCES groups(group_id),
    user_id          UUID REFERENCES users(user_id),
    role             VARCHAR(20) DEFAULT 'member',  -- 'admin', 'member'
    joined_at        TIMESTAMPTZ DEFAULT NOW(),
    last_read_at     TIMESTAMPTZ,
    PRIMARY KEY (group_id, user_id)
);
CREATE INDEX idx_group_members_user ON group_members(user_id);

-- Direct Conversation Participants
CREATE TABLE conversation_participants (
    conversation_id  UUID REFERENCES conversations(conversation_id),
    user_id          UUID REFERENCES users(user_id),
    joined_at        TIMESTAMPTZ DEFAULT NOW(),
    PRIMARY KEY (conversation_id, user_id)
);
CREATE INDEX idx_conv_participants_user ON conversation_participants(user_id);

-- Contacts Table
CREATE TABLE contacts (
    user_id          UUID REFERENCES users(user_id),
    contact_id       UUID REFERENCES users(user_id),
    nickname         VARCHAR(100),
    is_blocked       BOOLEAN DEFAULT FALSE,
    created_at       TIMESTAMPTZ DEFAULT NOW(),
    PRIMARY KEY (user_id, contact_id)
);
```

---

### Message ID Generation: Snowflake ID

**Why Snowflake IDs:**
- **Time-ordered:** IDs are monotonically increasing, enabling efficient range queries in Cassandra
- **Globally unique:** No coordination needed between servers
- **Compact:** 64-bit integer (8 bytes) vs 128-bit UUID (16 bytes)
- **Embeds timestamp:** Can extract creation time from ID without DB lookup

```text
Snowflake ID Structure (64 bits):
┌─────────────────────────────────────────────────────────────────┐
│ 0 │     41 bits timestamp      │ 10 bits machine │ 12 bits seq  │
│   │  (ms since custom epoch)   │      ID         │   number     │
└─────────────────────────────────────────────────────────────────┘
  1       41 bits                    10 bits           12 bits
  sign    ~69 years of timestamps    1024 machines     4096 IDs/ms/machine

Custom epoch: 2020-01-01 00:00:00 UTC
Max IDs/sec:  1024 machines × 4096 × 1000ms = ~4 billion IDs/sec
```

**Implementation:**
```go
// Snowflake ID Generator (Go)
type SnowflakeGenerator struct {
    mu        sync.Mutex
    machineID int64
    sequence  int64
    lastTime  int64
    epoch     int64  // 2020-01-01 00:00:00 UTC in ms
}

func (s *SnowflakeGenerator) NextID() int64 {
    s.mu.Lock()
    defer s.mu.Unlock()

    now := time.Now().UnixMilli() - s.epoch
    if now == s.lastTime {
        s.sequence = (s.sequence + 1) & 0xFFF  // 12-bit mask
        if s.sequence == 0 {
            // Sequence exhausted, wait for next millisecond
            for now <= s.lastTime {
                now = time.Now().UnixMilli() - s.epoch
            }
        }
    } else {
        s.sequence = 0
    }
    s.lastTime = now

    return (now << 22) | (s.machineID << 12) | s.sequence
}
```

---

## 8. Online Presence Service

### How to Track Online/Offline Status

**Architecture:**
```text
Client ──heartbeat──► WebSocket Server ──update──► Redis Cluster
                                                        │
                                                        ▼
Other Clients ◄──presence event── WebSocket Server ◄── Presence Service
                                                        │
                                                        ▼
                                                   Kafka (presence.events)
```

**Status States:**
- `online`: Active WebSocket connection, heartbeat received within last 30s
- `away`: Connected but no activity for 5+ minutes (mobile backgrounded)
- `offline`: No active connection; shows "last seen" timestamp

### Heartbeat Mechanism

```text
Timeline:
─────────────────────────────────────────────────────────────────
Client:  ──ping──────────────────ping──────────────────ping──────
Server:       ──pong──                  ──pong──              ──pong──
Redis:   ──SET(TTL=90s)──────────SET(TTL=90s)──────────SET(TTL=90s)──

Heartbeat interval:  30 seconds (client sends ping)
Redis TTL:           90 seconds (3× heartbeat interval)
Offline threshold:   TTL expiry = user considered offline
```

**Client-side heartbeat (JavaScript):**
```javascript
class HeartbeatManager {
    constructor(ws, interval = 30000) {
        this.ws = ws;
        this.interval = interval;
        this.timer = null;
        this.missedPongs = 0;
    }

    start() {
        this.timer = setInterval(() => {
            if (this.missedPongs >= 3) {
                this.ws.reconnect();  // Connection dead
                return;
            }
            this.ws.send(JSON.stringify({ type: 'ping', timestamp: Date.now() }));
            this.missedPongs++;
        }, this.interval);
    }

    onPong() {
        this.missedPongs = 0;  // Reset on pong received
    }
}
```

### Redis for Presence Data

```text
Data Structures:

1. User Presence Hash:
   Key:   "presence:user:{user_id}"
   Value: {
     "status": "online",
     "server_id": "ws-server-42",
     "connection_id": "conn_abc",
     "last_active": "1705312200000",
     "device_type": "mobile"
   }
   TTL:   90 seconds (refreshed on each heartbeat)

2. Online Users Set (per shard for scalability):
   Key:   "online:shard:{shard_id}"  (shard = user_id % 256)
   Type:  Redis Set
   Value: Set of user_ids currently online
   Use:   Bulk presence queries for contact lists

3. Last Seen Sorted Set:
   Key:   "last_seen"
   Type:  Redis Sorted Set
   Score: Unix timestamp of last activity
   Value: user_id
   Use:   "Last seen X minutes ago" display

Presence Update Flow:
1. WebSocket server receives heartbeat → HSET presence:user:{id} + EXPIRE 90s
2. Presence Service subscribes to Redis keyspace notifications for TTL expiry
3. On TTL expiry: user marked offline, last_seen updated, event published to Kafka
4. Kafka consumers (WebSocket servers) push presence.changed events to subscribed clients
```

**Presence Fan-out Optimization:**
- Don't broadcast presence to all contacts (too expensive at scale)
- Only push presence updates to users who have the contact's conversation open
- Use a subscription model: clients subscribe to presence of visible contacts
- Batch presence updates: collect changes over 500ms window, send bulk update

---

## 9. Push Notifications

### APNs (Apple Push Notification Service) & FCM (Firebase Cloud Messaging)

```text
Architecture:
─────────────────────────────────────────────────────────────────

Message Service
      │
      ▼
Notification Service (Node.js)
      │
      ├──► APNs (Apple)  ──► iOS Device
      │    - HTTP/2 protocol
      │    - JWT or certificate auth
      │    - Payload max: 4KB
      │
      └──► FCM (Google)  ──► Android Device
           - HTTP v1 API
           - OAuth 2.0 auth
           - Payload max: 4KB
```

**APNs Payload:**
```json
{
  "aps": {
    "alert": {
      "title": "Alice",
      "body": "Hello, how are you?",
      "subtitle": "Engineering Team"
    },
    "badge": 3,
    "sound": "default",
    "mutable-content": 1,
    "content-available": 1
  },
  "conversation_id": "conv_abc123",
  "message_id": "snowflake_id",
  "sender_id": "user_123"
}
```

**FCM Payload:**
```json
{
  "message": {
    "token": "device_fcm_token",
    "notification": {
      "title": "Alice",
      "body": "Hello, how are you?"
    },
    "data": {
      "conversation_id": "conv_abc123",
      "message_id": "snowflake_id",
      "sender_id": "user_123"
    },
    "android": {
      "priority": "high",
      "notification": {
        "channel_id": "chat_messages",
        "sound": "default"
      }
    }
  }
}
```

### When to Send Push vs WebSocket

```text
Decision Logic:
───────────────────────────────────────────────────────────────

                    ┌─────────────────────────────┐
                    │  Is recipient online?        │
                    │  (Redis presence check)      │
                    └──────────┬──────────────────┘
                               │
              ┌────────────────┴────────────────┐
              │ YES                             │ NO
              ▼                                 ▼
   ┌──────────────────────┐        ┌──────────────────────┐
   │ Deliver via WebSocket│        │ Send Push Notification│
   │ (real-time, instant) │        │ (APNs / FCM)         │
   └──────────┬───────────┘        └──────────┬───────────┘
              │                               │
              ▼                               ▼
   ┌──────────────────────┐        ┌──────────────────────┐
   │ Wait for delivery ACK│        │ User opens app?      │
   │ (5 second timeout)   │        └──────────┬───────────┘
   └──────────┬───────────┘                   │
              │                    ┌──────────┴──────────┐
              │ ACK received?      │ YES                 │ NO
              │                    ▼                     ▼
   ┌──────────┴──────────┐  ┌──────────────┐  ┌──────────────────┐
   │ YES → Done          │  │ WebSocket    │  │ Message stays in │
   │ NO  → Fallback to   │  │ sync on      │  │ Cassandra until  │
   │       push notif    │  │ reconnect    │  │ next app open    │
   └─────────────────────┘  └──────────────┘  └──────────────────┘

Special Cases:
- Muted conversations: send silent push (content-available: 1) for badge count only
- Do Not Disturb: queue notifications, deliver in batch when DND ends
- Multiple devices: send to ALL registered device tokens for the user
- Notification grouping: group by conversation_id to avoid notification spam
```

**Token Management:**
- Store device tokens in PostgreSQL `users` table (apns_token, fcm_token)
- Handle token refresh: APNs/FCM return new tokens; update DB immediately
- Handle invalid tokens: remove from DB on 410 Gone response from APNs/FCM
- Support multiple devices per user: store in `user_devices` table

---

## 10. Scaling Strategy

### WebSocket Server Scaling

**Challenge:** WebSocket connections are stateful and long-lived. Traditional stateless horizontal scaling doesn't directly apply.

**Solution: Shared State via Redis + Kafka**

```text
Scaling Approach:
─────────────────────────────────────────────────────────────────

1. HORIZONTAL SCALING:
   - Each WebSocket server handles ~100K concurrent connections
   - Add servers behind load balancer as connection count grows
   - Use consistent hashing on user_id for initial routing (reduces cross-server messages)
   - Any server can handle any user via Redis connection registry lookup

2. CONNECTION REGISTRY (Redis):
   "ws:user:{user_id}" → { server_id, connection_id }
   - Any service can find which server holds a user's connection
   - TTL = 90s, refreshed by heartbeat

3. CROSS-SERVER MESSAGE ROUTING:
   Server A has Alice's connection, Server B has Bob's connection

   Option A - Kafka Fan-out (preferred):
   Alice's message → Kafka → Server B consumes → delivers to Bob

   Option B - Direct gRPC:
   Server A looks up Bob's server in Redis → gRPC call to Server B → delivers to Bob

   Kafka preferred: decoupled, durable, handles server failures gracefully

4. GRACEFUL SHUTDOWN:
   - Drain connections: stop accepting new connections
   - Notify clients to reconnect (send reconnect event)
   - Wait for in-flight messages to complete
   - Deregister from load balancer
```

### Message Fan-out for Group Chats

**Challenge:** A message to a 1,000-member group requires 999 deliveries. At scale, this is expensive.

```text
Fan-out Strategies:
─────────────────────────────────────────────────────────────────

SMALL GROUPS (< 100 members) — Fan-out on Write:
─────────────────────────────────────────────────
1. Message arrives at Message Service
2. Fetch all group member IDs from PostgreSQL (cached in Redis)
3. For each online member: publish delivery event to Kafka
4. For each offline member: queue push notification
5. Pros: Low read latency (messages pre-delivered)
6. Cons: High write amplification for large groups

LARGE GROUPS (100-1000 members) — Fan-out on Read:
────────────────────────────────────────────────────
1. Message stored once in Cassandra
2. Only send real-time event to currently online members
3. Offline members fetch messages on next app open (pull model)
4. Pros: Low write amplification
5. Cons: Slightly higher read latency on reconnect

HYBRID APPROACH (WhatsApp/Slack model):
─────────────────────────────────────────
- Groups < 100: fan-out on write
- Groups 100-1000: fan-out on write for online users only; pull for offline
- Groups > 1000 (channels): fan-out on read with cursor-based pagination

OPTIMIZATION — Batch Fan-out:
1. Collect all messages for a group over 100ms window
2. Fetch online members once (Redis SMEMBERS)
3. Batch publish to Kafka (single round-trip)
4. Reduces Redis/Kafka calls by 10-100×
```

### Sharding Strategy

```text
CASSANDRA SHARDING:
───────────────────
- Partition key: conversation_id (UUID)
- Cassandra uses consistent hashing (Murmur3) to distribute partitions
- Virtual nodes (vnodes): 256 per physical node for even distribution
- Replication factor: 3 (data on 3 nodes)
- Consistency: QUORUM writes (2/3), LOCAL_ONE reads (fast)

POSTGRESQL SHARDING (for user/group metadata):
───────────────────────────────────────────────
- Shard by user_id using range or hash partitioning
- Use Citus extension for distributed PostgreSQL
- Or: use read replicas for read scaling (metadata is read-heavy)
- Primary handles writes; 3-5 read replicas per shard

KAFKA PARTITIONING:
────────────────────
- Partition key: conversation_id
- Guarantees message ordering within a conversation
- Number of partitions: 1000 (allows 1000 parallel consumers)
- Replication factor: 3

REDIS CLUSTER:
──────────────
- 16,384 hash slots distributed across nodes
- Presence data sharded by user_id hash
- 6 nodes (3 primary + 3 replica) for HA
- Each node handles ~2.7K hash slots
```

---

## 11. Trade-offs

### Consistency of Message Ordering

**Problem:** In a distributed system, ensuring total message ordering across all clients is expensive.

```text
Ordering Guarantees:
─────────────────────────────────────────────────────────────────

WITHIN A CONVERSATION (Strong Ordering):
- Kafka partitioned by conversation_id → single partition = FIFO order
- Cassandra clustering by Snowflake message_id → time-ordered storage
- Snowflake IDs are monotonically increasing per machine
- Result: Messages within a conversation are always in order ✓

ACROSS CONVERSATIONS (No Guarantee Needed):
- Different conversations are independent; no cross-conversation ordering needed

CLOCK SKEW PROBLEM:
- Two servers generate Snowflake IDs at the "same" millisecond
- Machine ID bits ensure uniqueness, but ordering between machines is arbitrary
- Solution: Use Kafka partition offset as the canonical order within a conversation
  (Kafka guarantees total order within a partition)

TRADE-OFF DECISION:
┌─────────────────────────────────────────────────────────────────┐
│ Option A: Strong Consistency (single leader per conversation)    │
│ + Perfect ordering guaranteed                                    │
│ - Single point of failure per conversation                       │
│ - High latency (all writes go through one node)                  │
│                                                                  │
│ Option B: Eventual Consistency (chosen approach)                 │
│ + High availability, low latency                                 │
│ + Scales horizontally                                            │
│ - Rare out-of-order delivery (< 0.01% of messages)              │
│ - Client-side reordering by message_id handles edge cases        │
└─────────────────────────────────────────────────────────────────┘

CLIENT-SIDE REORDERING:
- Client maintains a sorted buffer by message_id
- Holds messages for 200ms before rendering (allows late arrivals)
- If gap detected (missing message_id), request from server
```

### End-to-End Encryption (E2EE) Impact

**E2EE Architecture (Signal Protocol):**
```text
Alice's Device                    Server                    Bob's Device
─────────────────────────────────────────────────────────────────────────
Generate key pair                                          Generate key pair
Upload public key ──────────────► Store public key
                                                           Fetch Alice's public key
                  ◄────────────── Return Alice's public key
Fetch Bob's public key ──────────►
                  ◄────────────── Return Bob's public key
Encrypt with Bob's public key
Send ciphertext ─────────────────► Store ciphertext ──────► Decrypt with private key
                                   (cannot read content)
```

**Features LOST with E2EE:**

| Feature | Impact | Mitigation |
|---|---|---|
| **Server-side search** | Cannot search message content | Client-side search index (on-device) |
| **Content moderation** | Cannot scan for CSAM/spam | Client-side hash matching (PhotoDNA) |
| **Message backup** | Encrypted backup only | User manages encryption keys |
| **Multi-device sync** | Complex key distribution | Signal's "sealed sender" + device linking |
| **Link previews** | Server cannot fetch URLs | Client fetches previews (privacy risk) |
| **Read receipts** | Still possible (metadata) | Receipts are unencrypted metadata |
| **Spam detection** | Cannot analyze content | Rate limiting, behavioral signals |

**E2EE Trade-off Decision:**
```text
WhatsApp approach: E2EE by default for 1-on-1 and groups
Slack approach: No E2EE (enterprise compliance, search, moderation)
Signal approach: E2EE everything, no server-side features

For this design:
- 1-on-1 chats: E2EE by default (user privacy priority)
- Group chats < 100: E2EE (Signal Protocol multi-device)
- Large groups/channels: Server-side encryption (TLS + at-rest encryption)
  Reason: E2EE key distribution for 1000 members is impractical
```

**Additional Trade-offs:**

| Decision | Choice | Reason | Trade-off |
|---|---|---|---|
| **Storage engine** | Cassandra | Write throughput, scalability | Eventual consistency, no joins |
| **Real-time protocol** | WebSocket | Low latency, bidirectional | Stateful, harder to scale |
| **Message broker** | Kafka | Durability, ordering, replay | Operational complexity |
| **Presence store** | Redis | Sub-millisecond reads | Data loss on failure (acceptable) |
| **Fan-out model** | Hybrid | Balance write/read amplification | Complexity |
| **ID generation** | Snowflake | Time-ordered, no coordination | Clock skew edge cases |

---

## 12. Interview Discussion Points

### Common Follow-up Questions & Strong Answers

---

**Q: How do you handle message ordering in a distributed system?**

> Use Kafka partitioned by `conversation_id` for total ordering within a conversation. Snowflake IDs provide time-ordered, globally unique message IDs. Clients buffer messages for 200ms and sort by message_id before rendering. For the rare case of out-of-order delivery, clients detect gaps and request missing messages from the server.

---

**Q: How would you scale to 1 billion users?**

> 1. **WebSocket tier:** Scale to 10,000+ servers using Kubernetes auto-scaling. Use consistent hashing for routing. 2. **Kafka:** Increase partitions to 10,000, add brokers. 3. **Cassandra:** Add nodes; linear scale-out. 4. **PostgreSQL:** Shard by user_id using Citus; add read replicas. 5. **Redis:** Cluster with 100+ nodes for presence data. 6. **CDN:** Serve media from edge locations (CloudFront/Akamai). 7. **Regional deployment:** Deploy in 5+ regions (US, EU, Asia, etc.) with data residency compliance.

---

**Q: How do you handle the "thundering herd" problem when a server restarts?**

> 1. **Gradual reconnect:** Clients use exponential backoff with jitter (random delay 0-30s) to spread reconnections. 2. **Load balancer health checks:** Remove server from rotation before restart; clients reconnect to healthy servers. 3. **Connection draining:** Server sends `reconnect` event to clients before shutdown, triggering controlled migration. 4. **Circuit breaker:** If reconnect rate exceeds threshold, temporarily reject new connections and queue them.

---

**Q: How do you ensure no messages are lost?**

> 1. **Kafka durability:** Messages persisted to Kafka with `acks=all` (all replicas acknowledge) before ACK sent to client. 2. **Cassandra replication:** Write with `QUORUM` consistency (2 of 3 replicas). 3. **Client-side retry:** If no ACK received within 5s, client retries with same `client_message_id` (idempotent). 4. **Offline queue:** Messages for offline users stored in Cassandra indefinitely (until delivered). 5. **Dead letter queue:** Failed Kafka messages moved to DLQ for manual inspection.

---

**Q: How do you implement "last seen" without revealing exact timestamps?**

> Store exact timestamp in Redis/Cassandra but display fuzzy time to other users: "last seen today at 3:45 PM", "last seen yesterday", "last seen recently" (within 1 hour). Users can configure privacy settings: show exact time to contacts, show "recently" to everyone, or hide completely. This is a product decision that affects the data model minimally.

---

**Q: How would you design message search?**

> **For E2EE messages:** Client-side search index (SQLite on device). Messages decrypted locally and indexed. Search queries run on-device. **For non-E2EE:** Elasticsearch cluster with messages indexed asynchronously via Kafka consumer. Shard by `user_id` for data isolation. Use `conversation_id` + `user_id` as access control filter on every query. Index only text content; media described by metadata. Retention: index last 1 year of messages.

---

**Q: How do you handle group chat fan-out at scale (e.g., 100K member channel)?**

> For very large groups (Slack channels, broadcast channels): **Fan-out on read** model. Message stored once in Cassandra. Real-time delivery only to currently online members (fetched from Redis). Offline members pull messages on reconnect using cursor-based pagination. Use a separate `channel_messages` table with different compaction strategy. Implement read cursors per user to track unread position. This is how Slack handles large channels.

---

**Q: What happens if the Kafka broker goes down?**

> Kafka has built-in replication (replication factor 3). If one broker fails, partition leaders are re-elected from replicas (< 30s). During this window: WebSocket servers buffer incoming messages in memory (bounded buffer, ~10s). If buffer fills, apply backpressure to clients (slow down ACKs). Clients retry on timeout. For extended outages: fall back to direct database writes (bypass Kafka), then replay from DB to Kafka when it recovers.

---

**Q: How do you implement typing indicators efficiently?**

> Typing indicators are ephemeral — no persistence needed. Flow: 1. Client sends `typing.start` event via WebSocket. 2. WebSocket server publishes to Redis Pub/Sub channel `typing:{conversation_id}`. 3. All WebSocket servers subscribed to that channel receive the event. 4. Servers with members of that conversation push `typing.indicator` to those clients. 5. Client shows "Alice is typing..." for 5 seconds. 6. If no `typing.stop` received, auto-clear after 5s (handles app crashes). 7. Throttle: client sends `typing.start` at most once per 3 seconds to avoid flooding.

---

**Q: How do you handle multi-device support?**

> 1. **Connection registry:** Store all active connections per user: `ws:user:{user_id}` → list of `{server_id, connection_id, device_type}`. 2. **Fan-out to all devices:** When delivering a message, deliver to ALL active connections for the recipient. 3. **Read sync:** When user reads on one device, send `message.read` event to all other devices to sync read state. 4. **E2EE multi-device:** Use Signal Protocol's "linked devices" — each device has its own key pair; sender encrypts for each device separately. 5. **Notification deduplication:** If delivered via WebSocket to any device, suppress push notification for all devices.

---

### Key Numbers to Remember

```text
Metric                          Value
─────────────────────────────────────────────────────────────────
WebSocket connections/server    100,000
Kafka throughput/broker         1M messages/sec
Cassandra write throughput      100K writes/sec/node
Redis ops/sec                   1M ops/sec
Message delivery latency        < 100ms (P99)
Heartbeat interval              30 seconds
Presence TTL                    90 seconds
Snowflake IDs/sec               4 billion (across all machines)
Group chat max members          1,000 (fan-out on write)
Channel max members             Unlimited (fan-out on read)
Message retention               7 years
Push notification latency       1-5 seconds
```

---

### System Design Checklist for Interview

- [ ] Clarify requirements (functional + non-functional) before designing
- [ ] Estimate scale: DAU, QPS, storage — justify your numbers
- [ ] Start with high-level architecture, then drill down
- [ ] Explain WHY you chose each technology (Cassandra vs MySQL, WebSocket vs polling)
- [ ] Address failure scenarios: what happens when X goes down?
- [ ] Discuss trade-offs explicitly — there's no perfect solution
- [ ] Mention monitoring: metrics (message delivery rate, latency P99), alerts, dashboards
- [ ] Security: authentication (JWT), authorization (can user access this conversation?), rate limiting
- [ ] Data consistency model: where do you need strong consistency vs eventual?
- [ ] Summarize with trade-offs and what you'd improve with more time

---

*Document prepared for FAANG-level system design interviews. Last updated: 2024.*
