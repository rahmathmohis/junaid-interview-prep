# Linux for SDE Interviews — Complete Guide

> **Scope:** Process management · Memory · Threads · Scheduling · File systems · Networking · Permissions · Shell scripting · Troubleshooting

---

## Table of Contents

1. [Process Management](#1-process-management)
2. [Memory Management](#2-memory-management)
3. [Threads vs Processes](#3-threads-vs-processes)
4. [CPU Scheduling](#4-cpu-scheduling)
5. [File Systems](#5-file-systems)
6. [Permissions & Security](#6-permissions--security)
7. [Networking Commands](#7-networking-commands)
8. [Shell Scripting](#8-shell-scripting)
9. [Troubleshooting Toolkit](#9-troubleshooting-toolkit)
10. [Interview Q&A](#10-interview-qa)

---

## 1. Process Management

### Concept

A **process** is a running instance of a program. The OS assigns each process a unique **PID** (Process ID) and manages its lifecycle.

### Process States

```text
NEW → READY → RUNNING → WAITING → TERMINATED
                  ↑          |
                  └──────────┘  (I/O complete)
```

| State | Description |
|---|---|
| New | Process being created |
| Ready | Waiting for CPU time |
| Running | Currently executing on CPU |
| Waiting/Blocked | Waiting for I/O or event |
| Terminated | Execution complete |

### Key Commands

```bash
# List processes
ps aux                    # All processes, detailed
ps -ef                    # Full format listing
top                       # Real-time process monitor
htop                      # Interactive process viewer (install separately)

# Process tree
pstree -p                 # Show process tree with PIDs
pstree -a                 # Show command-line arguments

# Find process by name
pgrep nginx               # Returns PID(s)
pidof nginx               # Same, slightly different output

# Kill processes
kill <PID>                # Send SIGTERM (graceful)
kill -9 <PID>             # Send SIGKILL (force)
kill -15 <PID>            # Send SIGTERM explicitly
killall nginx             # Kill all processes named nginx
pkill -f "python script"  # Kill by pattern match

# Background/foreground
command &                 # Run in background
jobs                      # List background jobs
fg %1                     # Bring job 1 to foreground
bg %1                     # Resume job 1 in background
nohup command &           # Run immune to hangup signal
disown %1                 # Detach job from shell

# Process priority
nice -n 10 command        # Start with lower priority (10)
renice -n -5 -p <PID>     # Change priority of running process
```

### /proc Filesystem

```bash
cat /proc/<PID>/status    # Process status
cat /proc/<PID>/cmdline   # Command that started process
cat /proc/<PID>/maps      # Memory map
cat /proc/<PID>/fd/       # Open file descriptors
cat /proc/cpuinfo         # CPU information
cat /proc/meminfo         # Memory information
cat /proc/loadavg         # System load averages
```

### Signals

| Signal | Number | Default Action | Use Case |
|---|---|---|---|
| SIGHUP | 1 | Terminate | Reload config (daemons) |
| SIGINT | 2 | Terminate | Ctrl+C |
| SIGQUIT | 3 | Core dump | Ctrl+\ |
| SIGKILL | 9 | Terminate (cannot catch) | Force kill |
| SIGTERM | 15 | Terminate (can catch) | Graceful shutdown |
| SIGSTOP | 19 | Stop (cannot catch) | Pause process |
| SIGCONT | 18 | Continue | Resume paused process |
| SIGUSR1/2 | 10/12 | Terminate | User-defined |

### Fork vs Exec

```bash
# fork() — creates a copy of the current process
# exec() — replaces current process image with new program
# Together: fork-exec pattern (how shells spawn commands)

# Example: shell runs `ls`
# 1. Shell calls fork() → child process created
# 2. Child calls exec("ls") → child becomes ls
# 3. Parent (shell) waits for child to finish
```

---

## 2. Memory Management

### Virtual Memory

Each process gets its own **virtual address space** (typically 4GB on 32-bit, 128TB on 64-bit). The OS maps virtual addresses to physical RAM via **page tables**.

```text
Virtual Address Space (per process):
┌─────────────────┐ High address
│   Kernel Space  │
├─────────────────┤
│      Stack      │ ← grows downward
│        ↓        │
│   (free space)  │
│        ↑        │
│      Heap       │ ← grows upward (malloc/new)
├─────────────────┤
│  BSS Segment    │ (uninitialized globals)
├─────────────────┤
│  Data Segment   │ (initialized globals)
├─────────────────┤
│  Text Segment   │ (code — read-only)
└─────────────────┘ Low address (0x0)
```

### Memory Commands

```bash
# Memory overview
free -h                   # Human-readable memory usage
cat /proc/meminfo         # Detailed memory info
vmstat -s                 # Virtual memory statistics

# Per-process memory
ps aux --sort=-%mem | head -10   # Top memory consumers
pmap <PID>                # Memory map of process
cat /proc/<PID>/status | grep -i vm  # VM stats for process

# Memory leaks / analysis
valgrind --leak-check=full ./program   # Detect memory leaks

# Swap
swapon --show             # Show swap usage
mkswap /swapfile          # Create swap space
swapon /swapfile          # Enable swap
```

### Paging vs Segmentation

| Concept | Paging | Segmentation |
|---|---|---|
| Division | Fixed-size pages (4KB typical) | Variable-size segments |
| Fragmentation | Internal fragmentation | External fragmentation |
| Addressing | Page number + offset | Segment number + offset |
| Use | Modern OS memory management | Logical program structure |

### OOM Killer

When RAM is exhausted, the Linux **OOM (Out-of-Memory) Killer** terminates processes to free memory.

```bash
# Check OOM killer logs
dmesg | grep -i "oom"
journalctl -k | grep -i "oom"

# OOM score (higher = more likely to be killed)
cat /proc/<PID>/oom_score
cat /proc/<PID>/oom_adj   # Adjust OOM score (-17 = never kill)
```

---

## 3. Threads vs Processes

### Key Differences

| Aspect | Process | Thread |
|---|---|---|
| Memory | Separate address space | Shared address space |
| Creation cost | High (fork) | Low (pthread_create) |
| Communication | IPC (pipes, sockets, shared mem) | Shared variables |
| Crash isolation | Crash doesn't affect others | Crash can kill all threads |
| Context switch | Expensive | Cheaper |
| Use case | Isolation needed | Parallelism within app |

### Thread Commands

```bash
# View threads of a process
ps -eLf | grep <PID>      # List threads
top -H -p <PID>           # Show threads in top
ls /proc/<PID>/task/      # Each subdirectory = one thread

# Thread count
cat /proc/<PID>/status | grep Threads
```

### IPC Mechanisms

```bash
# Pipes
ls | grep txt             # Anonymous pipe
mkfifo mypipe             # Named pipe (FIFO)

# Shared memory
ipcs -m                   # List shared memory segments
ipcrm -m <shmid>          # Remove shared memory

# Message queues
ipcs -q                   # List message queues

# Semaphores
ipcs -s                   # List semaphores
```

---

## 4. CPU Scheduling

### Scheduling Algorithms

| Algorithm | Description | Pros | Cons |
|---|---|---|---|
| FCFS | First Come First Served | Simple | Convoy effect |
| SJF | Shortest Job First | Optimal avg wait | Starvation, needs burst time |
| SRTF | Shortest Remaining Time First | Preemptive SJF | High overhead |
| Round Robin | Time quantum per process | Fair, responsive | High context switch overhead |
| Priority | Higher priority runs first | Flexible | Starvation |
| Multilevel Queue | Multiple queues by type | Flexible | Complex |
| CFS | Completely Fair Scheduler (Linux) | Fair CPU time | Complex implementation |

### Linux CFS (Completely Fair Scheduler)

Linux uses **CFS** since kernel 2.6.23. It uses a **red-black tree** ordered by `vruntime` (virtual runtime). The process with the smallest `vruntime` runs next.

```bash
# Check scheduler info
cat /proc/<PID>/sched     # Scheduling statistics
chrt -p <PID>             # Show scheduling policy
chrt -f -p 50 <PID>       # Set FIFO real-time priority 50
```

### Load Average

```bash
uptime                    # Shows 1, 5, 15 min load averages
# Load avg = 1.0 on single-core = 100% utilized
# Load avg = 2.0 on dual-core = 100% utilized
# Load avg > num_cores = overloaded
```

---

## 5. File Systems

### Linux File System Hierarchy

```text
/                   Root
├── bin/            Essential binaries (ls, cp, mv)
├── sbin/           System binaries (fdisk, ifconfig)
├── etc/            Configuration files
├── home/           User home directories
├── var/            Variable data (logs, spool)
├── tmp/            Temporary files
├── usr/            User programs and data
│   ├── bin/        Non-essential binaries
│   ├── lib/        Libraries
│   └── local/      Locally installed software
├── lib/            Shared libraries
├── dev/            Device files
├── proc/           Virtual filesystem (process info)
├── sys/            Virtual filesystem (kernel/hardware)
├── mnt/            Mount points
└── opt/            Optional/third-party software
```

### File System Commands

```bash
# Disk usage
df -h                     # Disk space by filesystem
du -sh /var/log           # Size of directory
du -sh * | sort -rh | head -10  # Top 10 largest items

# Inodes
df -i                     # Inode usage
ls -i file.txt            # Show inode number
stat file.txt             # Full file metadata

# Find files
find / -name "*.log" -mtime +7    # Logs older than 7 days
find / -size +100M                # Files larger than 100MB
find / -user root -perm -4000     # SUID files owned by root

# File types
file myfile               # Determine file type
lsof                      # List open files
lsof -p <PID>             # Files opened by process
lsof -i :80               # Process using port 80

# Links
ln file.txt hardlink.txt  # Hard link
ln -s file.txt symlink.txt # Symbolic link
readlink symlink.txt      # Show symlink target
```

### Inodes

An **inode** stores file metadata (permissions, owner, timestamps, block pointers) but NOT the filename. The directory maps filenames to inode numbers.

```bash
# Inode exhaustion (can fill disk even with space available)
df -i                     # Check inode usage
# Fix: delete many small files, or reformat with more inodes
```

---

## 6. Permissions & Security

### Permission Model

```text
-rwxr-xr--  1  owner  group  size  date  filename
│└──┴──┴──┘
│  u   g   o
│  user group others
│
└── file type: - (file), d (dir), l (symlink), c (char dev), b (block dev)
```

### Numeric (Octal) Permissions

| Octal | Binary | Permissions |
|---|---|---|
| 7 | 111 | rwx |
| 6 | 110 | rw- |
| 5 | 101 | r-x |
| 4 | 100 | r-- |
| 0 | 000 | --- |

```bash
chmod 755 file.sh         # rwxr-xr-x
chmod 644 file.txt        # rw-r--r--
chmod +x script.sh        # Add execute for all
chmod u+x,g-w file        # User add exec, group remove write
chown user:group file     # Change owner and group
chgrp developers file     # Change group only

# Special permissions
chmod 4755 file           # SUID (run as owner)
chmod 2755 dir            # SGID (new files inherit group)
chmod 1777 /tmp           # Sticky bit (only owner can delete)

# Default permissions
umask                     # Show current umask
umask 022                 # Set umask (files=644, dirs=755)
```

### sudo & su

```bash
su - username             # Switch to user (full login)
sudo command              # Run as root
sudo -u user command      # Run as specific user
sudo -l                   # List allowed sudo commands
visudo                    # Edit sudoers file safely
```

### SSH

```bash
ssh user@host             # Connect to remote host
ssh -p 2222 user@host     # Custom port
ssh -i ~/.ssh/key.pem user@host  # Use specific key
ssh-keygen -t ed25519     # Generate SSH key pair
ssh-copy-id user@host     # Copy public key to server
scp file.txt user@host:/path/  # Secure copy
rsync -avz src/ user@host:/dst/  # Sync files
```

---

## 7. Networking Commands

### Essential Networking Tools

```bash
# IP and interfaces
ip addr show              # Show IP addresses (modern)
ip link show              # Show network interfaces
ifconfig                  # Legacy (deprecated)
ip route show             # Routing table
route -n                  # Legacy routing table

# DNS
nslookup google.com       # DNS lookup
dig google.com            # Detailed DNS query
dig +short google.com     # Just the IP
host google.com           # Simple DNS lookup
cat /etc/resolv.conf      # DNS server config
cat /etc/hosts            # Local hostname resolution

# Connectivity
ping -c 4 google.com      # ICMP ping (4 packets)
traceroute google.com     # Trace network path
tracepath google.com      # Similar, no root needed
mtr google.com            # Continuous traceroute

# Ports and connections
ss -tulnp                 # Show listening ports (modern)
netstat -tulnp            # Legacy equivalent
ss -s                     # Socket statistics
lsof -i :80               # Process on port 80
nc -zv host 80            # Test if port is open
telnet host 80            # Test TCP connection

# Bandwidth and traffic
iftop                     # Real-time bandwidth by connection
nethogs                   # Bandwidth by process
iperf3 -s                 # Bandwidth test server
iperf3 -c server_ip       # Bandwidth test client
tcpdump -i eth0           # Capture packets
tcpdump -i eth0 port 80   # Capture HTTP traffic
wireshark                 # GUI packet analyzer

# HTTP
curl -I https://example.com        # HTTP headers only
curl -X POST -d '{"key":"val"}' -H "Content-Type: application/json" url
wget https://example.com/file.zip  # Download file
```

### Firewall

```bash
# iptables (traditional)
iptables -L               # List rules
iptables -A INPUT -p tcp --dport 80 -j ACCEPT  # Allow port 80
iptables -A INPUT -j DROP # Drop all other input

# ufw (Ubuntu Firewall — simpler)
ufw status
ufw allow 22/tcp
ufw deny 23
ufw enable

# firewalld (RHEL/CentOS)
firewall-cmd --list-all
firewall-cmd --add-port=80/tcp --permanent
firewall-cmd --reload
```

---

## 8. Shell Scripting

### Script Basics

```bash
#!/bin/bash
# Shebang line — specifies interpreter

# Variables
NAME="World"
echo "Hello, $NAME"
echo "Hello, ${NAME}!"    # Braces for clarity

# Read input
read -p "Enter name: " USER_NAME

# Command substitution
DATE=$(date +%Y-%m-%d)
FILES=$(ls -1 | wc -l)

# Arithmetic
COUNT=5
((COUNT++))
RESULT=$((10 * 3 + 2))
echo $RESULT              # 32
```

### Conditionals

```bash
# if/elif/else
if [ "$1" == "hello" ]; then
    echo "Hello back!"
elif [ "$1" == "bye" ]; then
    echo "Goodbye!"
else
    echo "Unknown: $1"
fi

# File tests
if [ -f "/etc/passwd" ]; then echo "File exists"; fi
if [ -d "/tmp" ]; then echo "Directory exists"; fi
if [ -r file.txt ]; then echo "Readable"; fi
if [ -x script.sh ]; then echo "Executable"; fi
if [ -s file.txt ]; then echo "Non-empty"; fi

# String tests
if [ -z "$VAR" ]; then echo "Empty string"; fi
if [ -n "$VAR" ]; then echo "Non-empty string"; fi
if [[ "$STR" == *"pattern"* ]]; then echo "Contains pattern"; fi

# Numeric comparisons
if [ $A -eq $B ]; then echo "Equal"; fi
if [ $A -ne $B ]; then echo "Not equal"; fi
if [ $A -lt $B ]; then echo "Less than"; fi
if [ $A -gt $B ]; then echo "Greater than"; fi
if [ $A -le $B ]; then echo "Less or equal"; fi
if [ $A -ge $B ]; then echo "Greater or equal"; fi
```

### Loops

```bash
# for loop
for i in 1 2 3 4 5; do
    echo "Item: $i"
done

# C-style for loop
for ((i=0; i<10; i++)); do
    echo $i
done

# Loop over files
for file in /var/log/*.log; do
    echo "Processing: $file"
done

# while loop
COUNT=0
while [ $COUNT -lt 5 ]; do
    echo "Count: $COUNT"
    ((COUNT++))
done

# Read file line by line
while IFS= read -r line; do
    echo "$line"
done < input.txt

# until loop
until [ $COUNT -ge 10 ]; do
    ((COUNT++))
done
```

### Functions

```bash
# Define function
greet() {
    local name="$1"       # local variable
    echo "Hello, $name!"
    return 0              # exit code
}

# Call function
greet "Alice"

# Function with return value (via echo)
get_date() {
    echo $(date +%Y-%m-%d)
}
TODAY=$(get_date)
```

### Arrays

```bash
# Declare array
FRUITS=("apple" "banana" "cherry")

# Access elements
echo ${FRUITS[0]}         # apple
echo ${FRUITS[@]}         # all elements
echo ${#FRUITS[@]}        # length

# Add element
FRUITS+=("date")

# Loop over array
for fruit in "${FRUITS[@]}"; do
    echo $fruit
done

# Associative array (bash 4+)
declare -A AGES
AGES["Alice"]=30
AGES["Bob"]=25
echo ${AGES["Alice"]}
```

### Error Handling

```bash
#!/bin/bash
set -e                    # Exit on any error
set -u                    # Error on undefined variables
set -o pipefail           # Pipe fails if any command fails
set -x                    # Debug: print each command

# Trap errors
trap 'echo "Error on line $LINENO"' ERR
trap 'cleanup' EXIT       # Run cleanup on exit

cleanup() {
    rm -f /tmp/tempfile
    echo "Cleanup done"
}

# Check exit codes
command || { echo "Command failed"; exit 1; }
command && echo "Success"
```

### Useful One-Liners

```bash
# Find and replace in files
sed -i 's/old/new/g' file.txt
find . -name "*.txt" -exec sed -i 's/old/new/g' {} \;

# Extract columns
awk '{print $1, $3}' file.txt
awk -F',' '{print $2}' csv_file.csv

# Sort and unique
sort file.txt | uniq -c | sort -rn   # Count occurrences

# Process log files
grep "ERROR" app.log | tail -100
grep -c "ERROR" app.log               # Count errors
awk '/ERROR/{count++} END{print count}' app.log

# Disk cleanup
find /tmp -mtime +7 -delete           # Delete files older than 7 days
find . -name "*.pyc" -delete          # Delete Python cache files

# Monitor log in real-time
tail -f /var/log/syslog
tail -f /var/log/nginx/access.log | grep "500"
```

---

## 9. Troubleshooting Toolkit

### System Performance

```bash
# CPU
top                       # Real-time CPU/memory
mpstat -P ALL 1           # Per-CPU statistics
sar -u 1 5                # CPU utilization (5 samples)
perf top                  # Performance profiling

# Memory
free -h                   # Memory overview
vmstat 1 5                # Virtual memory stats
sar -r 1 5                # Memory utilization

# Disk I/O
iostat -x 1               # Disk I/O statistics
iotop                     # I/O by process
dstat                     # Combined system stats

# Network
ss -s                     # Socket summary
netstat -s                # Network statistics
sar -n DEV 1 5            # Network interface stats
```

### Common Troubleshooting Scenarios

```bash
# High CPU usage
top                       # Identify PID
ps aux --sort=-%cpu | head -5
strace -p <PID>           # Trace system calls
perf record -p <PID>      # Profile process

# High memory usage
ps aux --sort=-%mem | head -5
cat /proc/<PID>/status | grep VmRSS
pmap -x <PID>             # Detailed memory map

# Disk full
df -h                     # Find full filesystem
du -sh /* 2>/dev/null | sort -rh | head -10  # Find large dirs
lsof | grep deleted       # Files deleted but still open

# Port already in use
ss -tulnp | grep :8080
lsof -i :8080
fuser 8080/tcp            # Find process using port

# Service not starting
systemctl status nginx
journalctl -u nginx -n 50 --no-pager
systemctl restart nginx

# Network connectivity
ping 8.8.8.8              # Test internet
ping gateway_ip           # Test gateway
traceroute 8.8.8.8        # Trace path
dig @8.8.8.8 google.com   # Test DNS with specific server
```

### Log Files

```bash
# System logs
/var/log/syslog           # General system log (Debian/Ubuntu)
/var/log/messages         # General system log (RHEL/CentOS)
/var/log/auth.log         # Authentication log
/var/log/kern.log         # Kernel log
/var/log/dmesg            # Boot messages

# Application logs
/var/log/nginx/           # Nginx logs
/var/log/apache2/         # Apache logs
/var/log/mysql/           # MySQL logs

# Systemd journal
journalctl -f             # Follow journal
journalctl -u service     # Service-specific logs
journalctl --since "1 hour ago"
journalctl -p err         # Only errors
```

---

## 10. Interview Q&A

### Q1: What is the difference between a process and a thread?

**Answer:**
- A **process** is an independent program in execution with its own memory space, file descriptors, and resources.
- A **thread** is a lightweight unit of execution within a process, sharing the process's memory and resources.
- Threads are faster to create/destroy and communicate via shared memory; processes are isolated and communicate via IPC.
- A crash in one thread can bring down the entire process; a crash in one process doesn't affect others.

**Follow-up:** *When would you use multiple processes vs multiple threads?*
- Use **threads** for CPU-bound parallelism within a single application (e.g., parallel computation).
- Use **processes** when you need isolation (e.g., web server workers, microservices).

---

### Q2: What happens when you type `ls` in a terminal?

**Answer:**
1. Shell reads the command `ls`.
2. Shell calls `fork()` → creates a child process.
3. Child calls `exec("/bin/ls")` → replaces itself with the `ls` binary.
4. `ls` reads directory entries via `getdents()` syscall.
5. `ls` writes output to stdout (file descriptor 1).
6. `ls` exits with code 0.
7. Shell's `wait()` call returns; shell displays the next prompt.

---

### Q3: What is virtual memory and why is it useful?

**Answer:**
Virtual memory gives each process the illusion of having its own large, contiguous address space, independent of physical RAM.

Benefits:
- **Isolation:** Processes can't access each other's memory.
- **More memory than RAM:** Pages can be swapped to disk.
- **Simplified addressing:** Programs don't need to know physical addresses.
- **Memory-mapped files:** Files can be accessed like memory.

---

### Q4: Explain the Linux boot process.

**Answer:**
1. **BIOS/UEFI** — Power-on self-test, finds bootable device.
2. **Bootloader (GRUB)** — Loads kernel into memory.
3. **Kernel initialization** — Sets up memory, drivers, mounts root filesystem.
4. **init/systemd** — PID 1, starts all system services.
5. **Login prompt** — System ready for user login.

---

### Q5: What is a zombie process?

**Answer:**
A **zombie process** is a process that has finished execution but still has an entry in the process table because its parent hasn't called `wait()` to read its exit status.

```bash
ps aux | grep Z           # Find zombie processes
# Fix: kill the parent process, or fix parent to call wait()
```

---

### Q6: What is the difference between `kill -9` and `kill -15`?

**Answer:**
- `kill -15` (SIGTERM): Polite request to terminate. Process can catch it, clean up, and exit gracefully.
- `kill -9` (SIGKILL): Forceful termination. Cannot be caught or ignored. OS immediately removes the process. Use as last resort — no cleanup happens.

---

### Q7: How does `chmod 755` work?

**Answer:**
- `7` (owner) = 4+2+1 = read + write + execute
- `5` (group) = 4+0+1 = read + execute
- `5` (others) = 4+0+1 = read + execute

Result: Owner can do everything; group and others can read and execute but not write.

---

### Q8: What is an inode?

**Answer:**
An **inode** is a data structure that stores metadata about a file: permissions, owner, timestamps, size, and pointers to data blocks. It does NOT store the filename — that's stored in the directory entry.

Each filesystem has a fixed number of inodes. You can run out of inodes even if disk space is available (common with many small files).

---

### Q9: What is the difference between `>` and `>>` in shell?

**Answer:**
- `>` — Redirect stdout, **overwriting** the file.
- `>>` — Redirect stdout, **appending** to the file.
- `2>` — Redirect stderr.
- `2>&1` — Redirect stderr to same destination as stdout.
- `&>` — Redirect both stdout and stderr.

---

### Q10: How would you find the top 5 memory-consuming processes?

```bash
ps aux --sort=-%mem | head -6   # (header + 5 processes)
# or
top -b -n 1 | head -12
```

---

### Key Interview Points

- Know the difference between **hard links** and **symbolic links** (hard links share inode; symlinks are separate files pointing to a path).
- Understand **file descriptors**: 0=stdin, 1=stdout, 2=stderr.
- Know common **exit codes**: 0=success, 1=general error, 2=misuse, 126=not executable, 127=command not found.
- Understand **cron** for scheduled tasks: `crontab -e`, format: `min hour day month weekday command`.
- Know **systemd** basics: `systemctl start/stop/restart/status/enable/disable service`.
