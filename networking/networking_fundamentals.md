# Networking Fundamentals — Complete Interview Guide

## Concept

Networking knowledge is essential for backend SDE interviews. You need to understand how data travels across the internet, the protocols involved, and how to design reliable networked systems.

---

## Table of Contents

1. [OSI Model](#1-osi-model)
2. [TCP vs UDP](#2-tcp-vs-udp)
3. [HTTP/HTTPS](#3-httphttps)
4. [DNS](#4-dns)
5. [Load Balancing](#5-load-balancing)
6. [WebSockets](#6-websockets)
7. [REST vs GraphQL vs gRPC](#7-rest-vs-graphql-vs-grpc)
8. [CDN](#8-cdn)
9. [Interview Q&A](#9-interview-qa)

---

## 1. OSI Model

```text
Layer 7 — Application   HTTP, HTTPS, FTP, SMTP, DNS, WebSocket
Layer 6 — Presentation  SSL/TLS, encoding, compression
Layer 5 — Session       Session management, authentication
Layer 4 — Transport     TCP, UDP — port numbers, reliability
Layer 3 — Network       IP — routing, addressing
Layer 2 — Data Link     Ethernet, MAC addresses, switches
Layer 1 — Physical      Cables, fiber, radio waves
```

**Mnemonic:** "All People Seem To Need Data Processing"

### TCP/IP Model (Practical)

```text
Application Layer    (OSI 5-7) — HTTP, DNS, SMTP
Transport Layer      (OSI 4)   — TCP, UDP
Internet Layer       (OSI 3)   — IP, ICMP
Network Access Layer (OSI 1-2) — Ethernet, WiFi
```

---

## 2. TCP vs UDP

| Aspect | TCP | UDP |
|---|---|---|
| Connection | Connection-oriented (3-way handshake) | Connectionless |
| Reliability | Guaranteed delivery, ordering, no duplicates | Best-effort, no guarantees |
| Error checking | Yes (checksums + retransmission) | Checksum only |
| Flow control | Yes (sliding window) | No |
| Congestion control | Yes | No |
| Speed | Slower (overhead) | Faster |
| Header size | 20-60 bytes | 8 bytes |
| Use cases | HTTP, email, file transfer | DNS, video streaming, gaming, VoIP |

### TCP 3-Way Handshake

```text
Client                    Server
  |  ── SYN (seq=x) ──→   |   Client: "I want to connect"
  |  ←── SYN-ACK ──────   |   Server: "OK, I'm ready"
  |  ── ACK ────────→     |   Client: "Great, let's go"
  |  [Connection established]
```

### TCP 4-Way Termination

```text
Client                    Server
  |  ── FIN ──────────→   |   Client: "I'm done sending"
  |  ←── ACK ──────────   |   Server: "Got it"
  |  ←── FIN ──────────   |   Server: "I'm done too"
  |  ── ACK ──────────→   |   Client: "OK, closing"
```

---

## 3. HTTP/HTTPS

### HTTP Methods

| Method | Purpose | Idempotent | Safe | Body |
|---|---|---|---|---|
| GET | Retrieve resource | ✅ | ✅ | No |
| POST | Create resource | ❌ | ❌ | Yes |
| PUT | Replace resource | ✅ | ❌ | Yes |
| PATCH | Partial update | ❌ | ❌ | Yes |
| DELETE | Delete resource | ✅ | ❌ | Optional |
| HEAD | GET without body | ✅ | ✅ | No |
| OPTIONS | Get allowed methods | ✅ | ✅ | No |

### HTTP Status Codes

| Range | Category | Examples |
|---|---|---|
| 1xx | Informational | 100 Continue, 101 Switching Protocols |
| 2xx | Success | 200 OK, 201 Created, 204 No Content |
| 3xx | Redirection | 301 Moved Permanently, 302 Found, 304 Not Modified |
| 4xx | Client Error | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 429 Too Many Requests |
| 5xx | Server Error | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable, 504 Gateway Timeout |

### HTTP/1.1 vs HTTP/2 vs HTTP/3

| Feature | HTTP/1.1 | HTTP/2 | HTTP/3 |
|---|---|---|---|
| Protocol | TCP | TCP | QUIC (UDP-based) |
| Multiplexing | No (head-of-line blocking) | Yes (streams) | Yes |
| Header compression | No | HPACK | QPACK |
| Server push | No | Yes | Yes |
| Connection | Multiple TCP connections | Single TCP connection | Single QUIC connection |
| TLS | Optional | Required (in practice) | Required |

### HTTPS / TLS Handshake

```text
Client                              Server
  |  ── ClientHello ──────────────→ |  (TLS version, cipher suites)
  |  ←── ServerHello + Certificate  |  (chosen cipher, public key cert)
  |  ── Key Exchange ─────────────→ |  (encrypted with server's public key)
  |  [Both derive session keys]
  |  ── Finished ──────────────────→|
  |  ←── Finished ─────────────────|
  |  [Encrypted communication begins]
```

---

## 4. DNS

### DNS Resolution Process

```text
Browser → OS Cache → /etc/hosts → Local DNS Resolver (ISP)
       → Root Name Server (.) → TLD Name Server (.com)
       → Authoritative Name Server (google.com) → IP Address
```

### DNS Record Types

| Record | Purpose | Example |
|---|---|---|
| A | IPv4 address | `google.com → 142.250.80.46` |
| AAAA | IPv6 address | `google.com → 2607:f8b0:...` |
| CNAME | Alias to another domain | `www.example.com → example.com` |
| MX | Mail server | `example.com → mail.example.com` |
| TXT | Text data (SPF, DKIM) | `"v=spf1 include:..."` |
| NS | Name server | `example.com → ns1.example.com` |
| PTR | Reverse DNS (IP → domain) | `142.250.80.46 → google.com` |
| SOA | Start of Authority | Zone metadata |

### DNS Caching

- **TTL (Time To Live)** — how long a DNS record is cached.
- Low TTL → faster propagation of changes, more DNS queries.
- High TTL → fewer queries, slower propagation.

---

## 5. Load Balancing

### Algorithms

| Algorithm | Description | Use Case |
|---|---|---|
| Round Robin | Requests distributed sequentially | Equal server capacity |
| Weighted Round Robin | Servers get proportional requests | Different server capacities |
| Least Connections | Route to server with fewest active connections | Long-lived connections |
| IP Hash | Same client always goes to same server | Session persistence |
| Random | Random server selection | Simple, stateless |
| Least Response Time | Route to fastest server | Latency-sensitive |

### Layer 4 vs Layer 7

| Aspect | Layer 4 (Transport) | Layer 7 (Application) |
|---|---|---|
| Works on | TCP/UDP | HTTP/HTTPS |
| Speed | Faster | Slower |
| Intelligence | IP + port only | URL, headers, cookies |
| SSL termination | No | Yes |
| Content routing | No | Yes |
| Examples | AWS NLB, HAProxy TCP | AWS ALB, Nginx, HAProxy HTTP |

---

## 6. WebSockets

WebSocket provides **full-duplex** communication over a single TCP connection.

### Handshake

```text
Client → Server:
GET /chat HTTP/1.1
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==

Server → Client:
HTTP/1.1 101 Switching Protocols
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
```

### WebSocket vs HTTP Polling vs SSE

| Aspect | HTTP Polling | Long Polling | SSE | WebSocket |
|---|---|---|---|---|
| Direction | Client → Server | Client → Server | Server → Client | Bidirectional |
| Latency | High | Medium | Low | Very low |
| Overhead | High | Medium | Low | Low |
| Use case | Simple updates | Notifications | Live feeds | Chat, gaming |
| HTTP/2 | Yes | Yes | Yes | No (separate protocol) |

---

## 7. REST vs GraphQL vs gRPC

| Aspect | REST | GraphQL | gRPC |
|---|---|---|---|
| Protocol | HTTP | HTTP | HTTP/2 |
| Data format | JSON/XML | JSON | Protocol Buffers (binary) |
| Typing | No schema | Strongly typed | Strongly typed |
| Over/under-fetching | Common | Solved | N/A |
| Versioning | URL versioning | Schema evolution | Proto versioning |
| Caching | Easy (HTTP cache) | Complex | Complex |
| Streaming | Limited | Subscriptions | Native streaming |
| Use case | Public APIs | Complex data needs | Internal microservices |
| Learning curve | Low | Medium | High |

### REST Best Practices

```text
# Resource naming
GET    /users              # List users
GET    /users/{id}         # Get user
POST   /users              # Create user
PUT    /users/{id}         # Replace user
PATCH  /users/{id}         # Update user
DELETE /users/{id}         # Delete user

# Nested resources
GET    /users/{id}/orders  # User's orders
POST   /users/{id}/orders  # Create order for user

# Filtering, sorting, pagination
GET /users?status=active&sort=name&page=2&limit=20

# Versioning
GET /api/v1/users
GET /api/v2/users
```

---

## 8. CDN

A **Content Delivery Network** is a geographically distributed network of servers that caches content close to users.

### How CDN Works

```text
User (Tokyo) → CDN Edge (Tokyo) → Cache Hit? → Serve content
                                → Cache Miss? → Origin Server → Cache → Serve
```

### CDN Benefits

- **Reduced latency** — content served from nearby edge server.
- **Reduced origin load** — most requests served from cache.
- **DDoS protection** — absorbs traffic at edge.
- **High availability** — multiple edge locations.

### Cache-Control Headers

```text
Cache-Control: max-age=3600          # Cache for 1 hour
Cache-Control: no-cache              # Revalidate before serving
Cache-Control: no-store              # Never cache
Cache-Control: public                # CDN can cache
Cache-Control: private               # Only browser can cache
ETag: "abc123"                       # Content fingerprint
Last-Modified: Wed, 21 Oct 2024 07:28:00 GMT
```

---

## 9. Interview Q&A

### Q1: What happens when you type `https://google.com` in a browser?

**Answer:**
1. **DNS resolution** — browser checks cache, then OS, then DNS resolver → gets IP.
2. **TCP connection** — 3-way handshake with Google's server.
3. **TLS handshake** — negotiate encryption, verify certificate.
4. **HTTP request** — `GET / HTTP/2` sent over encrypted connection.
5. **Server processing** — Google's servers process request, generate response.
6. **HTTP response** — HTML, CSS, JS sent back.
7. **Browser rendering** — parse HTML, fetch resources, render page.

---

### Q2: What is the difference between TCP and UDP? When would you use each?

**Answer:**
- **TCP** — reliable, ordered, connection-oriented. Use for: HTTP, email, file transfer, databases.
- **UDP** — fast, connectionless, no guarantees. Use for: DNS, video streaming, online gaming, VoIP.

Choose UDP when: speed matters more than reliability, or the application handles retransmission itself (e.g., QUIC/HTTP/3).

---

### Q3: What is the difference between 401 and 403?

**Answer:**
- **401 Unauthorized** — authentication required or failed. "Who are you? Please log in."
- **403 Forbidden** — authenticated but not authorized. "I know who you are, but you don't have permission."

---

### Q4: What is idempotency? Why does it matter?

**Answer:**
An operation is **idempotent** if performing it multiple times has the same effect as performing it once.

- GET, PUT, DELETE are idempotent.
- POST is NOT idempotent (creates new resource each time).

Matters for: retry logic, distributed systems, payment processing (don't charge twice).

---

### Q5: Explain HTTP caching.

**Answer:**
HTTP caching reduces server load and improves performance:
- **Cache-Control** header controls caching behavior.
- **ETag** — server sends content fingerprint; client sends it back; server returns 304 if unchanged.
- **Last-Modified** — similar to ETag but time-based.
- **CDN** caches at edge servers.
- **Browser cache** stores responses locally.

---

### Key Numbers to Know

| Metric | Value |
|---|---|
| RTT within same datacenter | ~0.5ms |
| RTT cross-continent | ~150ms |
| DNS lookup | ~20-120ms |
| TCP handshake | 1 RTT |
| TLS handshake | 1-2 RTT |
| HTTP/2 multiplexing | Multiple streams, 1 connection |
| Typical CDN cache hit ratio | 80-95% |
