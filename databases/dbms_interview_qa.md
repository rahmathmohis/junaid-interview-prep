# DBMS Interview Q&A - Complete Guide

## Interview Preparation Guide for Campus Placement
**Dayanand Sagar Engineering - 4th Year**

---

## 📑 Table of Contents

**Legend:** 🟢 Easy | 🟡 Medium | 🔴 Hard | ⏱️ Estimated Time

### BASIC LEVEL (Q1-Q15) ⏱️ 60-75 min
1. [🟢 What is DBMS?](#q1-what-is-dbms) ⏱️ 4 min
2. [🟢 Database vs DBMS vs RDBMS](#q2-database-vs-dbms-vs-rdbms) ⏱️ 5 min
3. [🟢 What is SQL?](#q3-what-is-sql) ⏱️ 4 min
4. [🟢 Types of SQL Commands](#q4-types-of-sql-commands) ⏱️ 5 min
5. [🟢 Primary Key vs Foreign Key](#q5-primary-key-vs-foreign-key) ⏱️ 5 min
6. [🟢 What is Normalization?](#q6-what-is-normalization) ⏱️ 5 min
7. [🟢 Normal Forms (1NF, 2NF, 3NF)](#q7-normal-forms-1nf-2nf-3nf) ⏱️ 6 min
8. [🟢 What are Constraints?](#q8-what-are-constraints) ⏱️ 5 min
9. [🟢 ACID Properties](#q9-acid-properties) ⏱️ 5 min
10. [🟢 What is a Transaction?](#q10-what-is-a-transaction) ⏱️ 4 min
11. [🟢 SELECT, WHERE, ORDER BY](#q11-select-where-order-by) ⏱️ 5 min
12. [🟢 Aggregate Functions](#q12-aggregate-functions) ⏱️ 5 min
13. [🟢 GROUP BY vs HAVING](#q13-group-by-vs-having) ⏱️ 5 min
14. [🟢 What are Indexes?](#q14-what-are-indexes) ⏱️ 4 min
15. [🟢 DELETE vs TRUNCATE vs DROP](#q15-delete-vs-truncate-vs-drop) ⏱️ 5 min

### INTERMEDIATE LEVEL (Q16-Q35) ⏱️ 90-110 min
16. [🟡 Types of Joins](#q16-types-of-joins) ⏱️ 6 min
17. [🟡 INNER vs OUTER JOIN](#q17-inner-vs-outer-join) ⏱️ 5 min
18. [🟡 Self Join and Cross Join](#q18-self-join-and-cross-join) ⏱️ 5 min
19. [🟡 Subqueries and Nested Queries](#q19-subqueries-and-nested-queries) ⏱️ 6 min
20. [🟡 Views in SQL](#q20-views-in-sql) ⏱️ 5 min
21. [🟡 Stored Procedures](#q21-stored-procedures) ⏱️ 5 min
22. [🟡 Triggers](#q22-triggers) ⏱️ 5 min
23. [🟡 Cursor in SQL](#q23-cursor-in-sql) ⏱️ 5 min
24. [🟡 BCNF (Boyce-Codd Normal Form)](#q24-bcnf-boyce-codd-normal-form) ⏱️ 6 min
25. [🟡 Functional Dependency](#q25-functional-dependency) ⏱️ 5 min
26. [🟡 Entity-Relationship Model](#q26-entity-relationship-model) ⏱️ 6 min
27. [🟡 Cardinality in DBMS](#q27-cardinality-in-dbms) ⏱️ 5 min
28. [🟡 Clustered vs Non-Clustered Index](#q28-clustered-vs-non-clustered-index) ⏱️ 5 min
29. [🟡 B-Tree and B+ Tree](#q29-b-tree-and-b-tree) ⏱️ 6 min
30. [🟡 Locking Mechanisms](#q30-locking-mechanisms) ⏱️ 5 min
31. [🟡 Deadlock](#q31-deadlock) ⏱️ 5 min
32. [🟡 UNION vs UNION ALL](#q32-union-vs-union-all) ⏱️ 4 min
33. [🟡 Window Functions](#q33-window-functions) ⏱️ 6 min
34. [🟡 CTE (Common Table Expression)](#q34-cte-common-table-expression) ⏱️ 5 min
35. [🟡 Data Warehousing Basics](#q35-data-warehousing-basics) ⏱️ 5 min

### ADVANCED LEVEL (Q36-Q50) ⏱️ 75-90 min
36. [🔴 Query Optimization Techniques](#q36-query-optimization-techniques) ⏱️ 6 min
37. [🔴 CAP Theorem](#q37-cap-theorem) ⏱️ 5 min
38. [🔴 NoSQL vs SQL](#q38-nosql-vs-sql) ⏱️ 6 min
39. [🔴 Sharding and Partitioning](#q39-sharding-and-partitioning) ⏱️ 6 min
40. [🔴 Replication](#q40-replication) ⏱️ 5 min
41. [🔴 Two-Phase Commit](#q41-two-phase-commit) ⏱️ 6 min
42. [🔴 Serializability](#q42-serializability) ⏱️ 6 min
43. [🔴 Phantom Read, Dirty Read](#q43-phantom-read-dirty-read) ⏱️ 5 min
44. [🔴 Isolation Levels](#q44-isolation-levels) ⏱️ 6 min
45. [🔴 Database Design Best Practices](#q45-database-design-best-practices) ⏱️ 5 min
46. [🔴 OLTP vs OLAP](#q46-oltp-vs-olap) ⏱️ 5 min
47. [🔴 Star Schema vs Snowflake Schema](#q47-star-schema-vs-snowflake-schema) ⏱️ 5 min
48. [🔴 Horizontal vs Vertical Scaling](#q48-horizontal-vs-vertical-scaling) ⏱️ 4 min
49. [🔴 Multi-Version Concurrency Control (MVCC)](#q49-multi-version-concurrency-control-mvcc) ⏱️ 6 min
50. [🔴 Database Backup and Recovery](#q50-database-backup-and-recovery) ⏱️ 5 min

### Quick Reference Sections
- [📊 Key Comparison Tables](#-key-comparison-tables)
- [🎯 Top 10 Most Asked Questions](#-top-10-most-asked-questions)
- [📝 SQL Syntax Cheat Sheet](#-sql-syntax-cheat-sheet)
- [💡 Interview Tips](#-interview-tips)

---

## BASIC LEVEL QUESTIONS

### Q1. What is DBMS? 🟢

**Definition:**
DBMS (Database Management System) is software that manages and organizes data in a structured way. It provides an interface for users to create, read, update, and delete data while ensuring data integrity, security, and concurrent access.

**Why it matters:**
Understanding DBMS fundamentals is essential as it forms the foundation of data management in modern applications. Every company uses databases to store critical business information.

**Real-World Example:**
```sql
-- Creating a database for a library management system
CREATE DATABASE LibraryDB;

USE LibraryDB;

CREATE TABLE Books (
    book_id INT PRIMARY KEY,
    title VARCHAR(100),
    author VARCHAR(50),
    published_year INT
);
```

**Key Advantages:**
- **Data Independence**: Application programs don't need to know data storage details
- **Data Sharing**: Multiple users can access data simultaneously
- **Data Security**: Access controls and authentication
- **Reduced Redundancy**: Avoid duplicate data storage

**Key Takeaway:**
DBMS provides structured, secure, and efficient data management with features like ACID properties, concurrent access, and data independence.

**⚡ Interviewer Expects:**
- A clear distinction between DBMS as software vs a database as data — many candidates conflate the two
- Mention of real-world DBMS products (MySQL, PostgreSQL, Oracle) and their role
- Understanding of why DBMS is preferred over flat-file systems (concurrency, integrity, security)

**🔍 Follow-up Questions:**
1. What is the difference between a DBMS and a file system?
2. Can you name the components of a DBMS (query processor, storage engine, transaction manager)?
3. What are the disadvantages of using a DBMS over a flat file?

**⚠️ Common Mistakes:**
- Saying "DBMS is a database" — DBMS is the software, the database is the data it manages
- Forgetting to mention concurrency control and data independence as key DBMS features
- Not knowing any real DBMS product names or their categories

**🧠 Edge Cases / Pitfalls:**
- SQLite is a DBMS but is serverless — it's embedded in the application, not a separate server process
- A spreadsheet (Excel) is NOT a DBMS even though it stores data — it lacks concurrency, integrity enforcement, and query optimization

---

### Q2. Database vs DBMS vs RDBMS 🟢

**Definition:**
- **Database**: Collection of organized data
- **DBMS**: Software to manage databases
- **RDBMS**: DBMS that stores data in tables with relationships

**Why it matters:**
Knowing the distinction helps in choosing the right technology stack and communicating effectively about database systems.

**Comparison Table:**

| Aspect | Database | DBMS | RDBMS |
|--------|----------|------|-------|
| **What is it?** | Data collection | Management software | Relational management software |
| **Structure** | Any format | Files/tables | Tables with relationships |
| **Examples** | Excel file, text file | File system, MongoDB | MySQL, PostgreSQL, Oracle |
| **Relationships** | May not have | Limited | Strong relationships via foreign keys |
| **ACID** | No | Partial | Full ACID compliance |

**Code Example:**
```sql
-- RDBMS example showing relationships
CREATE TABLE Customers (
    customer_id INT PRIMARY KEY,
    name VARCHAR(50)
);

CREATE TABLE Orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    order_date DATE,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id)
);
```

**Key Takeaway:**
RDBMS is a specialized DBMS that enforces relationships between tables using keys and maintains data integrity.

**⚡ Interviewer Expects:**
- A clear three-way distinction: Database (data) → DBMS (software) → RDBMS (relational software)
- Ability to name examples for each category and explain why RDBMS adds value over plain DBMS
- Understanding that RDBMS enforces referential integrity via foreign keys and supports SQL

**🔍 Follow-up Questions:**
1. Is MongoDB a DBMS or RDBMS? Why?
2. What makes a database "relational" — what does that actually mean?
3. Can a DBMS exist without being an RDBMS? Give an example.

**⚠️ Common Mistakes:**
- Using "database" and "DBMS" interchangeably — they are fundamentally different things
- Saying all DBMS are RDBMS — NoSQL systems like MongoDB are DBMS but not RDBMS
- Forgetting that RDBMS requires SQL support and enforces the relational model (tables, keys, joins)

**🧠 Edge Cases / Pitfalls:**
- NewSQL databases (CockroachDB, Google Spanner) are RDBMS but designed for horizontal scaling — they blur the line between RDBMS and NoSQL
- Some NoSQL databases (like FaunaDB) now support ACID transactions, making the RDBMS vs NoSQL distinction less clear-cut

---

### Q3. What is SQL? 🟢

**Definition:**
SQL (Structured Query Language) is a standard programming language used to communicate with relational databases. It allows you to create, manipulate, and query data stored in RDBMS.

**Why it matters:**
SQL is the universal language for interacting with databases. Mastering SQL is critical for any role involving data.

**SQL Operations:**
```sql
-- CREATE: Create new database objects
CREATE TABLE Students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT
);

-- INSERT: Add data
INSERT INTO Students VALUES (1, 'Alice', 20);

-- SELECT: Query data
SELECT * FROM Students WHERE age > 18;

-- UPDATE: Modify data
UPDATE Students SET age = 21 WHERE name = 'Alice';

-- DELETE: Remove data
DELETE FROM Students WHERE id = 1;
```

**Key Takeaway:**
SQL provides a declarative way to interact with databases - you specify what you want, not how to get it.

**⚡ Interviewer Expects:**
- Understanding that SQL is declarative (you describe the result, the optimizer decides how to get it)
- Awareness that SQL is a standard (ANSI SQL) but each RDBMS has dialect extensions
- Ability to distinguish SQL from a general-purpose programming language

**🔍 Follow-up Questions:**
1. What is the difference between SQL and NoSQL — is SQL a database or a language?
2. What does "declarative" mean in the context of SQL?
3. How does the SQL query optimizer decide how to execute a query?

**⚠️ Common Mistakes:**
- Saying "SQL is a database" — SQL is a language, not a database system
- Not knowing that SQL has a standard (ANSI/ISO SQL) and that MySQL, PostgreSQL, SQL Server each have their own extensions
- Confusing SQL with PL/SQL (Oracle's procedural extension) or T-SQL (Microsoft's extension)

**🧠 Edge Cases / Pitfalls:**
- SQL is Turing-complete when combined with procedural extensions (PL/SQL, T-SQL), but plain SQL SELECT is not
- The same SQL query can produce different execution plans on different databases — the optimizer is database-specific
- NULL handling in SQL is three-valued logic (TRUE, FALSE, UNKNOWN) — a common source of bugs

---

### Q4. Types of SQL Commands 🟢

**Definition:**
SQL commands are categorized into five types based on their functionality:

1. **DDL (Data Definition Language)**: Structure operations
2. **DML (Data Manipulation Language)**: Data operations
3. **DCL (Data Control Language)**: Permission operations
4. **TCL (Transaction Control Language)**: Transaction operations
5. **DQL (Data Query Language)**: Query operations

**Why it matters:**
Understanding command categories helps in database design, security, and transaction management.

**Command Categories:**

| Category | Commands | Purpose | Example |
|----------|----------|---------|---------|
| **DDL** | CREATE, ALTER, DROP, TRUNCATE | Define schema | `CREATE TABLE` |
| **DML** | INSERT, UPDATE, DELETE | Manipulate data | `INSERT INTO` |
| **DCL** | GRANT, REVOKE | Control access | `GRANT SELECT` |
| **TCL** | COMMIT, ROLLBACK, SAVEPOINT | Manage transactions | `COMMIT;` |
| **DQL** | SELECT | Query data | `SELECT * FROM` |

**Code Examples:**
```sql
-- DDL: Define structure
CREATE TABLE Employees (id INT, name VARCHAR(50));
ALTER TABLE Employees ADD salary DECIMAL(10,2);
DROP TABLE Employees;

-- DML: Manipulate data
INSERT INTO Employees VALUES (1, 'John', 50000);
UPDATE Employees SET salary = 55000 WHERE id = 1;
DELETE FROM Employees WHERE id = 1;

-- DCL: Control access
GRANT SELECT ON Employees TO user1;
REVOKE SELECT ON Employees FROM user1;

-- TCL: Manage transactions
BEGIN TRANSACTION;
UPDATE Accounts SET balance = balance - 100 WHERE id = 1;
COMMIT;

-- DQL: Query data
SELECT name, salary FROM Employees WHERE salary > 40000;
```

**Key Takeaway:**
SQL commands are organized by purpose - DDL for structure, DML for data, DCL for security, TCL for transactions, DQL for queries.

**⚡ Interviewer Expects:**
- Correct classification of each command into its category without hesitation
- Understanding of which commands are auto-committed (DDL) vs transactional (DML)
- Knowing that TRUNCATE is DDL (not DML) — a very common interview trap

**🔍 Follow-up Questions:**
1. Why is TRUNCATE classified as DDL and not DML?
2. Can you ROLLBACK a DDL statement like DROP TABLE?
3. What is the difference between GRANT and REVOKE in terms of security model?

**⚠️ Common Mistakes:**
- Classifying TRUNCATE as DML — it is DDL because it implicitly commits and cannot be rolled back in most databases
- Forgetting that SELECT is sometimes classified as DQL (separate from DML) — some interviewers consider it part of DML
- Not knowing that DDL statements cause an implicit COMMIT in MySQL

**🧠 Edge Cases / Pitfalls:**
- In PostgreSQL, DDL statements CAN be rolled back within a transaction — unlike MySQL where DDL auto-commits
- MERGE (UPSERT) is a DML command that combines INSERT, UPDATE, and DELETE — often forgotten
- SAVEPOINT is TCL but is not a standalone command — it only works within an active transaction

---

### Q5. Primary Key vs Foreign Key 🟢

**Definition:**
- **Primary Key**: Unique identifier for each record in a table (cannot be NULL)
- **Foreign Key**: Field in one table that references the primary key of another table

**Why it matters:**
Keys establish relationships between tables and maintain referential integrity, which is fundamental to relational database design.

**Comparison:**

| Aspect | Primary Key | Foreign Key |
|--------|-------------|-------------|
| **Purpose** | Uniquely identifies records | Creates relationships |
| **Uniqueness** | Must be unique | Can have duplicates |
| **NULL** | Cannot be NULL | Can be NULL |
| **Count** | One per table | Multiple allowed |
| **Example** | Employee_ID | Department_ID (references Departments) |

**Code Example:**
```sql
-- Primary Key example
CREATE TABLE Departments (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50)
);

-- Foreign Key example
CREATE TABLE Employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES Departments(dept_id)
);

-- Insert data
INSERT INTO Departments VALUES (1, 'IT'), (2, 'HR');
INSERT INTO Employees VALUES (101, 'Alice', 1), (102, 'Bob', 2);

-- Foreign key constraint prevents invalid references
-- INSERT INTO Employees VALUES (103, 'Charlie', 999); -- ERROR: dept_id 999 doesn't exist
```

**Key Takeaway:**
Primary keys ensure unique records; Foreign keys link tables and maintain referential integrity.

**⚡ Interviewer Expects:**
- Clear explanation of referential integrity — what happens when you try to delete a parent row that has child rows
- Knowledge of ON DELETE CASCADE, ON DELETE SET NULL, ON DELETE RESTRICT behaviors
- Understanding that a foreign key can reference a unique key, not just a primary key

**🔍 Follow-up Questions:**
1. What happens if you try to delete a row that is referenced by a foreign key?
2. Can a foreign key reference a non-primary key column?
3. What is a composite primary key and when would you use one?

**⚠️ Common Mistakes:**
- Saying foreign keys must reference primary keys only — they can reference any UNIQUE constraint
- Forgetting that a table can have only ONE primary key but MULTIPLE foreign keys
- Not mentioning referential integrity actions (CASCADE, SET NULL, RESTRICT) when discussing foreign keys

**🧠 Edge Cases / Pitfalls:**
- A foreign key column CAN be NULL (meaning "no relationship"), which is valid and common
- Circular foreign key references are possible (A references B, B references A) but require careful handling during inserts
- In MySQL with InnoDB, foreign key checks can be temporarily disabled with `SET FOREIGN_KEY_CHECKS=0` — useful for bulk loads but dangerous if misused

---

### Q6. What is Normalization? 🟢

**Definition:**
Normalization is the process of organizing data in a database to reduce redundancy and improve data integrity. It involves dividing large tables into smaller ones and defining relationships between them.

**Why it matters:**
Normalized databases avoid update anomalies, save storage space, and maintain data consistency.

**Goals of Normalization:**
1. Eliminate redundant data
2. Ensure data dependencies make sense
3. Reduce insert/update/delete anomalies

**Example - Before Normalization:**
```sql
-- Unnormalized table with redundancy
CREATE TABLE Orders_Bad (
    order_id INT,
    customer_name VARCHAR(50),
    customer_email VARCHAR(50),
    product_name VARCHAR(50),
    product_price DECIMAL(10,2)
);

-- Problem: Customer info repeated for every order
INSERT INTO Orders_Bad VALUES 
(1, 'Alice', 'alice@email.com', 'Laptop', 999.99),
(2, 'Alice', 'alice@email.com', 'Mouse', 25.99),  -- Redundant customer data
(3, 'Bob', 'bob@email.com', 'Keyboard', 75.00);
```

**After Normalization:**
```sql
-- Normalized design
CREATE TABLE Customers (
    customer_id INT PRIMARY KEY,
    name VARCHAR(50),
    email VARCHAR(50)
);

CREATE TABLE Products (
    product_id INT PRIMARY KEY,
    name VARCHAR(50),
    price DECIMAL(10,2)
);

CREATE TABLE Orders (
    order_id INT PRIMARY KEY,
    customer_id INT,
    product_id INT,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES Products(product_id)
);
```

**Key Takeaway:**
Normalization eliminates redundancy by splitting data into related tables, improving data integrity and efficiency.

**⚡ Interviewer Expects:**
- Not just knowing WHAT normalization is, but WHEN to denormalize — this is what separates junior from senior candidates
- Understanding that normalization is a design trade-off: more joins = slower reads but less redundancy
- Real-world awareness: analytics/reporting databases (OLAP) are often intentionally denormalized for query speed

**🔍 Follow-up Questions:**
1. When would you intentionally denormalize a database?
2. What are the three types of anomalies that normalization prevents?
3. Is a fully normalized database always the best design? Why or why not?

**⚠️ Common Mistakes:**
- Thinking normalization is always the right answer — in read-heavy systems (data warehouses, reporting), denormalization is preferred
- Not knowing the three anomalies: insertion anomaly, update anomaly, deletion anomaly
- Stopping at 3NF without knowing BCNF exists and when it matters

**🧠 Edge Cases / Pitfalls:**
- Over-normalization can kill performance: a query that needs 8 JOINs to get basic data is a design smell
- Denormalization is a deliberate choice, not a mistake — caching frequently joined data in a single table is a valid optimization
- NoSQL databases are inherently denormalized — document databases embed related data to avoid joins entirely

---

### Q7. Normal Forms (1NF, 2NF, 3NF) 🟢

**Definition:**
Normal forms are progressive levels of database normalization, each building on the previous:

**1NF (First Normal Form):**
- Each column contains atomic (indivisible) values
- No repeating groups
- Each row is unique

**2NF (Second Normal Form):**
- Must be in 1NF
- No partial dependencies (all non-key attributes fully depend on primary key)

**3NF (Third Normal Form):**
- Must be in 2NF
- No transitive dependencies (non-key attributes don't depend on other non-key attributes)

**Why it matters:**
Each normal form removes specific types of anomalies and redundancy.

**Examples:**

**Violates 1NF (Non-atomic values):**
```sql
-- BAD: Phone column has multiple values
CREATE TABLE Students_Bad (
    id INT,
    name VARCHAR(50),
    phones VARCHAR(100)  -- "123-456, 789-012" - NOT ATOMIC
);
```

**1NF Corrected:**
```sql
CREATE TABLE Students (
    id INT,
    name VARCHAR(50),
    PRIMARY KEY (id)
);

CREATE TABLE StudentPhones (
    id INT,
    phone VARCHAR(15),
    PRIMARY KEY (id, phone),
    FOREIGN KEY (id) REFERENCES Students(id)
);
```

**Violates 2NF (Partial dependency):**
```sql
-- Composite key (student_id, course_id)
-- instructor_name depends only on course_id (partial dependency)
CREATE TABLE Enrollments_Bad (
    student_id INT,
    course_id INT,
    student_name VARCHAR(50),
    instructor_name VARCHAR(50),  -- Depends only on course_id
    PRIMARY KEY (student_id, course_id)
);
```

**2NF Corrected:**
```sql
CREATE TABLE Students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(50)
);

CREATE TABLE Courses (
    course_id INT PRIMARY KEY,
    instructor_name VARCHAR(50)
);

CREATE TABLE Enrollments (
    student_id INT,
    course_id INT,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);
```

**Violates 3NF (Transitive dependency):**
```sql
-- department_location depends on department_id (transitive dependency)
CREATE TABLE Employees_Bad (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    department_id INT,
    department_location VARCHAR(50)  -- Depends on department_id, not emp_id
);
```

**3NF Corrected:**
```sql
CREATE TABLE Departments (
    department_id INT PRIMARY KEY,
    location VARCHAR(50)
);

CREATE TABLE Employees (
    emp_id INT PRIMARY KEY,
    emp_name VARCHAR(50),
    department_id INT,
    FOREIGN KEY (department_id) REFERENCES Departments(department_id)
);
```

**Key Takeaway:**
1NF = atomic values, 2NF = no partial dependencies, 3NF = no transitive dependencies.

**⚡ Interviewer Expects:**
- Ability to identify violations in a given table schema — not just recite definitions
- Understanding that 2NF only applies to tables with composite primary keys (single-column PKs are automatically in 2NF)
- Ability to walk through a concrete example of converting a table from unnormalized to 3NF step by step

**🔍 Follow-up Questions:**
1. If a table has a single-column primary key, can it violate 2NF? Why or why not?
2. Given this table: `(StudentID, CourseID, StudentName, CourseName, Grade)` — what normal form violations exist?
3. What is the difference between 3NF and BCNF?

**⚠️ Common Mistakes:**
- Saying a single-column PK table can violate 2NF — it cannot, because partial dependency requires a composite key
- Confusing partial dependency (2NF) with transitive dependency (3NF) — they are different concepts
- Not being able to identify which normal form a given table violates when shown a schema

**🧠 Edge Cases / Pitfalls:**
- A table can be in 3NF but NOT in BCNF — this happens when there are multiple overlapping candidate keys
- 4NF and 5NF exist (dealing with multi-valued dependencies and join dependencies) but are rarely asked in interviews
- Decomposing to higher normal forms can sometimes lose information — lossless decomposition must be verified

---

### Q8. What are Constraints? 🟢

**Definition:**
Constraints are rules applied to database columns to enforce data integrity and validity. They ensure that data entered into the database meets specific criteria.

**Why it matters:**
Constraints prevent invalid data from entering the database, maintaining data quality and consistency.

**Types of Constraints:**

| Constraint | Purpose | Example |
|------------|---------|---------|
| **NOT NULL** | Column cannot have NULL values | `age INT NOT NULL` |
| **UNIQUE** | All values must be unique | `email VARCHAR(50) UNIQUE` |
| **PRIMARY KEY** | Unique identifier (NOT NULL + UNIQUE) | `id INT PRIMARY KEY` |
| **FOREIGN KEY** | Links to another table | `FOREIGN KEY (dept_id) REFERENCES Departments(id)` |
| **CHECK** | Values must satisfy a condition | `CHECK (age >= 18)` |
| **DEFAULT** | Default value if none provided | `status VARCHAR(20) DEFAULT 'active'` |

**Code Examples:**
```sql
CREATE TABLE Employees (
    emp_id INT PRIMARY KEY,                    -- PRIMARY KEY
    emp_name VARCHAR(50) NOT NULL,             -- NOT NULL
    email VARCHAR(100) UNIQUE,                 -- UNIQUE
    age INT CHECK (age >= 18 AND age <= 65),   -- CHECK
    department_id INT,
    salary DECIMAL(10,2) DEFAULT 30000.00,     -- DEFAULT
    status VARCHAR(20) DEFAULT 'active',
    FOREIGN KEY (department_id) REFERENCES Departments(dept_id)  -- FOREIGN KEY
);

-- Test constraints
INSERT INTO Employees (emp_id, emp_name, email, age) 
VALUES (1, 'Alice', 'alice@company.com', 25);  -- Success

-- INSERT INTO Employees (emp_id, emp_name, age) 
-- VALUES (2, NULL, 30);  -- ERROR: NOT NULL constraint

-- INSERT INTO Employees (emp_id, emp_name, email, age) 
-- VALUES (3, 'Bob', 'alice@company.com', 30);  -- ERROR: UNIQUE constraint

-- INSERT INTO Employees (emp_id, emp_name, email, age) 
-- VALUES (4, 'Charlie', 'charlie@company.com', 15);  -- ERROR: CHECK constraint
```

**Key Takeaway:**
Constraints enforce data integrity at the database level, preventing invalid data and maintaining consistency.

**⚡ Interviewer Expects:**
- Understanding that constraints are enforced at the database engine level, not just application level — this is a critical distinction
- Knowledge of the difference between column-level and table-level constraints
- Awareness that constraints can be deferred (checked at commit time) in some databases like PostgreSQL

**🔍 Follow-up Questions:**
1. What is the difference between a UNIQUE constraint and a PRIMARY KEY constraint?
2. Can a CHECK constraint reference another table? (Answer: No in standard SQL — use triggers for cross-table validation)
3. What happens to existing data when you add a NOT NULL constraint to a column that already has NULLs?

**⚠️ Common Mistakes:**
- Saying PRIMARY KEY = UNIQUE + NOT NULL is incomplete — a table can only have ONE primary key but multiple UNIQUE constraints
- Forgetting that UNIQUE constraints allow one NULL value (in most databases) because NULL ≠ NULL
- Not knowing that adding a constraint to an existing table with violating data will fail

**🧠 Edge Cases / Pitfalls:**
- In MySQL, a UNIQUE index and a UNIQUE constraint are the same thing internally — MySQL implements constraints as indexes
- CHECK constraints were ignored by MySQL until version 8.0.16 — older MySQL versions accepted but did not enforce them
- Deferrable constraints (PostgreSQL) allow you to temporarily violate a constraint within a transaction, checked only at COMMIT

---

### Q9. ACID Properties 🟢

**Definition:**
ACID is a set of properties that guarantee reliable transaction processing in databases:

- **A**tomicity: All or nothing - transaction either completes fully or not at all
- **C**onsistency: Database moves from one valid state to another
- **I**solation: Concurrent transactions don't interfere with each other
- **D**urability: Once committed, data persists even after system failure

**Why it matters:**
ACID properties ensure data reliability, especially critical for financial transactions, e-commerce, and banking systems.

**Real-World Example:**
```sql
-- Bank transfer: Move $100 from Account A to Account B
BEGIN TRANSACTION;

-- Atomicity: Both operations must succeed, or both must fail
UPDATE Accounts SET balance = balance - 100 WHERE account_id = 'A';
UPDATE Accounts SET balance = balance + 100 WHERE account_id = 'B';

-- If any error occurs, ROLLBACK ensures atomicity
-- If both succeed, COMMIT ensures durability
COMMIT;
```

**Detailed Explanation:**

**1. Atomicity:**
```sql
BEGIN TRANSACTION;
UPDATE Inventory SET quantity = quantity - 1 WHERE product_id = 1;
INSERT INTO Orders (product_id, customer_id) VALUES (1, 100);
-- If INSERT fails, UPDATE is rolled back automatically
COMMIT;
```

**2. Consistency:**
```sql
-- Constraint ensures consistency
ALTER TABLE Accounts ADD CONSTRAINT check_balance CHECK (balance >= 0);
-- Any transaction that violates this is rejected
```

**3. Isolation:**
```sql
-- Transaction 1
BEGIN TRANSACTION;
SELECT balance FROM Accounts WHERE id = 1;  -- Reads $1000
-- ... some processing ...
UPDATE Accounts SET balance = balance - 100 WHERE id = 1;
COMMIT;

-- Transaction 2 (concurrent)
-- Cannot see uncommitted changes from Transaction 1
BEGIN TRANSACTION;
SELECT balance FROM Accounts WHERE id = 1;  -- Still reads $1000 until T1 commits
COMMIT;
```

**4. Durability:**
```sql
COMMIT;  -- After this, data is permanently saved
-- Even if power fails immediately, changes persist
```

**Key Takeaway:**
ACID properties (Atomicity, Consistency, Isolation, Durability) ensure reliable and safe transaction processing in databases.

**⚡ Interviewer Expects:**
- Deep understanding of each property, especially Consistency — the most misunderstood of the four
- Knowing that Consistency is NOT about the database enforcing constraints alone — it means the application's business rules (invariants) are preserved before and after a transaction
- Understanding the trade-off: full ACID compliance has performance costs, which is why NoSQL systems often relax it

**🔍 Follow-up Questions:**
1. What is the difference between Atomicity and Durability — aren't they both about "saving" data?
2. How does the database implement Durability? (Answer: Write-Ahead Logging / WAL)
3. Which ACID property is most commonly sacrificed in distributed systems, and why?

**⚠️ Common Mistakes:**
- Saying Consistency means "the database is always consistent" — it actually means the database moves from one VALID state to another, where validity is defined by application-level invariants (e.g., total money in a bank never changes during a transfer)
- Confusing Isolation with Atomicity — Isolation is about concurrent transactions not seeing each other's intermediate states
- Not knowing HOW Durability is implemented (Write-Ahead Log / WAL, fsync to disk)

**🧠 Edge Cases / Pitfalls:**
- The "C" in ACID is the responsibility of the APPLICATION, not just the database — the DB enforces constraints, but business rules (like "account balance must equal sum of all transactions") are the app's job
- BASE (Basically Available, Soft state, Eventually consistent) is the NoSQL alternative to ACID — understanding this contrast is expected at senior level
- Isolation is implemented through locking or MVCC — full Serializable isolation is rarely used in production due to performance cost

---

### Q10. What is a Transaction? 🟢

**Definition:**
A transaction is a logical unit of work that contains one or more SQL operations. It's an "all or nothing" proposition - either all operations succeed and the transaction is committed, or if any operation fails, the entire transaction is rolled back.

**Why it matters:**
Transactions ensure data integrity when multiple related operations must be performed together.

**Transaction Commands:**
- `BEGIN TRANSACTION` / `START TRANSACTION`: Start a transaction
- `COMMIT`: Permanently save all changes
- `ROLLBACK`: Undo all changes since transaction began
- `SAVEPOINT`: Create a point to rollback to

**Code Example:**
```sql
-- Example: Book flight tickets (must be atomic)
BEGIN TRANSACTION;

-- Step 1: Check seat availability
SELECT * FROM Flights WHERE flight_id = 101 AND available_seats > 0;

-- Step 2: Book seat
UPDATE Flights SET available_seats = available_seats - 1 WHERE flight_id = 101;

-- Step 3: Create booking record
INSERT INTO Bookings (customer_id, flight_id, seat_number) 
VALUES (500, 101, '12A');

-- Step 4: Process payment
INSERT INTO Payments (booking_id, amount, status) 
VALUES (LAST_INSERT_ID(), 250.00, 'paid');

-- If all succeed, commit
COMMIT;

-- If any fails, rollback
-- ROLLBACK;
```

**With Savepoints:**
```sql
BEGIN TRANSACTION;

UPDATE Accounts SET balance = balance - 100 WHERE id = 1;
SAVEPOINT after_debit;

UPDATE Accounts SET balance = balance + 100 WHERE id = 2;
-- If this fails, can rollback to savepoint
-- ROLLBACK TO after_debit;

COMMIT;
```

**Key Takeaway:**
Transactions group related operations into atomic units, ensuring data integrity through COMMIT/ROLLBACK mechanisms.

**⚡ Interviewer Expects:**
- Understanding of transaction states: Active → Partially Committed → Committed / Failed → Aborted
- Knowledge of implicit vs explicit transactions — in MySQL, autocommit is ON by default (each statement is its own transaction)
- Ability to explain SAVEPOINT and when nested transactions are useful

**🔍 Follow-up Questions:**
1. What is autocommit and how does it affect transactions?
2. What happens to a transaction if the database crashes before COMMIT?
3. Can you have a transaction that spans multiple databases? (Answer: Yes — distributed transactions using 2PC)

**⚠️ Common Mistakes:**
- Not knowing that MySQL has autocommit=ON by default — every single statement is automatically committed unless you explicitly start a transaction
- Thinking ROLLBACK undoes everything including DDL — in MySQL, DDL causes implicit COMMIT so it cannot be rolled back
- Forgetting that long-running transactions hold locks and can cause blocking/deadlocks

**🧠 Edge Cases / Pitfalls:**
- A transaction that reads data but doesn't modify anything still holds shared locks (depending on isolation level), which can block writers
- Nested transactions are not natively supported in most RDBMS — SAVEPOINT is the workaround, but it's not true nesting
- Distributed transactions (spanning multiple databases/services) are extremely complex — this is why microservices use the Saga pattern instead of 2PC

---

### Q11. SELECT, WHERE, ORDER BY 🟢

**Definition:**
- **SELECT**: Retrieves data from tables
- **WHERE**: Filters rows based on conditions
- **ORDER BY**: Sorts results in ascending or descending order

**Why it matters:**
These are the most fundamental SQL operations used in every query.

**Code Examples:**
```sql
-- Basic SELECT
SELECT * FROM Employees;
SELECT name, salary FROM Employees;

-- WHERE clause
SELECT * FROM Employees WHERE salary > 50000;
SELECT * FROM Employees WHERE department = 'IT' AND age > 25;

-- ORDER BY
SELECT * FROM Employees ORDER BY salary DESC;
SELECT * FROM Employees ORDER BY department ASC, salary DESC;

-- Combined
SELECT name, salary 
FROM Employees 
WHERE department = 'IT' 
ORDER BY salary DESC 
LIMIT 10;

-- WHERE with various operators
SELECT * FROM Products WHERE price BETWEEN 100 AND 500;
SELECT * FROM Customers WHERE name LIKE 'A%';
SELECT * FROM Orders WHERE customer_id IN (1, 2, 3);
SELECT * FROM Employees WHERE manager_id IS NULL;
```

**Key Takeaway:**
SELECT retrieves data, WHERE filters it, ORDER BY sorts it - the foundation of SQL queries.

**⚡ Interviewer Expects:**
- Knowledge of SQL clause execution order: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
- Understanding that you CANNOT use a SELECT alias in a WHERE clause (because WHERE executes before SELECT)
- Awareness of index usage: WHERE on an indexed column is fast; ORDER BY on a non-indexed column requires a filesort

**🔍 Follow-up Questions:**
1. Can you use a column alias defined in SELECT inside a WHERE clause? Why or why not?
2. What is the difference between `WHERE id = NULL` and `WHERE id IS NULL`?
3. How does ORDER BY handle NULL values — where do NULLs appear in the sorted result?

**⚠️ Common Mistakes:**
- Writing `WHERE column = NULL` instead of `WHERE column IS NULL` — NULL comparisons with = always return UNKNOWN (false)
- Trying to use a SELECT alias in WHERE: `SELECT salary * 1.1 AS new_sal FROM Employees WHERE new_sal > 50000` — this fails because WHERE runs before SELECT
- Not knowing that ORDER BY without LIMIT can be extremely slow on large tables

**🧠 Edge Cases / Pitfalls:**
- `ORDER BY` NULLs: In MySQL, NULLs sort first in ASC order; in PostgreSQL, NULLs sort last in ASC by default — use `NULLS FIRST` / `NULLS LAST` to control this
- `LIKE '%value%'` cannot use a B-tree index (leading wildcard) — it causes a full table scan
- `WHERE 1=1` is a common dynamic query building trick — it's valid SQL and has no performance impact

---

### Q12. Aggregate Functions 🟢

**Definition:**
Aggregate functions perform calculations on multiple rows and return a single result.

**Common Functions:**
- **COUNT()**: Counts rows
- **SUM()**: Adds values
- **AVG()**: Calculates average
- **MIN()**: Finds minimum
- **MAX()**: Finds maximum

**Code Examples:**
```sql
-- COUNT
SELECT COUNT(*) as total_employees FROM Employees;
SELECT COUNT(DISTINCT department) as dept_count FROM Employees;

-- SUM
SELECT SUM(salary) as total_payroll FROM Employees;
SELECT SUM(quantity * price) as total_revenue FROM Orders;

-- AVG
SELECT AVG(salary) as avg_salary FROM Employees;
SELECT department, AVG(age) as avg_age FROM Employees GROUP BY department;

-- MIN and MAX
SELECT MIN(salary) as lowest, MAX(salary) as highest FROM Employees;

-- Multiple aggregates
SELECT 
    COUNT(*) as count,
    AVG(salary) as avg_salary,
    MIN(salary) as min_salary,
    MAX(salary) as max_salary
FROM Employees;
```

**Key Takeaway:**
Aggregate functions summarize data: COUNT for counting, SUM for totals, AVG for averages, MIN/MAX for extremes.

**⚡ Interviewer Expects:**
- Understanding of how NULL values are handled by aggregate functions — most ignore NULLs, but COUNT(*) counts all rows including NULLs
- Knowing the difference between COUNT(*), COUNT(column), and COUNT(DISTINCT column)
- Ability to combine aggregates with GROUP BY and HAVING in a single query

**🔍 Follow-up Questions:**
1. What is the difference between `COUNT(*)` and `COUNT(column_name)`?
2. If a column has 5 NULLs and 10 non-NULL values, what does `AVG(column)` return?
3. How would you find the second highest salary using aggregate functions?

**⚠️ Common Mistakes:**
- Thinking `COUNT(column)` counts NULLs — it does NOT; only `COUNT(*)` counts all rows including those with NULLs
- Using `AVG()` without realizing it ignores NULLs — `AVG(salary)` on 10 rows where 3 are NULL divides by 7, not 10
- Forgetting that aggregate functions cannot be used in WHERE clause — use HAVING instead

**🧠 Edge Cases / Pitfalls:**
- `SUM()` on an empty result set returns NULL, not 0 — use `COALESCE(SUM(col), 0)` to handle this
- `COUNT(DISTINCT col)` can be slow on large tables — it requires sorting or hashing to find unique values
- `GROUP_CONCAT()` (MySQL) / `STRING_AGG()` (PostgreSQL) are aggregate functions that concatenate strings — useful but often forgotten

---

### Q13. GROUP BY vs HAVING 🟢

**Definition:**
- **GROUP BY**: Groups rows with same values into summary rows
- **HAVING**: Filters groups (used with GROUP BY, like WHERE for groups)

**Difference:**
- WHERE filters rows BEFORE grouping
- HAVING filters groups AFTER aggregation

**Code Examples:**
```sql
-- GROUP BY
SELECT department, COUNT(*) as emp_count
FROM Employees
GROUP BY department;

-- GROUP BY with multiple columns
SELECT department, job_title, AVG(salary) as avg_sal
FROM Employees
GROUP BY department, job_title;

-- WHERE vs HAVING
-- WHERE: Filter before grouping
SELECT department, AVG(salary) as avg_salary
FROM Employees
WHERE salary > 30000  -- Filter individual rows first
GROUP BY department;

-- HAVING: Filter after grouping
SELECT department, AVG(salary) as avg_salary
FROM Employees
GROUP BY department
HAVING AVG(salary) > 50000;  -- Filter groups

-- Combined
SELECT department, COUNT(*) as emp_count, AVG(salary) as avg_salary
FROM Employees
WHERE hire_date > '2020-01-01'  -- Filter rows
GROUP BY department
HAVING COUNT(*) > 5  -- Filter groups
ORDER BY avg_salary DESC;
```

**Key Takeaway:**
GROUP BY creates groups; HAVING filters those groups. WHERE filters before grouping, HAVING filters after.

**⚡ Interviewer Expects:**
- Clear articulation of execution order: WHERE → GROUP BY → HAVING
- Understanding that HAVING can use aggregate functions but WHERE cannot
- Ability to write a query combining WHERE, GROUP BY, HAVING, and ORDER BY correctly

**🔍 Follow-up Questions:**
1. Can you use HAVING without GROUP BY? (Answer: Yes — it applies to the entire result set as one group)
2. Why is it more efficient to filter with WHERE before GROUP BY rather than using HAVING?
3. Write a query to find departments with more than 5 employees hired after 2020.

**⚠️ Common Mistakes:**
- Using HAVING when WHERE would work — `HAVING salary > 50000` instead of `WHERE salary > 50000` is less efficient because it filters after aggregation
- Forgetting that non-aggregated columns in SELECT must appear in GROUP BY (in strict SQL mode)
- Confusing `GROUP BY` with `ORDER BY` — GROUP BY groups rows, ORDER BY sorts the output

**🧠 Edge Cases / Pitfalls:**
- MySQL's `ONLY_FULL_GROUP_BY` mode (enabled by default in MySQL 5.7+) enforces that all non-aggregated SELECT columns must be in GROUP BY — older MySQL was lenient about this
- `HAVING COUNT(*) = 1` is a common pattern to find unique/non-duplicate records
- You can GROUP BY an expression: `GROUP BY YEAR(hire_date)` — useful for time-based grouping

---

### Q14. What are Indexes? 🟢

**Definition:**
An index is a database structure that improves the speed of data retrieval operations. It's like a book's index - you can find information quickly without scanning every page.

**Why it matters:**
Indexes dramatically speed up SELECT queries but slow down INSERT/UPDATE/DELETE operations.

**Types of Indexes:**
1. **Primary Index**: Automatically created on primary key
2. **Unique Index**: Ensures column values are unique
3. **Composite Index**: Index on multiple columns
4. **Full-text Index**: For text searching

**Code Examples:**
```sql
-- Create index
CREATE INDEX idx_lastname ON Employees(last_name);

-- Composite index
CREATE INDEX idx_dept_salary ON Employees(department, salary);

-- Unique index
CREATE UNIQUE INDEX idx_email ON Employees(email);

-- View indexes
SHOW INDEX FROM Employees;

-- Drop index
DROP INDEX idx_lastname ON Employees;

-- Query without index (slow)
SELECT * FROM Employees WHERE last_name = 'Smith';  -- Full table scan

-- Query with index (fast)
-- Same query but uses idx_lastname for quick lookup
```

**When to Use Indexes:**
✅ Columns frequently used in WHERE clauses
✅ Columns used in JOIN conditions
✅ Columns used in ORDER BY
❌ Small tables (overhead not worth it)
❌ Columns frequently updated
❌ Columns with low cardinality (few unique values)

**Key Takeaway:**
Indexes speed up reads but slow down writes. Use them on frequently queried columns.

**⚡ Interviewer Expects:**
- Understanding of the covering index concept — an index that contains all columns needed by a query, eliminating the need to access the table at all
- Knowledge of when indexes HURT performance: high-cardinality writes, low-selectivity columns, too many indexes on a write-heavy table
- Ability to explain how the query optimizer decides whether to use an index

**🔍 Follow-up Questions:**
1. What is a covering index and how does it improve performance?
2. Why would adding an index actually slow down a query?
3. What is index selectivity and why does it matter?

**⚠️ Common Mistakes:**
- Thinking more indexes = always better — each index adds overhead to INSERT/UPDATE/DELETE operations and consumes disk space
- Not knowing that indexes on low-cardinality columns (like a boolean `is_active`) are often useless — the optimizer may prefer a full table scan
- Forgetting that composite index column order matters: `INDEX(a, b)` helps queries on `a` or `(a, b)` but NOT on `b` alone

**🧠 Edge Cases / Pitfalls:**
- **Covering Index**: `CREATE INDEX idx_cover ON Employees(department, salary, name)` — a query `SELECT name, salary WHERE department='IT'` never touches the main table, reading only the index (index-only scan)
- Index on a function: `WHERE UPPER(name) = 'ALICE'` does NOT use an index on `name` — you need a function-based index: `CREATE INDEX idx_upper_name ON Employees(UPPER(name))`
- The optimizer can choose NOT to use an index if the table is small or if the query returns a large percentage of rows — always verify with EXPLAIN

---

### Q15. DELETE vs TRUNCATE vs DROP 🟢

**Definition:**
Three commands to remove data/objects, each with different purposes and behaviors.

**Comparison:**

| Aspect | DELETE | TRUNCATE | DROP |
|--------|--------|----------|------|
| **Type** | DML | DDL | DDL |
| **Purpose** | Remove specific rows | Remove all rows | Remove entire table |
| **WHERE** | Can use WHERE | No WHERE clause | N/A |
| **Rollback** | Yes (with transaction) | No | No |
| **Speed** | Slower | Faster | Fastest |
| **Identity Reset** | No | Yes | N/A |
| **Triggers** | Fires DELETE triggers | Doesn't fire triggers | N/A |

**Code Examples:**
```sql
-- DELETE: Remove specific rows
DELETE FROM Employees WHERE department = 'IT';
DELETE FROM Employees WHERE salary < 30000;

-- DELETE all rows (can rollback)
BEGIN TRANSACTION;
DELETE FROM Employees;
ROLLBACK;  -- Data restored

-- TRUNCATE: Remove all rows (faster, cannot rollback)
TRUNCATE TABLE Employees;
-- Cannot use WHERE clause
-- Resets auto-increment counter

-- DROP: Remove entire table structure
DROP TABLE Employees;
-- Table no longer exists
-- Cannot rollback

-- Real example scenario
-- Remove old logs (DELETE with WHERE)
DELETE FROM Logs WHERE log_date < DATE_SUB(NOW(), INTERVAL 90 DAY);

-- Clear test data (TRUNCATE - fast)
TRUNCATE TABLE TestOrders;

-- Remove deprecated table (DROP)
DROP TABLE OldCustomers;
```

**Key Takeaway:**
DELETE removes specific rows (rollbackable), TRUNCATE clears all rows (fast), DROP removes entire table.

**⚡ Interviewer Expects:**
- Clear understanding of the DDL vs DML distinction and its implications for rollback
- Knowing that TRUNCATE resets auto-increment counters while DELETE does not
- Understanding that TRUNCATE does not fire row-level triggers (important for audit systems)

**🔍 Follow-up Questions:**
1. Can you ROLLBACK a TRUNCATE statement? Does the answer differ between MySQL and PostgreSQL?
2. Why is TRUNCATE faster than DELETE for removing all rows?
3. What happens to foreign key constraints when you TRUNCATE a parent table?

**⚠️ Common Mistakes:**
- Saying TRUNCATE can always be rolled back — in MySQL it CANNOT (it's DDL with implicit commit); in PostgreSQL it CAN be rolled back within a transaction
- Forgetting that DELETE fires triggers for each row deleted, while TRUNCATE does not fire row-level triggers
- Not knowing that TRUNCATE fails if the table is referenced by a foreign key (in most databases)

**🧠 Edge Cases / Pitfalls:**
- TRUNCATE is faster because it deallocates data pages directly rather than logging individual row deletions — it's an O(1) operation vs O(n) for DELETE
- `DELETE FROM table` (without WHERE) and `TRUNCATE TABLE table` both remove all rows, but DELETE is logged row-by-row (can be slow and fills transaction log)
- DROP TABLE removes the table structure AND data AND indexes AND triggers — everything; TRUNCATE only removes data

---

## INTERMEDIATE LEVEL QUESTIONS

### Q16. Types of Joins 🟡

**Definition:**
Joins combine rows from two or more tables based on related columns.

**Types:**
1. **INNER JOIN**: Returns matching rows from both tables
2. **LEFT JOIN**: All rows from left + matching from right
3. **RIGHT JOIN**: All rows from right + matching from left
4. **FULL OUTER JOIN**: All rows from both tables
5. **CROSS JOIN**: Cartesian product (all combinations)

**Code Examples:**
```sql
-- Sample tables
CREATE TABLE Employees (emp_id INT, name VARCHAR(50), dept_id INT);
CREATE TABLE Departments (dept_id INT, dept_name VARCHAR(50));

INSERT INTO Employees VALUES (1, 'Alice', 10), (2, 'Bob', 20), (3, 'Charlie', NULL);
INSERT INTO Departments VALUES (10, 'IT'), (20, 'HR'), (30, 'Finance');

-- INNER JOIN (only matching records)
SELECT e.name, d.dept_name
FROM Employees e
INNER JOIN Departments d ON e.dept_id = d.dept_id;
-- Result: Alice-IT, Bob-HR (Charlie excluded, Finance excluded)

-- LEFT JOIN (all from left table)
SELECT e.name, d.dept_name
FROM Employees e
LEFT JOIN Departments d ON e.dept_id = d.dept_id;
-- Result: Alice-IT, Bob-HR, Charlie-NULL

-- RIGHT JOIN (all from right table)
SELECT e.name, d.dept_name
FROM Employees e
RIGHT JOIN Departments d ON e.dept_id = d.dept_id;
-- Result: Alice-IT, Bob-HR, NULL-Finance

-- FULL OUTER JOIN (all from both)
SELECT e.name, d.dept_name
FROM Employees e
FULL OUTER JOIN Departments d ON e.dept_id = d.dept_id;
-- Result: Alice-IT, Bob-HR, Charlie-NULL, NULL-Finance

-- CROSS JOIN (cartesian product)
SELECT e.name, d.dept_name
FROM Employees e
CROSS JOIN Departments d;
-- Result: 3 employees × 3 departments = 9 rows
```

**Key Takeaway:**
INNER JOIN: matching only. LEFT/RIGHT: all from one side. FULL OUTER: all from both. CROSS: all combinations.

**⚡ Interviewer Expects:**
- Understanding that INNER JOIN is the most common interview trap — candidates forget that rows with NULL join keys are silently excluded
- Ability to draw or describe Venn diagrams for each join type
- Knowledge that FULL OUTER JOIN is not supported in MySQL — you must simulate it with UNION of LEFT and RIGHT JOINs

**🔍 Follow-up Questions:**
1. What is the result of joining two tables where the join column contains NULLs?
2. How do you simulate a FULL OUTER JOIN in MySQL (which doesn't support it natively)?
3. What is the difference between a JOIN condition in ON vs WHERE?

**⚠️ Common Mistakes:**
- Forgetting that NULL = NULL is FALSE in SQL — rows where the join column is NULL will NEVER match in any JOIN type
- Not knowing that MySQL doesn't support FULL OUTER JOIN — you need `LEFT JOIN UNION RIGHT JOIN`
- Confusing the placement of filter conditions: `ON` filters during join, `WHERE` filters after join — this matters for OUTER JOINs

**🧠 Edge Cases / Pitfalls:**
- `LEFT JOIN ... WHERE right_table.col IS NULL` is the pattern to find rows in the left table with NO match in the right table — a very common interview query
- Moving a filter from WHERE to ON in a LEFT JOIN changes the result: `ON t2.col = 'X'` keeps all left rows (non-matching get NULL), but `WHERE t2.col = 'X'` eliminates non-matching left rows
- CROSS JOIN with a large table is dangerous — 1000 rows × 1000 rows = 1,000,000 rows

---

### Q17. INNER vs OUTER JOIN 🟡

**Definition:**
- **INNER JOIN**: Returns only rows with matches in BOTH tables
- **OUTER JOIN**: Returns all rows from one or both tables, with NULLs for non-matches

**Code Examples:**
```sql
-- Setup
CREATE TABLE Orders (order_id INT, customer_id INT, amount DECIMAL(10,2));
CREATE TABLE Customers (customer_id INT, name VARCHAR(50));

INSERT INTO Orders VALUES (1, 101, 500), (2, 102, 300), (3, 999, 150);
INSERT INTO Customers VALUES (101, 'Alice'), (102, 'Bob'), (103, 'Charlie');

-- INNER JOIN: Only orders with valid customers
SELECT o.order_id, c.name, o.amount
FROM Orders o
INNER JOIN Customers c ON o.customer_id = c.customer_id;
-- Result: 2 rows (order_id 1, 2)
-- Order 3 excluded (no matching customer)
-- Charlie excluded (no orders)

-- LEFT OUTER JOIN: All orders, even without customer
SELECT o.order_id, c.name, o.amount
FROM Orders o
LEFT JOIN Customers c ON o.customer_id = c.customer_id;
-- Result: 3 rows
-- Order 3 shows: 3, NULL, 150

-- RIGHT OUTER JOIN: All customers, even without orders
SELECT o.order_id, c.name, o.amount
FROM Orders o
RIGHT JOIN Customers c ON o.customer_id = c.customer_id;
-- Result: 3 rows
-- Charlie shows: NULL, Charlie, NULL

-- Find customers with no orders (using LEFT JOIN)
SELECT c.name
FROM Customers c
LEFT JOIN Orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
-- Result: Charlie
```

**Key Takeaway:**
INNER JOIN requires matches in both tables. OUTER JOIN includes non-matching rows with NULLs.

**⚡ Interviewer Expects:**
- Ability to predict exact output rows for a given dataset — not just theory
- Understanding the anti-join pattern: LEFT JOIN + WHERE right.id IS NULL to find unmatched rows
- Knowing when to use OUTER JOIN in real scenarios (e.g., "show all customers even if they have no orders")

**🔍 Follow-up Questions:**
1. Write a query to find all customers who have NEVER placed an order.
2. What is the difference between LEFT JOIN and LEFT OUTER JOIN? (Answer: They are identical — OUTER is optional keyword)
3. If you add a WHERE clause that filters on the right table's column in a LEFT JOIN, what effectively happens?

**⚠️ Common Mistakes:**
- Not knowing that `LEFT JOIN` and `LEFT OUTER JOIN` are exactly the same — OUTER is just an optional keyword
- Forgetting the anti-join pattern: to find "customers with no orders," use `LEFT JOIN ... WHERE orders.id IS NULL` not a subquery with NOT IN (which has NULL pitfalls)
- Using RIGHT JOIN when LEFT JOIN with swapped table order would be clearer — RIGHT JOIN is rarely needed

**🧠 Edge Cases / Pitfalls:**
- `NOT IN (subquery)` fails silently when the subquery returns any NULL — use `NOT EXISTS` or `LEFT JOIN ... IS NULL` instead
- A LEFT JOIN that has a WHERE condition on the right table's non-nullable column effectively becomes an INNER JOIN
- Multiple LEFT JOINs can cause row multiplication if the joined table has multiple matching rows

---

### Q18. Self Join and Cross Join 🟡

**Definition:**
- **Self Join**: Join a table to itself to compare rows within the same table
- **Cross Join**: Cartesian product of two tables (every row with every row)

**Code Examples:**
```sql
-- SELF JOIN: Find employees and their managers
CREATE TABLE Employees (
    emp_id INT,
    name VARCHAR(50),
    manager_id INT
);

INSERT INTO Employees VALUES 
(1, 'Alice', NULL),  -- CEO
(2, 'Bob', 1),       -- Reports to Alice
(3, 'Charlie', 1),   -- Reports to Alice
(4, 'David', 2);     -- Reports to Bob

SELECT e.name as Employee, m.name as Manager
FROM Employees e
LEFT JOIN Employees m ON e.manager_id = m.emp_id;
-- Result:
-- Alice, NULL
-- Bob, Alice
-- Charlie, Alice
-- David, Bob

-- Find pairs of employees in same department
CREATE TABLE Staff (id INT, name VARCHAR(50), dept INT);
INSERT INTO Staff VALUES (1, 'A', 10), (2, 'B', 10), (3, 'C', 20);

SELECT e1.name, e2.name
FROM Staff e1
JOIN Staff e2 ON e1.dept = e2.dept AND e1.id < e2.id;
-- Result: A-B (same dept, avoid duplicates)

-- CROSS JOIN: All product-size combinations
CREATE TABLE Products (product VARCHAR(20));
CREATE TABLE Sizes (size VARCHAR(10));

INSERT INTO Products VALUES ('T-Shirt'), ('Jeans');
INSERT INTO Sizes VALUES ('S'), ('M'), ('L');

SELECT p.product, s.size
FROM Products p
CROSS JOIN Sizes s;
-- Result: 2 products × 3 sizes = 6 combinations
-- T-Shirt-S, T-Shirt-M, T-Shirt-L, Jeans-S, Jeans-M, Jeans-L
```

**Key Takeaway:**
Self Join compares rows within same table. Cross Join creates all possible combinations.

**⚡ Interviewer Expects:**
- Ability to write a self-join query for a classic hierarchy problem (employee-manager)
- Understanding that self-join requires table aliases to distinguish the two "copies" of the same table
- Knowing the practical use cases for CROSS JOIN (generating combinations, test data, calendar tables)

**🔍 Follow-up Questions:**
1. Write a query to find all employees who earn more than their manager.
2. What is the result size of a CROSS JOIN between a table of 100 rows and a table of 50 rows?
3. How would you use a recursive CTE instead of a self-join for deep hierarchies?

**⚠️ Common Mistakes:**
- Forgetting to use aliases in a self-join — `FROM Employees e1 JOIN Employees e2` is required; without aliases the query is ambiguous
- Not adding the `e1.id < e2.id` condition in self-joins to avoid duplicate pairs (A-B and B-A)
- Using CROSS JOIN accidentally by omitting the ON clause in an older-style JOIN

**🧠 Edge Cases / Pitfalls:**
- Self-join for hierarchy only works for one level deep — for arbitrary depth hierarchies, use recursive CTEs
- CROSS JOIN with a single-row table is a useful trick to add a constant column to every row
- A CROSS JOIN between two large tables can crash a database — always verify row counts before executing

---

### Q19. Subqueries and Nested Queries 🟡

**Definition:**
A subquery is a query nested inside another query. Used to break complex queries into logical parts.

**Types:**
1. **Single-row subquery**: Returns one row
2. **Multi-row subquery**: Returns multiple rows
3. **Correlated subquery**: References outer query

**Code Examples:**
```sql
-- Single-row subquery
SELECT name, salary
FROM Employees
WHERE salary > (SELECT AVG(salary) FROM Employees);

-- Multi-row subquery with IN
SELECT name
FROM Employees
WHERE dept_id IN (SELECT dept_id FROM Departments WHERE location = 'NYC');

-- Subquery with EXISTS
SELECT name
FROM Customers c
WHERE EXISTS (
    SELECT 1 FROM Orders o WHERE o.customer_id = c.customer_id
);

-- Correlated subquery (references outer query)
SELECT e1.name, e1.salary
FROM Employees e1
WHERE e1.salary > (
    SELECT AVG(e2.salary)
    FROM Employees e2
    WHERE e2.dept_id = e1.dept_id
);

-- Subquery in FROM clause (derived table)
SELECT dept, avg_salary
FROM (
    SELECT dept_id as dept, AVG(salary) as avg_salary
    FROM Employees
    GROUP BY dept_id
) AS dept_avg
WHERE avg_salary > 50000;

-- Subquery in SELECT clause
SELECT 
    name,
    salary,
    (SELECT AVG(salary) FROM Employees) as company_avg
FROM Employees;
```

**Key Takeaway:**
Subqueries nest queries within queries. Use for filtering, comparisons, and breaking complex logic into parts.

**⚡ Interviewer Expects:**
- Understanding the difference between correlated and non-correlated subqueries — correlated subqueries execute once per outer row (slow), non-correlated execute once
- Knowledge of when to replace a subquery with a JOIN for better performance
- Ability to use EXISTS vs IN and know when each is more appropriate

**🔍 Follow-up Questions:**
1. What is the difference between a correlated and non-correlated subquery in terms of performance?
2. When would you use EXISTS instead of IN?
3. Can a subquery return multiple columns? In what context?

**⚠️ Common Mistakes:**
- Using `NOT IN` with a subquery that might return NULLs — if the subquery returns any NULL, `NOT IN` returns no rows (because `x NOT IN (1, NULL)` is UNKNOWN)
- Not realizing that correlated subqueries can be extremely slow — they re-execute for every row in the outer query
- Using a subquery in SELECT that returns multiple rows — this causes a runtime error

**🧠 Edge Cases / Pitfalls:**
- `EXISTS` stops scanning as soon as it finds the first match — it's more efficient than `IN` when the subquery result set is large
- A subquery in the FROM clause (derived table) is not correlated and executes only once — it's often more efficient than a correlated subquery
- In MySQL, you cannot reference the same table in a subquery that you're modifying in the outer query (e.g., `DELETE FROM t WHERE id IN (SELECT id FROM t)`) — use a derived table workaround

---

### Q20. Views in SQL 🟡

**Definition:**
A view is a virtual table based on a SQL query. It doesn't store data but provides a saved query that can be treated like a table.

**Why it matters:**
Views simplify complex queries, enhance security by limiting data access, and provide data abstraction.

**Code Examples:**
```sql
-- Create a simple view
CREATE VIEW HighEarners AS
SELECT emp_id, name, salary, department
FROM Employees
WHERE salary > 80000;

-- Query the view like a table
SELECT * FROM HighEarners;
SELECT name FROM HighEarners WHERE department = 'IT';

-- Create view with JOIN
CREATE VIEW EmployeeDepartments AS
SELECT e.emp_id, e.name, d.dept_name, e.salary
FROM Employees e
JOIN Departments d ON e.dept_id = d.dept_id;

-- Create view with aggregation
CREATE VIEW DepartmentStats AS
SELECT 
    dept_id,
    COUNT(*) as employee_count,
    AVG(salary) as avg_salary,
    MAX(salary) as max_salary
FROM Employees
GROUP BY dept_id;

-- Update view (updatable views)
CREATE VIEW ITEmployees AS
SELECT emp_id, name, salary
FROM Employees
WHERE department = 'IT';

UPDATE ITEmployees SET salary = salary * 1.1 WHERE emp_id = 5;

-- Drop view
DROP VIEW HighEarners;

-- Replace view
CREATE OR REPLACE VIEW HighEarners AS
SELECT emp_id, name, salary
FROM Employees
WHERE salary > 100000;  -- Changed threshold
```

**Benefits:**
✅ Simplify complex queries
✅ Security (hide sensitive columns)
✅ Data abstraction
✅ Reusability

**Key Takeaway:**
Views are saved queries that act like virtual tables, simplifying access to complex data.

**⚡ Interviewer Expects:**
- Understanding the difference between a regular view (no stored data) and a materialized view (stores data physically)
- Knowledge of updatable vs non-updatable views — views with GROUP BY, DISTINCT, aggregates, or JOINs are generally not updatable
- Awareness of the security use case: views can expose only specific columns/rows to certain users

**🔍 Follow-up Questions:**
1. What is the difference between a view and a materialized view?
2. Can you always UPDATE data through a view? What makes a view non-updatable?
3. Does a view store data? What are the performance implications?

**⚠️ Common Mistakes:**
- Thinking views store data — regular views are just stored queries; they execute the underlying query every time they're accessed
- Not knowing that views with JOINs, GROUP BY, DISTINCT, or aggregate functions are NOT updatable
- Forgetting that dropping the underlying table makes the view invalid (a "broken" view)

**🧠 Edge Cases / Pitfalls:**
- Materialized views (PostgreSQL, Oracle) DO store data and must be refreshed — they trade staleness for performance
- A view on top of a view (nested views) can cause performance issues — the optimizer may not be able to push predicates through multiple view layers
- `WITH CHECK OPTION` on a view ensures that INSERT/UPDATE through the view only creates rows that the view itself would return — prevents "invisible" rows

---

### Q21. Stored Procedures 🟡

**Definition:**
Stored procedures are precompiled SQL code saved in the database that can be executed repeatedly. They accept parameters and can contain complex business logic.

**Code Examples:**
```sql
-- Create stored procedure
DELIMITER //
CREATE PROCEDURE GetEmployeesByDept(IN dept_name VARCHAR(50))
BEGIN
    SELECT emp_id, name, salary
    FROM Employees e
    JOIN Departments d ON e.dept_id = d.dept_id
    WHERE d.dept_name = dept_name;
END //
DELIMITER ;

-- Execute procedure
CALL GetEmployeesByDept('IT');

-- Procedure with OUT parameter
DELIMITER //
CREATE PROCEDURE GetEmployeeCount(IN dept_id INT, OUT emp_count INT)
BEGIN
    SELECT COUNT(*) INTO emp_count
    FROM Employees
    WHERE department_id = dept_id;
END //
DELIMITER ;

-- Use OUT parameter
CALL GetEmployeeCount(10, @count);
SELECT @count;
```

**Key Takeaway:**
Stored procedures encapsulate business logic in the database, improving performance and reusability.

**⚡ Interviewer Expects:**
- Understanding the difference between stored procedures and functions — procedures can have side effects (DML), functions return a value and are used in SELECT
- Knowledge of the performance benefit: stored procedures are precompiled and cached, reducing parsing overhead
- Awareness of the trade-off: stored procedures tightly couple business logic to the database, making it harder to migrate databases

**🔍 Follow-up Questions:**
1. What is the difference between a stored procedure and a user-defined function?
2. Can a stored procedure return a result set? Can a function?
3. What are the disadvantages of putting business logic in stored procedures?

**⚠️ Common Mistakes:**
- Confusing stored procedures with functions — functions must return a value and cannot perform DML (in most databases); procedures can do DML but don't have to return a value
- Not knowing that stored procedures reduce network round-trips — one CALL replaces multiple SQL statements sent from the application
- Forgetting that stored procedures are database-specific — MySQL procedures don't work in PostgreSQL

**🧠 Edge Cases / Pitfalls:**
- Stored procedures can call other stored procedures (nested calls) — but deep nesting can make debugging very difficult
- Error handling in stored procedures varies by database: MySQL uses `DECLARE ... HANDLER`, PostgreSQL uses `EXCEPTION` blocks
- Stored procedures bypass ORM frameworks — if your app uses Hibernate/SQLAlchemy, stored procedures require special handling

---

### Q22. Triggers 🟡

**Definition:**
Triggers are special stored procedures that automatically execute when specific events occur (INSERT, UPDATE, DELETE).

**Code Examples:**
```sql
-- Create trigger to log changes
CREATE TRIGGER salary_audit
AFTER UPDATE ON Employees
FOR EACH ROW
BEGIN
    IF NEW.salary != OLD.salary THEN
        INSERT INTO SalaryAudit (emp_id, old_salary, new_salary, change_date)
        VALUES (NEW.emp_id, OLD.salary, NEW.salary, NOW());
    END IF;
END;

-- Trigger to prevent deletion
CREATE TRIGGER prevent_admin_delete
BEFORE DELETE ON Employees
FOR EACH ROW
BEGIN
    IF OLD.role = 'Admin' THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Cannot delete Admin users';
    END IF;
END;
```

**Key Takeaway:**
Triggers automatically enforce business rules and maintain audit trails.

**⚡ Interviewer Expects:**
- Understanding of BEFORE vs AFTER triggers and when each is appropriate
- Knowledge of the NEW and OLD pseudo-records available inside triggers
- Awareness of the dangers: triggers can cause cascading effects and make debugging very difficult

**🔍 Follow-up Questions:**
1. What is the difference between a BEFORE trigger and an AFTER trigger?
2. Can a trigger call a stored procedure? Can it modify the same table it's triggered on?
3. What are the risks of using triggers for business logic?

**⚠️ Common Mistakes:**
- Not knowing that BEFORE triggers can modify NEW values (to validate/transform data before insert), while AFTER triggers cannot change the data that was just written
- Forgetting that triggers fire per-row by default in MySQL — a single UPDATE affecting 1000 rows fires the trigger 1000 times
- Not considering that triggers are invisible to application developers — they create "hidden" behavior that's hard to debug

**🧠 Edge Cases / Pitfalls:**
- Mutating table problem: in Oracle, a row-level trigger cannot query or modify the same table it's triggered on — this is a classic pitfall
- Trigger chains: Trigger A fires, which causes an INSERT, which fires Trigger B — cascading triggers can cause infinite loops or unexpected behavior
- TRUNCATE does not fire row-level triggers — if your audit system relies on triggers, TRUNCATE will silently bypass it

---

### Q23. Cursor in SQL 🟡

**Definition:**
Cursor allows row-by-row processing of query results. Used when you need to process each row individually.

**Code Example:**
```sql
DELIMITER //
CREATE PROCEDURE ProcessEmployees()
BEGIN
    DECLARE done INT DEFAULT FALSE;
    DECLARE emp_name VARCHAR(50);
    DECLARE emp_salary DECIMAL(10,2);
    
    DECLARE emp_cursor CURSOR FOR 
        SELECT name, salary FROM Employees;
    
    DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE;
    
    OPEN emp_cursor;
    
    read_loop: LOOP
        FETCH emp_cursor INTO emp_name, emp_salary;
        IF done THEN
            LEAVE read_loop;
        END IF;
        -- Process each row
        IF emp_salary < 50000 THEN
            UPDATE Employees SET salary = salary * 1.1 WHERE name = emp_name;
        END IF;
    END LOOP;
    
    CLOSE emp_cursor;
END //
DELIMITER ;
```

**Key Takeaway:**
Cursors process result sets row-by-row but should be avoided when set-based operations can work.

**⚡ Interviewer Expects:**
- Understanding that cursors are an anti-pattern in most cases — SQL is designed for set-based operations, not row-by-row processing
- Knowledge of the cursor lifecycle: DECLARE → OPEN → FETCH → CLOSE → DEALLOCATE
- Awareness of when cursors are genuinely necessary (complex row-by-row logic that cannot be expressed as a set operation)

**🔍 Follow-up Questions:**
1. Why are cursors generally considered bad practice in SQL?
2. What is the alternative to a cursor for updating rows based on complex logic?
3. What is the difference between a static cursor and a dynamic cursor?

**⚠️ Common Mistakes:**
- Using a cursor when a single UPDATE with a CASE statement or a JOIN would accomplish the same thing much faster
- Forgetting to CLOSE and DEALLOCATE the cursor after use — this holds locks and consumes memory
- Not handling the `NOT FOUND` condition — failing to detect when the cursor has no more rows causes infinite loops

**🧠 Edge Cases / Pitfalls:**
- Cursors hold locks on the rows they're processing (depending on isolation level) — a slow cursor can block other transactions for a long time
- In PostgreSQL, cursors can be used to stream large result sets to the application without loading everything into memory — this is a legitimate use case
- The "cursor loop" pattern in stored procedures is often 10-100x slower than an equivalent set-based UPDATE statement

---

### Q24. BCNF (Boyce-Codd Normal Form) 🟡

**Definition:**
BCNF is a stricter version of 3NF. A table is in BCNF if for every functional dependency X→Y, X must be a superkey.

**Code Example:**
```sql
-- Violates BCNF
CREATE TABLE Teaching (
    teacher VARCHAR(50),
    subject VARCHAR(50),
    student VARCHAR(50),
    PRIMARY KEY (teacher, subject, student)
);
-- teacher → subject (teacher determines subject, but teacher is not a superkey)

-- Convert to BCNF
CREATE TABLE TeacherSubjects (
    teacher VARCHAR(50),
    subject VARCHAR(50),
    PRIMARY KEY (teacher)
);

CREATE TABLE StudentEnrollments (
    student VARCHAR(50),
    teacher VARCHAR(50),
    PRIMARY KEY (student, teacher),
    FOREIGN KEY (teacher) REFERENCES TeacherSubjects(teacher)
);
```

**Key Takeaway:**
BCNF eliminates all anomalies by ensuring every determinant is a candidate key.

**⚡ Interviewer Expects:**
- Clear understanding of why BCNF is stricter than 3NF — a table can be in 3NF but not BCNF
- Ability to identify a BCNF violation: a non-superkey determining another attribute
- Understanding the trade-off: BCNF decomposition can sometimes lose functional dependencies (dependency-preserving decomposition)

**🔍 Follow-up Questions:**
1. Can a table be in 3NF but not in BCNF? Give an example.
2. What is the difference between a candidate key and a superkey?
3. What is the cost of achieving BCNF — what can you lose?

**⚠️ Common Mistakes:**
- Thinking 3NF and BCNF are the same — they differ when there are multiple overlapping candidate keys
- Not knowing that BCNF decomposition may not preserve all functional dependencies — sometimes 3NF is preferred for this reason
- Confusing superkey (any set of attributes that uniquely identifies a row) with candidate key (minimal superkey)

**🧠 Edge Cases / Pitfalls:**
- The classic BCNF violation example: `(Student, Course, Teacher)` where each teacher teaches only one course but a course can have multiple teachers — `Teacher → Course` violates BCNF if Teacher is not a superkey
- BCNF is not always achievable while preserving all functional dependencies — in such cases, 3NF is the practical target
- 4NF (handles multi-valued dependencies) and 5NF (handles join dependencies) exist beyond BCNF but are rarely discussed in interviews

---

### Q25. Functional Dependency 🟡

**Definition:**
A functional dependency A→B means A uniquely determines B. Understanding FDs is crucial for normalization.

**Types:**
- **Trivial**: A→A (always true)
- **Non-trivial**: A→B where B is not subset of A
- **Partial**: Part of composite key determines non-key attribute
- **Transitive**: A→B and B→C, therefore A→C

**Key Takeaway:**
Functional dependencies define how attributes relate and guide normalization decisions.

**⚡ Interviewer Expects:**
- Ability to identify functional dependencies from a given table schema or business description
- Understanding of Armstrong's Axioms (Reflexivity, Augmentation, Transitivity) for deriving new FDs
- Connection between FDs and normal forms — each normal form eliminates a specific type of FD violation

**🔍 Follow-up Questions:**
1. Given the table `(EmpID, DeptID, DeptName, Salary)`, list all functional dependencies.
2. What is the closure of a set of functional dependencies?
3. How do you find the candidate keys of a relation given its functional dependencies?

**⚠️ Common Mistakes:**
- Confusing functional dependency direction — `A → B` means A determines B, NOT that B determines A
- Not recognizing that a primary key functionally determines ALL other attributes in the table
- Forgetting that FDs are semantic (based on business rules), not just observed from data — two rows having the same value doesn't prove a FD

**🧠 Edge Cases / Pitfalls:**
- A FD can hold trivially: `{A, B} → A` is always true (reflexivity) — trivial FDs don't cause normalization issues
- The closure of an attribute set (F+) is used to find candidate keys — if the closure of a set equals all attributes, it's a superkey
- Multivalued dependencies (A →→ B) are a different concept from FDs and lead to 4NF — they occur when one attribute independently determines multiple values of another

---

### Q26. Entity-Relationship Model 🟡

**Definition:**
ER model is a conceptual data model using entities (objects), attributes (properties), and relationships (connections).

**Components:**
- **Entity**: Object (Employee, Department)
- **Attribute**: Property (name, salary)
- **Relationship**: Connection (works_in, manages)
- **Cardinality**: 1:1, 1:N, N:M

**Key Takeaway:**
ER diagrams visualize database structure before implementation.

**⚡ Interviewer Expects:**
- Ability to draw or describe an ER diagram for a given scenario (e.g., "design a library system")
- Understanding of weak entities (entities that depend on another entity for their existence)
- Knowledge of how to convert an ER diagram to a relational schema (mapping rules)

**🔍 Follow-up Questions:**
1. What is a weak entity and how is it represented in an ER diagram?
2. How do you convert a many-to-many relationship in an ER diagram to tables?
3. What is the difference between a total participation and partial participation constraint?

**⚠️ Common Mistakes:**
- Forgetting that M:N relationships require a junction/bridge table when converting to relational schema
- Not identifying weak entities — an Order Line depends on an Order for its existence (it has no meaning without the parent Order)
- Confusing attributes with entities — "Address" could be an attribute of Employee or a separate entity depending on requirements

**🧠 Edge Cases / Pitfalls:**
- A ternary relationship (three entities related together) cannot always be decomposed into binary relationships without losing information
- Derived attributes (e.g., Age derived from DateOfBirth) are shown with dashed ovals in ER diagrams — they are not stored, they're computed
- ISA (is-a) hierarchies in ER models map to either single-table inheritance, table-per-type, or table-per-hierarchy in SQL — each has trade-offs

---

### Q27. Cardinality in DBMS 🟡

**Definition:**
Cardinality defines the number of occurrences in a relationship.

**Types:**
- **One-to-One (1:1)**: One employee has one passport
- **One-to-Many (1:N)**: One department has many employees
- **Many-to-Many (M:N)**: Many students enroll in many courses

**Code Example:**
```sql
-- 1:1 relationship
CREATE TABLE Employees (emp_id INT PRIMARY KEY, name VARCHAR(50));
CREATE TABLE Passports (passport_id INT PRIMARY KEY, emp_id INT UNIQUE,
    FOREIGN KEY (emp_id) REFERENCES Employees(emp_id));

-- 1:N relationship
CREATE TABLE Departments (dept_id INT PRIMARY KEY, name VARCHAR(50));
CREATE TABLE Employees (emp_id INT PRIMARY KEY, dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES Departments(dept_id));

-- M:N relationship (requires junction table)
CREATE TABLE Students (student_id INT PRIMARY KEY, name VARCHAR(50));
CREATE TABLE Courses (course_id INT PRIMARY KEY, title VARCHAR(50));
CREATE TABLE Enrollments (
    student_id INT,
    course_id INT,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);
```

**Key Takeaway:**
Cardinality determines table relationships and foreign key placement.

**⚡ Interviewer Expects:**
- Ability to identify the correct cardinality for a given real-world scenario
- Understanding of how cardinality determines where the foreign key goes (FK always goes on the "many" side)
- Knowledge that M:N relationships require a junction table and cannot be directly represented with a single foreign key

**🔍 Follow-up Questions:**
1. In a 1:N relationship between Department and Employee, which table holds the foreign key and why?
2. How do you implement a many-to-many relationship in SQL?
3. Can a 1:1 relationship have the foreign key in either table? When would you choose one side over the other?

**⚠️ Common Mistakes:**
- Putting the foreign key on the wrong side — in 1:N, the FK goes on the "many" side (Employee has dept_id, not Department has emp_id)
- Trying to implement M:N with a single foreign key — this is impossible; you need a junction table
- Confusing cardinality (relationship count) with selectivity (index concept) — they are different uses of the same word

**🧠 Edge Cases / Pitfalls:**
- In a 1:1 relationship, the FK can go in either table — put it in the table that is "optional" (the one that might not always have a corresponding row)
- Self-referencing relationships (Employee manages Employee) are valid and common — the FK references the same table's PK
- Cardinality affects query performance: high-cardinality columns (many unique values) are good index candidates; low-cardinality columns (few unique values like boolean) are poor index candidates

---

### Q28. Clustered vs Non-Clustered Index 🟡

**Definition:**
- **Clustered**: Physically sorts table data, one per table (usually primary key)
- **Non-Clustered**: Separate structure with pointers, multiple allowed

**Comparison:**

| Aspect | Clustered | Non-Clustered |
|--------|-----------|---------------|
| **Storage** | Sorts actual data | Separate index structure |
| **Count** | One per table | Multiple per table |
| **Speed** | Faster for range queries | Faster for lookups |
| **Memory** | Less (no duplicate data) | More (stores pointers) |

**Key Takeaway:**
Clustered index sorts data physically; non-clustered creates separate lookup structure.

**⚡ Interviewer Expects:**
- The critical InnoDB fact: InnoDB (MySQL's default engine) ALWAYS has a clustered index — if you don't define a primary key, InnoDB creates a hidden 6-byte row ID as the clustered index
- Understanding that in InnoDB, non-clustered indexes store the primary key value (not a physical pointer) as the row locator — so a non-clustered index lookup requires two B-tree traversals
- Knowledge that choosing a good clustered index key matters: sequential keys (auto-increment) are better than random UUIDs for insert performance

**🔍 Follow-up Questions:**
1. What happens in InnoDB if you don't define a primary key?
2. Why is a UUID a poor choice for a clustered index key in InnoDB?
3. How does a non-clustered index find the actual row data in InnoDB?

**⚠️ Common Mistakes:**
- Thinking you can choose not to have a clustered index in InnoDB — you always have one (either your PK, first UNIQUE NOT NULL column, or a hidden row ID)
- Not knowing that non-clustered index lookups in InnoDB require two B-tree traversals: first the secondary index, then the clustered index (primary key lookup)
- Saying "clustered index = primary key" — while often true, they are different concepts; the clustered index is the physical ordering, the PK is a logical constraint

**🧠 Edge Cases / Pitfalls:**
- Random UUID primary keys cause "page splits" in InnoDB — new rows insert in the middle of the B-tree, causing fragmentation and slow inserts; use `UUID_TO_BIN(UUID(), 1)` (time-ordered UUID) or auto-increment instead
- MyISAM (older MySQL engine) does NOT have clustered indexes — all indexes are non-clustered and store physical row pointers
- A covering index (non-clustered) that includes all queried columns avoids the second B-tree lookup entirely — this is called an "index-only scan"

---

### Q29. B-Tree and B+ Tree 🟡

**Definition:**
- **B-Tree**: Self-balancing tree for disk-based storage, used in databases
- **B+ Tree**: Variant where all data is in leaf nodes, better for range queries

**Characteristics:**
- **B-Tree**: Data in all nodes, direct access
- **B+ Tree**: Data only in leaves, linked list for range scans

**Key Takeaway:**
B+ Trees are preferred in databases for efficient range queries and sequential access.

**⚡ Interviewer Expects:**
- The key reason B+ Trees are used over B-Trees in databases: leaf nodes in B+ Trees are linked in a doubly-linked list, enabling efficient range scans without traversing back up the tree
- Understanding that in B-Trees, data is stored in ALL nodes (internal + leaf), while in B+ Trees, data is ONLY in leaf nodes — internal nodes store only keys for routing
- Knowledge of why B+ Trees have higher fan-out (more keys per node) than B-Trees, resulting in shallower trees and fewer disk I/Os

**🔍 Follow-up Questions:**
1. Why are B+ Trees preferred over B-Trees for database indexes?
2. What is the significance of the linked list at the leaf level of a B+ Tree?
3. How does the height of a B+ Tree relate to the number of disk I/Os needed for a lookup?

**⚠️ Common Mistakes:**
- Saying B-Tree and B+ Tree are the same — the critical difference is where data is stored and the leaf-level linked list
- Not knowing that "B" in B-Tree stands for "Balanced" (or "Bayer" after its inventor), not "Binary" — B-Trees have multiple children per node
- Forgetting that B+ Tree internal nodes store ONLY keys (no data), allowing more keys per node and a shallower tree

**🧠 Edge Cases / Pitfalls:**
- The leaf-level linked list in B+ Trees is what makes `BETWEEN`, `>`, `<`, and `ORDER BY` queries efficient — you find the start point, then scan the linked list sequentially
- Hash indexes (used in some databases) are faster for exact lookups (O(1)) but CANNOT support range queries — B+ Trees support both
- LSM Trees (Log-Structured Merge Trees) are an alternative to B+ Trees used in write-heavy systems (Cassandra, RocksDB) — they optimize writes at the cost of read amplification

---

### Q30. Locking Mechanisms 🟡

**Definition:**
Locks prevent concurrent transactions from interfering with each other.

**Types:**
- **Shared Lock (S)**: Multiple reads allowed
- **Exclusive Lock (X)**: No other access allowed
- **Update Lock (U)**: Prevents deadlock during updates

**Levels:**
- **Row-level**: Locks individual rows
- **Page-level**: Locks database pages
- **Table-level**: Locks entire table

**Key Takeaway:**
Locks ensure data consistency in concurrent environments but can impact performance.

**⚡ Interviewer Expects:**
- Understanding of lock compatibility matrix: Shared locks are compatible with other Shared locks, but Exclusive locks are incompatible with everything
- Knowledge of the two-phase locking (2PL) protocol: growing phase (acquire locks) and shrinking phase (release locks)
- Awareness that modern databases use MVCC to reduce locking — readers don't block writers and writers don't block readers

**🔍 Follow-up Questions:**
1. What is the difference between optimistic and pessimistic locking?
2. What is the two-phase locking protocol and what does it guarantee?
3. How does MVCC reduce the need for read locks?

**⚠️ Common Mistakes:**
- Not knowing that a Shared lock (read lock) allows multiple concurrent readers but blocks writers
- Confusing row-level locking with table-level locking — row-level is more granular and allows higher concurrency but has more overhead
- Forgetting that lock escalation can occur: many row locks can be escalated to a table lock by the database engine to reduce overhead

**🧠 Edge Cases / Pitfalls:**
- Optimistic locking (using a version column) is not a real database lock — it's an application-level pattern that detects conflicts at commit time using a version number or timestamp
- Gap locks (InnoDB) lock the gap between index values to prevent phantom reads — they can cause unexpected blocking in REPEATABLE READ isolation level
- Intent locks (IS, IX) are table-level locks that signal intent to acquire row-level locks — they prevent table-level operations from conflicting with row-level operations

---

### Q31. Deadlock 🟡

**Definition:**
Deadlock occurs when two or more transactions wait for each other to release locks, creating a cycle.

**Example:**
```sql
-- Transaction 1
BEGIN TRANSACTION;
UPDATE Accounts SET balance = balance - 100 WHERE id = 1;  -- Locks row 1
-- ... waiting for row 2 ...
UPDATE Accounts SET balance = balance + 100 WHERE id = 2;  -- Blocked by T2
COMMIT;

-- Transaction 2 (concurrent)
BEGIN TRANSACTION;
UPDATE Accounts SET balance = balance - 50 WHERE id = 2;   -- Locks row 2
-- ... waiting for row 1 ...
UPDATE Accounts SET balance = balance + 50 WHERE id = 1;   -- Blocked by T1
COMMIT;
-- DEADLOCK!
```

**Prevention:**
- Lock resources in same order
- Use timeout mechanisms
- Reduce transaction duration

**Key Takeaway:**
Deadlocks occur when transactions wait circularly; prevent by ordering resource access.

**⚡ Interviewer Expects:**
- The four Coffman conditions for deadlock: Mutual Exclusion, Hold and Wait, No Preemption, Circular Wait — all four must hold simultaneously for a deadlock to occur
- Understanding that breaking ANY ONE of the four conditions prevents deadlock
- Knowledge of deadlock detection vs prevention vs avoidance strategies

**🔍 Follow-up Questions:**
1. What are the four Coffman conditions for deadlock? How can you break each one?
2. How does a database detect and resolve a deadlock?
3. What is the difference between deadlock prevention and deadlock avoidance?

**⚠️ Common Mistakes:**
- Not knowing the four Coffman conditions — just saying "two transactions wait for each other" is incomplete
- Thinking deadlocks are always bugs — they are a natural consequence of concurrent access; the database handles them by killing one transaction (the "victim")
- Not knowing that the database automatically detects deadlocks using a wait-for graph and rolls back the transaction with the least cost

**🧠 Edge Cases / Pitfalls:**
- **Coffman Conditions**: (1) Mutual Exclusion — resources cannot be shared; (2) Hold and Wait — process holds one resource while waiting for another; (3) No Preemption — resources cannot be forcibly taken; (4) Circular Wait — circular chain of processes each waiting for the next
- Breaking Circular Wait (always acquire locks in the same global order) is the most practical prevention strategy in databases
- Livelock is different from deadlock: in livelock, transactions keep retrying and backing off but never make progress — they're "alive" but stuck
- InnoDB detects deadlocks immediately using a wait-for graph and automatically rolls back the transaction that has done the least work

---

### Q32. UNION vs UNION ALL 🟡

**Definition:**
Both combine results from multiple SELECT queries.
- **UNION**: Removes duplicates
- **UNION ALL**: Keeps all rows (faster)

**Code Examples:**
```sql
-- UNION (removes duplicates)
SELECT name FROM Employees WHERE dept = 'IT'
UNION
SELECT name FROM Employees WHERE dept = 'HR';

-- UNION ALL (keeps duplicates, faster)
SELECT name FROM Employees WHERE dept = 'IT'
UNION ALL
SELECT name FROM Employees WHERE dept = 'HR';

-- Columns must match
SELECT emp_id, name FROM Employees
UNION
SELECT customer_id, name FROM Customers;
```

**Key Takeaway:**
Use UNION ALL when duplicates are acceptable for better performance.

**⚡ Interviewer Expects:**
- Understanding WHY UNION is slower: it performs a DISTINCT operation (sort + dedup) on the combined result set
- Knowledge that both queries in a UNION must have the same number of columns and compatible data types
- Awareness that UNION ALL is almost always preferred when you know there are no duplicates or duplicates are acceptable

**🔍 Follow-up Questions:**
1. Why is UNION ALL faster than UNION?
2. Can you use ORDER BY in individual SELECT statements within a UNION?
3. What happens if the column data types don't match in a UNION?

**⚠️ Common Mistakes:**
- Using UNION when UNION ALL would work — UNION adds an expensive deduplication step that's unnecessary if the data sets are already distinct
- Trying to ORDER BY in individual SELECT statements within a UNION — this is not allowed in most databases; ORDER BY must come at the end of the entire UNION query
- Not knowing that column names in the result come from the FIRST SELECT statement in the UNION

**🧠 Edge Cases / Pitfalls:**
- UNION removes duplicates based on ALL columns — if two rows differ in even one column, they are not considered duplicates
- You can use UNION to combine results from different tables with different structures, as long as column count and types are compatible
- INTERSECT and EXCEPT (MINUS in Oracle) are related set operations — INTERSECT returns rows in both, EXCEPT returns rows in first but not second

---

### Q33. Window Functions 🟡

**Definition:**
Window functions perform calculations across rows related to current row without grouping.

**Common Functions:**
- ROW_NUMBER(), RANK(), DENSE_RANK()
- SUM(), AVG(), COUNT() with OVER()
- LEAD(), LAG()

**Code Examples:**
```sql
-- ROW_NUMBER: Unique sequential number
SELECT name, salary,
       ROW_NUMBER() OVER (ORDER BY salary DESC) as row_num
FROM Employees;

-- RANK: Rank with gaps for ties
SELECT name, salary,
       RANK() OVER (ORDER BY salary DESC) as rank
FROM Employees;

-- Partition by department
SELECT name, department, salary,
       RANK() OVER (PARTITION BY department ORDER BY salary DESC) as dept_rank
FROM Employees;

-- Running total
SELECT date, amount,
       SUM(amount) OVER (ORDER BY date) as running_total
FROM Sales;

-- LAG and LEAD
SELECT name, salary,
       LAG(salary) OVER (ORDER BY hire_date) as prev_salary,
       LEAD(salary) OVER (ORDER BY hire_date) as next_salary
FROM Employees;
```

**Key Takeaway:**
Window functions enable complex analytics without grouping, preserving individual rows.

**⚡ Interviewer Expects:**
- Understanding the difference between RANK(), DENSE_RANK(), and ROW_NUMBER() — especially how they handle ties
- Ability to write a query to find the Nth highest salary using window functions
- Knowledge of PARTITION BY (divides rows into groups) vs ORDER BY (defines order within the window)

**🔍 Follow-up Questions:**
1. What is the difference between RANK() and DENSE_RANK() when there are ties?
2. Write a query to find the top 3 earners in each department.
3. What is the difference between a window function and GROUP BY?

**⚠️ Common Mistakes:**
- Confusing RANK() and DENSE_RANK(): RANK() leaves gaps after ties (1,1,3), DENSE_RANK() does not (1,1,2)
- Forgetting that window functions cannot be used in WHERE clause — use a subquery or CTE to filter on window function results
- Not understanding that PARTITION BY in window functions is NOT the same as GROUP BY — GROUP BY collapses rows, PARTITION BY does not

**🧠 Edge Cases / Pitfalls:**
- `ROW_NUMBER() OVER (PARTITION BY dept ORDER BY salary DESC)` is the standard pattern for "top N per group" queries — filter with `WHERE rn <= 3` in an outer query
- The FRAME clause (`ROWS BETWEEN`, `RANGE BETWEEN`) controls which rows are included in the window — default is `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` for running totals
- Window functions are evaluated AFTER WHERE and GROUP BY but BEFORE ORDER BY — you cannot filter on a window function result in the same query's WHERE clause

---

### Q34. CTE (Common Table Expression) 🟡

**Definition:**
CTE is a temporary named result set that exists within a single query. Makes complex queries readable.

**Code Examples:**
```sql
-- Basic CTE
WITH HighEarners AS (
    SELECT * FROM Employees WHERE salary > 80000
)
SELECT name, salary FROM HighEarners WHERE department = 'IT';

-- Multiple CTEs
WITH
DeptAvg AS (
    SELECT dept_id, AVG(salary) as avg_salary FROM Employees GROUP BY dept_id
),
HighPerformers AS (
    SELECT emp_id, name, dept_id, salary FROM Employees WHERE rating > 4
)
SELECT h.name, h.salary, d.avg_salary
FROM HighPerformers h
JOIN DeptAvg d ON h.dept_id = d.dept_id;

-- Recursive CTE (organizational hierarchy)
WITH RECURSIVE EmployeeHierarchy AS (
    SELECT emp_id, name, manager_id, 1 as level
    FROM Employees
    WHERE manager_id IS NULL
    
    UNION ALL
    
    SELECT e.emp_id, e.name, e.manager_id, eh.level + 1
    FROM Employees e
    JOIN EmployeeHierarchy eh ON e.manager_id = eh.emp_id
)
SELECT * FROM EmployeeHierarchy ORDER BY level;
```

**Key Takeaway:**
CTEs improve query readability and enable recursive queries for hierarchical data.

**⚡ Interviewer Expects:**
- Understanding the difference between a CTE and a subquery — CTEs are named, reusable within the query, and can be recursive
- Knowledge of recursive CTEs: anchor member (base case) + recursive member (iterative step) + termination condition
- Awareness that CTEs are NOT materialized by default in most databases — they may be inlined (re-executed) each time they're referenced

**🔍 Follow-up Questions:**
1. What is the difference between a CTE and a derived table (subquery in FROM)?
2. Write a recursive CTE to traverse an employee hierarchy.
3. Are CTEs always more efficient than subqueries?

**⚠️ Common Mistakes:**
- Thinking CTEs are always materialized (computed once and cached) — in PostgreSQL and MySQL, CTEs may be inlined and re-executed each time they're referenced (PostgreSQL 12+ changed this behavior)
- Forgetting the UNION ALL in recursive CTEs — using UNION instead of UNION ALL in the recursive part causes deduplication on every iteration, which is usually wrong and slow
- Not adding a termination condition in recursive CTEs — without a proper base case or cycle detection, recursive CTEs can run infinitely

**🧠 Edge Cases / Pitfalls:**
- In PostgreSQL before version 12, CTEs were always materialized (optimization fence) — this was a performance feature/bug depending on context; PostgreSQL 12+ allows the optimizer to inline them
- Recursive CTEs require a `MAXRECURSION` hint in SQL Server (default 100) to prevent infinite loops — MySQL uses `cte_max_recursion_depth`
- Multiple CTEs in a single WITH clause can reference each other (later CTEs can reference earlier ones), but not circularly

---

### Q35. Data Warehousing Basics 🟡

**Definition:**
Data warehouse is a centralized repository for integrated data from multiple sources, optimized for analysis.

**Characteristics:**
- **Subject-oriented**: Organized by business area
- **Integrated**: Consistent data from various sources
- **Time-variant**: Historical data
- **Non-volatile**: Read-only, not updated

**Components:**
- **ETL**: Extract, Transform, Load
- **OLAP**: Online Analytical Processing
- **Data Marts**: Subset for specific departments

**Key Takeaway:**
Data warehouses store historical data for business intelligence and analytics, separate from operational databases.

**⚡ Interviewer Expects:**
- Clear distinction between OLTP (operational) and OLAP (analytical) workloads and why they need separate systems
- Understanding of the ETL process and why it's necessary
- Knowledge of dimensional modeling concepts: fact tables, dimension tables, star schema

**🔍 Follow-up Questions:**
1. Why can't you run analytics queries directly on your OLTP database?
2. What is the difference between ETL and ELT?
3. What is a fact table vs a dimension table?

**⚠️ Common Mistakes:**
- Not knowing why OLTP and OLAP are separated — analytics queries (full table scans, complex aggregations) would lock and slow down the transactional database
- Confusing ETL (Extract-Transform-Load) with ELT (Extract-Load-Transform) — ELT loads raw data first and transforms in the warehouse (modern approach with tools like dbt)
- Not knowing that data warehouses are typically denormalized (star/snowflake schema) for query performance

**🧠 Edge Cases / Pitfalls:**
- Modern data lakehouses (Databricks Delta Lake, Apache Iceberg) blur the line between data lakes and data warehouses — they support ACID transactions on large-scale analytical data
- Slowly Changing Dimensions (SCD) are a key data warehousing concept: how do you handle changes to dimension data (e.g., customer address changes)? Type 1 (overwrite), Type 2 (add new row), Type 3 (add column)
- Column-oriented storage (used in Redshift, BigQuery, Snowflake) is fundamentally different from row-oriented storage — it's optimized for analytical queries that read few columns across many rows

---

## ADVANCED LEVEL QUESTIONS

### Q36. Query Optimization Techniques 🔴

**Techniques:**
1. **Use indexes** on frequently queried columns
2. **Avoid SELECT \***, specify needed columns
3. **Use EXPLAIN** to analyze query plans
4. **Optimize JOINs** (proper join order)
5. **Avoid subqueries** when JOINs work
6. **Use LIMIT** for large result sets
7. **Partition large tables**
8. **Update statistics** regularly

**Code Examples:**
```sql
-- Bad
SELECT * FROM Orders WHERE YEAR(order_date) = 2023;

-- Good
SELECT order_id, customer_id, amount 
FROM Orders 
WHERE order_date >= '2023-01-01' AND order_date < '2024-01-01';

-- Use EXPLAIN
EXPLAIN SELECT * FROM Employees WHERE department = 'IT';
```

**Key Takeaway:**
Optimize queries through proper indexing, avoiding full scans, and analyzing execution plans.

**⚡ Interviewer Expects:**
- Ability to read and interpret an EXPLAIN/EXPLAIN ANALYZE output — specifically identifying full table scans, index usage, and join types
- Understanding of sargable vs non-sargable predicates — a predicate is sargable if the optimizer can use an index for it
- Knowledge of query hints and when to use them vs trusting the optimizer

**🔍 Follow-up Questions:**
1. What does "sargable" mean and why does it matter for query optimization?
2. How do you interpret the output of EXPLAIN in MySQL?
3. What is the N+1 query problem and how do you fix it?

**⚠️ Common Mistakes:**
- Using functions on indexed columns in WHERE: `WHERE YEAR(created_at) = 2023` is NOT sargable — use range condition instead
- Not knowing that `SELECT *` prevents covering index optimization — always select only needed columns
- Forgetting that JOIN order matters for the optimizer — put the most selective (smallest result) table first

**🧠 Edge Cases / Pitfalls:**
- **Sargable predicates**: `WHERE salary > 50000` is sargable (can use index); `WHERE salary + 1000 > 51000` is NOT sargable (function on column prevents index use)
- The N+1 problem: fetching 100 orders then making 100 separate queries for each order's customer — fix with a JOIN or eager loading
- Query plan caching: the optimizer caches execution plans; stale statistics can cause the optimizer to choose a bad plan — run `ANALYZE TABLE` to update statistics

---

### Q37. CAP Theorem 🔴

**Definition:**
CAP Theorem states distributed systems can guarantee only 2 of 3:
- **Consistency**: All nodes see same data
- **Availability**: System always responds
- **Partition Tolerance**: Works despite network failures

**Examples:**
- **CA**: Traditional RDBMS (not partition-tolerant)
- **CP**: MongoDB, HBase (consistent, partition-tolerant)
- **AP**: Cassandra, DynamoDB (available, partition-tolerant)

**Key Takeaway:**
In distributed systems, choose 2 of CAP based on business needs.

**⚡ Interviewer Expects:**
- The critical insight that Partition Tolerance is NOT optional in real distributed systems — network partitions WILL happen, so you always choose between CP and AP
- Understanding that "CA" systems (like traditional RDBMS) are only CA because they run on a single node — once you distribute them, you must choose CP or AP
- Knowledge of the PACELC theorem (an extension of CAP) that also considers latency trade-offs even when there's no partition

**🔍 Follow-up Questions:**
1. Why is Partition Tolerance not really optional in distributed systems?
2. What does it mean for a system to be "eventually consistent"?
3. What is the PACELC theorem and how does it extend CAP?

**⚠️ Common Mistakes:**
- Saying "we can choose CA" for a distributed system — in a distributed system, network partitions are inevitable, so you MUST tolerate partitions; the real choice is CP vs AP
- Thinking CAP means you completely sacrifice one property — in practice, systems make nuanced trade-offs (e.g., Cassandra is AP but offers tunable consistency)
- Not knowing concrete examples: MongoDB (CP by default), Cassandra (AP), DynamoDB (AP with optional strong consistency)

**🧠 Edge Cases / Pitfalls:**
- **PACELC**: When there's no Partition (P), you still choose between Latency (L) and Consistency (C) — this is the trade-off that matters most in normal operation
- "Eventual consistency" doesn't mean "eventually correct" — it means all replicas will converge to the same value IF no new updates are made
- Google Spanner claims to be CA+P using TrueTime (GPS/atomic clocks) — it achieves external consistency with very low partition probability, challenging the CAP theorem's assumptions

---

### Q38. NoSQL vs SQL 🔴

**Comparison:**

| Aspect | SQL | NoSQL |
|--------|-----|-------|
| **Schema** | Fixed schema | Flexible schema |
| **Scaling** | Vertical (up) | Horizontal (out) |
| **ACID** | Full support | Eventual consistency |
| **Use Case** | Structured data, complex queries | Unstructured data, high volume |
| **Examples** | MySQL, PostgreSQL | MongoDB, Cassandra |

**Key Takeaway:**
SQL for structured data with ACID, NoSQL for scalability and flexible schema.

**⚡ Interviewer Expects:**
- Specific use cases for each NoSQL type — not just "NoSQL is for big data"
- Understanding that NoSQL is not a single thing — document, key-value, column-family, and graph databases have very different use cases
- Knowledge of when NOT to use NoSQL — complex relationships, strong consistency requirements, ad-hoc queries

**🔍 Follow-up Questions:**
1. What are the four main types of NoSQL databases and what is each best suited for?
2. When would you choose MongoDB over PostgreSQL?
3. Can NoSQL databases support ACID transactions? Give an example.

**⚠️ Common Mistakes:**
- Treating all NoSQL databases as the same — MongoDB (document), Redis (key-value), Cassandra (column-family), and Neo4j (graph) are fundamentally different
- Saying NoSQL doesn't support ACID — MongoDB 4.0+ supports multi-document ACID transactions; FaunaDB is fully ACID
- Choosing NoSQL just because "it scales better" without understanding the consistency trade-offs

**🧠 Edge Cases / Pitfalls:**
- **Document DB** (MongoDB, CouchDB): Best for content management, catalogs, user profiles — data that's naturally hierarchical and read together
- **Key-Value** (Redis, DynamoDB): Best for caching, session storage, shopping carts — simple lookups by a single key, extremely fast
- **Column-Family** (Cassandra, HBase): Best for time-series data, IoT sensor data, write-heavy workloads — optimized for writes and range scans on a partition key
- **Graph DB** (Neo4j, Amazon Neptune): Best for social networks, recommendation engines, fraud detection — data with complex many-to-many relationships where relationship traversal is the primary query
- Polyglot persistence: modern systems often use multiple database types — PostgreSQL for transactions, Redis for caching, Elasticsearch for search, Cassandra for time-series

---

### Q39. Sharding and Partitioning 🔴

**Definition:**
- **Partitioning**: Split table into smaller pieces on same server
- **Sharding**: Distribute data across multiple servers

**Types:**
- **Horizontal**: Split rows
- **Vertical**: Split columns
- **Range**: By value ranges
- **Hash**: By hash function

**Code Example:**
```sql
-- Range partitioning
CREATE TABLE Orders (
    order_id INT,
    order_date DATE,
    amount DECIMAL(10,2)
)
PARTITION BY RANGE (YEAR(order_date)) (
    PARTITION p2021 VALUES LESS THAN (2022),
    PARTITION p2022 VALUES LESS THAN (2023),
    PARTITION p2023 VALUES LESS THAN (2024)
);
```

**Key Takeaway:**
Partitioning improves query performance; sharding enables horizontal scaling.

**⚡ Interviewer Expects:**
- Understanding of the "hot spot" problem: when a shard key causes uneven data distribution (e.g., using user_id where 90% of traffic is from 10% of users)
- Knowledge of consistent hashing as a solution to the hot spot problem and to minimize data movement when adding/removing shards
- Awareness of the trade-offs: sharding makes cross-shard queries (JOINs, aggregations) very expensive

**🔍 Follow-up Questions:**
1. What is the hot spot problem in sharding and how do you prevent it?
2. How does consistent hashing work and why is it better than simple modulo hashing for sharding?
3. What are the challenges of running a JOIN query across multiple shards?

**⚠️ Common Mistakes:**
- Choosing a poor shard key — using a timestamp as a shard key causes all writes to go to the latest shard (hot spot); using a low-cardinality key (like country) causes uneven distribution
- Not knowing that cross-shard transactions require distributed transaction protocols (2PC) which are complex and slow
- Confusing horizontal partitioning (splitting rows across shards) with vertical partitioning (splitting columns)

**🧠 Edge Cases / Pitfalls:**
- **Hot Spot Problem**: If you shard by `user_id` but celebrity users have millions of followers, their shard gets overwhelmed — solution: add a random suffix to the shard key or use consistent hashing with virtual nodes
- **Consistent Hashing**: Maps both data and servers to a ring; adding/removing a server only moves ~1/N of the data (vs modulo hashing which moves ~N-1/N of data)
- **Resharding**: When a shard grows too large, you need to split it — this is operationally complex and requires careful data migration
- Cross-shard queries: `SELECT COUNT(*) FROM orders` across 10 shards requires querying all 10 shards and summing results — this is called "scatter-gather" and is expensive

---

### Q40. Replication 🔴

**Definition:**
Replication copies data to multiple database servers for availability and load distribution.

**Types:**
- **Master-Slave**: One writes, multiple read
- **Master-Master**: Multiple writers
- **Synchronous**: Immediate consistency
- **Asynchronous**: Eventual consistency

**Key Takeaway:**
Replication improves availability and read performance through data redundancy.

---

**Key Takeaway:**
Replication improves availability and read performance through data redundancy.

**⚡ Interviewer Expects:**
- Understanding of replication lag in asynchronous replication and its implications (reading stale data from a replica)
- Knowledge of the trade-off between synchronous (strong consistency, higher latency) and asynchronous (eventual consistency, lower latency) replication
- Awareness of split-brain problem in master-master replication and how it's handled

**🔍 Follow-up Questions:**
1. What is replication lag and what problems can it cause?
2. What is the split-brain problem in master-master replication?
3. How does MySQL binlog-based replication work?

**⚠️ Common Mistakes:**
- Thinking replication is the same as backup — replication provides high availability but if you accidentally delete data, the deletion replicates to all replicas immediately
- Not knowing about replication lag — reads from a replica may return stale data if the replica hasn't caught up with the master
- Confusing synchronous and asynchronous replication trade-offs — synchronous ensures no data loss but adds write latency; asynchronous is faster but risks data loss on master failure

**🧠 Edge Cases / Pitfalls:**
- **Split-brain**: In master-master replication, if the network between masters fails, both think they're the primary and accept writes — when the network recovers, you have conflicting data that must be resolved
- **Read-your-writes consistency**: After writing to the master, immediately reading from a replica may not show your write (due to lag) — applications must route reads to the master for data they just wrote
- Semi-synchronous replication (MySQL): The master waits for at least one replica to acknowledge receipt (not apply) before committing — a middle ground between sync and async

---

### Q41. Two-Phase Commit 🔴

**Definition:**
Two-Phase Commit (2PC) is a distributed transaction protocol that ensures atomicity across multiple database nodes or services. It coordinates all participants to either all commit or all abort a transaction.

**Why it matters:**
In distributed systems, a transaction may span multiple databases or services. 2PC ensures that either all nodes commit the transaction or all roll it back — preventing partial commits.

**The Two Phases:**

**Phase 1 — Prepare (Voting Phase):**
```
Coordinator → All Participants: "Can you commit?"
Each Participant: Writes to WAL, acquires locks, responds "YES" or "NO"
```

**Phase 2 — Commit/Abort (Decision Phase):**
```
If ALL said YES → Coordinator sends COMMIT to all
If ANY said NO  → Coordinator sends ABORT to all
Each Participant: Executes the decision and releases locks
```

**Code Example (Conceptual):**
```sql
-- Coordinator initiates distributed transaction
-- Node 1: Debit account
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance - 100 WHERE id = 1;
-- PREPARE (Phase 1): Write to WAL, hold locks, respond YES

-- Node 2: Credit account  
BEGIN TRANSACTION;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;
-- PREPARE (Phase 1): Write to WAL, hold locks, respond YES

-- Coordinator receives YES from both → sends COMMIT (Phase 2)
-- Both nodes COMMIT and release locks
```

**Key Takeaway:**
2PC guarantees atomicity across distributed nodes but is blocking — if the coordinator crashes after Phase 1, participants hold locks indefinitely until the coordinator recovers.

**⚡ Interviewer Expects:**
- Understanding of the blocking problem: if the coordinator crashes between Phase 1 and Phase 2, participants are stuck holding locks waiting for a decision
- Knowledge of why 2PC is rarely used in microservices — the Saga pattern is preferred for its non-blocking nature
- Awareness that 2PC sacrifices availability (CAP theorem) for consistency

**🔍 Follow-up Questions:**
1. What happens if the coordinator crashes after Phase 1 but before Phase 2 in 2PC?
2. What is the difference between 2PC and the Saga pattern for distributed transactions?
3. Why is 2PC considered a "blocking" protocol?

**⚠️ Common Mistakes:**
- Not knowing the blocking problem — if the coordinator fails after sending PREPARE but before sending COMMIT/ABORT, all participants hold locks indefinitely
- Confusing 2PC (database protocol) with 2PL (Two-Phase Locking — a concurrency control protocol) — they are completely different
- Thinking 2PC is the standard solution for microservices — it's not; Saga pattern (choreography or orchestration) is preferred

**🧠 Edge Cases / Pitfalls:**
- Three-Phase Commit (3PC) was designed to solve the blocking problem of 2PC by adding a "pre-commit" phase, but it's rarely used in practice due to complexity
- In the event of a network partition during Phase 2, some participants may commit while others abort — this is the "heuristic decision" problem
- Modern distributed databases (Google Spanner, CockroachDB) implement distributed transactions without traditional 2PC by using consensus protocols (Paxos/Raft)

---

### Q42. Serializability 🔴

**Definition:**
Serializability is the highest level of isolation for concurrent transactions. A schedule is serializable if its outcome is equivalent to some serial (one-at-a-time) execution of the same transactions.

**Why it matters:**
Serializability ensures that concurrent transactions produce correct results — as if they ran one after another, even though they actually ran concurrently.

**Types:**
- **Conflict Serializability**: Based on conflicting operations (read-write, write-read, write-write on same data)
- **View Serializability**: Based on what each transaction reads and what produces the final write

**Code Example:**
```sql
-- Schedule S1 (Concurrent):
-- T1: Read(A), Write(A)
-- T2: Read(A), Write(A)
-- Interleaved: T1:Read(A), T2:Read(A), T1:Write(A), T2:Write(A)

-- Serial Schedule S2:
-- T1: Read(A), Write(A) → then T2: Read(A), Write(A)

-- Serial Schedule S3:
-- T2: Read(A), Write(A) → then T1: Read(A), Write(A)

-- S1 is serializable if it produces same result as S2 or S3

-- Test with Precedence Graph:
-- If T1 reads A before T2 writes A → edge T1→T2
-- If T2 reads A before T1 writes A → edge T2→T1
-- If graph has NO cycle → conflict serializable
```

**Key Takeaway:**
A schedule is conflict serializable if its precedence graph has no cycles. Serializable isolation is the strongest but most expensive isolation level.

**⚡ Interviewer Expects:**
- Ability to construct a precedence (serialization) graph and determine if a schedule is conflict serializable
- Understanding that Serializable isolation level in SQL doesn't always mean true serializability — it's implemented via locking or MVCC with snapshot isolation
- Knowledge that Serializable is the most correct but least performant isolation level

**🔍 Follow-up Questions:**
1. How do you determine if a schedule is conflict serializable?
2. What is the difference between conflict serializability and view serializability?
3. How does the database implement Serializable isolation level?

**⚠️ Common Mistakes:**
- Confusing "Serializable isolation level" with "true serializability" — PostgreSQL's Serializable uses Serializable Snapshot Isolation (SSI), which detects and aborts conflicting transactions
- Not knowing how to build a precedence graph — draw a node for each transaction, add an edge T1→T2 if T1 performs an operation that conflicts with T2's later operation on the same data
- Forgetting that view serializability is a superset of conflict serializability — every conflict serializable schedule is view serializable, but not vice versa

**🧠 Edge Cases / Pitfalls:**
- Checking view serializability is NP-complete — this is why databases use conflict serializability (polynomial time) in practice
- A schedule can be view serializable but not conflict serializable — this is a theoretical distinction rarely tested in practice
- Strict 2PL (two-phase locking) guarantees conflict serializability AND recoverability — it's the most common implementation

---

### Q43. Phantom Read, Dirty Read 🔴

**Definition:**
Concurrency anomalies that occur when transactions execute simultaneously without proper isolation:

- **Dirty Read**: Transaction reads uncommitted data from another transaction
- **Non-Repeatable Read**: Same query returns different results within a transaction (a row was modified)
- **Phantom Read**: Same query returns different rows within a transaction (rows were inserted/deleted)

**Why it matters:**
Understanding these anomalies is essential for choosing the right isolation level and preventing data integrity issues.

**Code Examples:**
```sql
-- DIRTY READ Example:
-- T1: UPDATE accounts SET balance = 1000 WHERE id = 1; (not committed)
-- T2: SELECT balance FROM accounts WHERE id = 1; → reads 1000 (dirty!)
-- T1: ROLLBACK; → balance was never actually 1000
-- T2 made a decision based on data that never existed

-- NON-REPEATABLE READ Example:
-- T1: SELECT salary FROM employees WHERE id = 5; → returns 50000
-- T2: UPDATE employees SET salary = 60000 WHERE id = 5; COMMIT;
-- T1: SELECT salary FROM employees WHERE id = 5; → returns 60000 (different!)
-- T1 got different results for the same query within one transaction

-- PHANTOM READ Example:
-- T1: SELECT COUNT(*) FROM orders WHERE date = '2024-01-01'; → returns 10
-- T2: INSERT INTO orders (date, ...) VALUES ('2024-01-01', ...); COMMIT;
-- T1: SELECT COUNT(*) FROM orders WHERE date = '2024-01-01'; → returns 11 (phantom!)
-- A new row "appeared" that wasn't there before
```

**Key Takeaway:**
Dirty Read < Non-Repeatable Read < Phantom Read in severity. Higher isolation levels prevent more anomalies but reduce concurrency.

**⚡ Interviewer Expects:**
- Clear distinction between all three anomalies with concrete examples
- Understanding which isolation level prevents which anomaly
- Knowledge that phantom reads require predicate locking or gap locks to prevent — row locks alone are insufficient

**🔍 Follow-up Questions:**
1. What is the difference between a non-repeatable read and a phantom read?
2. Which isolation level prevents phantom reads?
3. How does InnoDB prevent phantom reads in REPEATABLE READ isolation level?

**⚠️ Common Mistakes:**
- Confusing non-repeatable read (existing row changed) with phantom read (new rows appeared/disappeared) — they are different anomalies
- Not knowing that preventing phantom reads requires range/predicate locking, not just row locking
- Thinking READ COMMITTED prevents non-repeatable reads — it does NOT; you need REPEATABLE READ or higher

**🧠 Edge Cases / Pitfalls:**
- InnoDB in REPEATABLE READ uses gap locks and next-key locks to prevent phantom reads — this is stronger than the SQL standard requires for REPEATABLE READ
- MVCC-based systems (PostgreSQL) prevent dirty reads and non-repeatable reads naturally through snapshot isolation, but phantom reads can still occur at REPEATABLE READ level
- Write skew is another anomaly not covered by the three classic ones: two transactions read the same data, make decisions based on it, and write non-overlapping data — the combined result violates a constraint

---

### Q44. Isolation Levels 🔴

**Definition:**
SQL defines four isolation levels that control the trade-off between data consistency and concurrency performance:

| Isolation Level | Dirty Read | Non-Repeatable Read | Phantom Read |
|----------------|------------|---------------------|--------------|
| READ UNCOMMITTED | ✅ Possible | ✅ Possible | ✅ Possible |
| READ COMMITTED | ❌ Prevented | ✅ Possible | ✅ Possible |
| REPEATABLE READ | ❌ Prevented | ❌ Prevented | ✅ Possible* |
| SERIALIZABLE | ❌ Prevented | ❌ Prevented | ❌ Prevented |

*InnoDB prevents phantom reads even at REPEATABLE READ using gap locks

**Why it matters:**
Choosing the wrong isolation level causes data integrity issues (too low) or performance problems (too high).

**Code Examples:**
```sql
-- Set isolation level (MySQL)
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;
SET SESSION TRANSACTION ISOLATION LEVEL SERIALIZABLE;

-- Check current isolation level
SELECT @@transaction_isolation;  -- MySQL 8.0+

-- PostgreSQL
SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
SHOW transaction_isolation;

-- Default isolation levels:
-- PostgreSQL: READ COMMITTED
-- MySQL InnoDB: REPEATABLE READ
-- SQL Server: READ COMMITTED
-- Oracle: READ COMMITTED
```

**Key Takeaway:**
Higher isolation = more consistency but less concurrency. READ COMMITTED is the default in PostgreSQL; REPEATABLE READ is the default in MySQL InnoDB.

**⚡ Interviewer Expects:**
- Knowing the default isolation level for major databases: PostgreSQL = READ COMMITTED, MySQL InnoDB = REPEATABLE READ
- Understanding that SERIALIZABLE is rarely used in production due to performance cost — most applications use READ COMMITTED
- Knowledge that "Serializable" in PostgreSQL is implemented as Serializable Snapshot Isolation (SSI), not traditional locking

**🔍 Follow-up Questions:**
1. What is the default isolation level in PostgreSQL vs MySQL?
2. Why is READ UNCOMMITTED almost never used in production?
3. How does PostgreSQL implement Serializable isolation differently from MySQL?

**⚠️ Common Mistakes:**
- Not knowing the default isolation levels — PostgreSQL defaults to READ COMMITTED, MySQL InnoDB defaults to REPEATABLE READ — this is a very common interview question
- Thinking SERIALIZABLE means "transactions run one at a time" — modern implementations use optimistic concurrency (SSI) to allow parallelism while detecting conflicts
- Forgetting that READ UNCOMMITTED allows dirty reads — it's almost never appropriate for production use

**🧠 Edge Cases / Pitfalls:**
- PostgreSQL's REPEATABLE READ is actually stronger than the SQL standard requires — it prevents phantom reads too (using MVCC snapshots)
- MySQL's REPEATABLE READ uses gap locks to prevent phantoms, which can cause unexpected blocking
- Snapshot Isolation (used by PostgreSQL, Oracle) is NOT the same as REPEATABLE READ — it prevents write-write conflicts differently and can allow write skew anomalies that true Serializable prevents

---

### Q45. Database Design Best Practices 🔴

**Definition:**
Database design best practices are principles that ensure scalability, maintainability, performance, and data integrity in production systems.

**Key Principles:**
1. **Normalize appropriately** — 3NF for OLTP, denormalize for OLAP
2. **Choose meaningful primary keys** — prefer surrogate keys (auto-increment) over natural keys
3. **Index strategically** — index foreign keys, frequently queried columns, but not everything
4. **Use appropriate data types** — don't use VARCHAR(255) for everything
5. **Plan for growth** — design with future scale in mind

**Code Example:**
```sql
-- Good design practices
CREATE TABLE users (
    user_id     BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,  -- Surrogate key
    email       VARCHAR(254) NOT NULL UNIQUE,                -- Appropriate size
    username    VARCHAR(50) NOT NULL,
    created_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at  TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    is_active   TINYINT(1) NOT NULL DEFAULT 1,
    INDEX idx_email (email),                                 -- Index on lookup column
    INDEX idx_created (created_at)                           -- Index for time-based queries
);

-- Avoid: Using TEXT for short strings, no indexes on FK columns
-- Avoid: Storing comma-separated values in a single column
-- Avoid: Using FLOAT for monetary values (use DECIMAL)
CREATE TABLE transactions (
    amount DECIMAL(15, 2) NOT NULL  -- Exact precision for money
);
```

**Key Takeaway:**
Good database design balances normalization, performance, and maintainability — always consider the read/write patterns of your application.

**⚡ Interviewer Expects:**
- Understanding of surrogate vs natural keys and when each is appropriate
- Knowledge of common anti-patterns: storing JSON in a column, comma-separated values, using wrong data types
- Awareness of the importance of indexing foreign keys (MySQL doesn't auto-index FKs, PostgreSQL does)

**🔍 Follow-up Questions:**
1. What is the difference between a surrogate key and a natural key? When would you use each?
2. Why should you avoid storing comma-separated values in a single column?
3. What data type should you use for monetary values and why?

**⚠️ Common Mistakes:**
- Using FLOAT or DOUBLE for monetary values — floating-point arithmetic causes rounding errors; always use DECIMAL for money
- Not indexing foreign key columns — in MySQL, foreign keys are NOT automatically indexed; unindexed FKs cause full table scans on JOINs
- Using VARCHAR(255) for everything — choose appropriate sizes; it affects storage and performance

**🧠 Edge Cases / Pitfalls:**
- Natural keys (like email as PK) seem convenient but cause problems: emails change, they're long (slow joins), and they expose internal data in URLs
- Storing JSON in a relational database is sometimes valid (PostgreSQL's JSONB is excellent) but shouldn't replace proper normalization for structured data
- Soft deletes (adding `deleted_at` column instead of actually deleting) are a common pattern but require careful index design — partial indexes on `WHERE deleted_at IS NULL` are essential

---

### Q46. OLTP vs OLAP 🔴

**Definition:**
- **OLTP (Online Transaction Processing)**: Handles day-to-day transactional operations — INSERT, UPDATE, DELETE with high concurrency
- **OLAP (Online Analytical Processing)**: Handles complex analytical queries on large historical datasets — aggregations, trends, reports

**Comparison:**

| Aspect | OLTP | OLAP |
|--------|------|------|
| **Purpose** | Daily transactions | Analytics & reporting |
| **Operations** | INSERT/UPDATE/DELETE | SELECT with aggregations |
| **Data Volume** | Current data (GB) | Historical data (TB/PB) |
| **Query Type** | Simple, fast | Complex, slow |
| **Normalization** | Highly normalized | Denormalized (star schema) |
| **Users** | Thousands concurrent | Dozens of analysts |
| **Examples** | Banking, e-commerce | Data warehouse, BI tools |

**Code Example:**
```sql
-- OLTP Query (simple, indexed, fast)
SELECT order_id, total_amount 
FROM orders 
WHERE customer_id = 12345 AND status = 'pending';

-- OLAP Query (complex aggregation, slow, analytical)
SELECT 
    YEAR(order_date) as year,
    MONTH(order_date) as month,
    product_category,
    SUM(amount) as total_revenue,
    COUNT(DISTINCT customer_id) as unique_customers,
    AVG(amount) as avg_order_value
FROM orders o
JOIN products p ON o.product_id = p.product_id
WHERE order_date >= '2020-01-01'
GROUP BY YEAR(order_date), MONTH(order_date), product_category
ORDER BY year, month, total_revenue DESC;
```

**Key Takeaway:**
OLTP optimizes for fast transactional writes with normalization; OLAP optimizes for complex reads with denormalization. They require separate systems.

**⚡ Interviewer Expects:**
- Clear understanding of why OLTP and OLAP workloads conflict and need separate systems
- Knowledge of HTAP (Hybrid Transactional/Analytical Processing) as a modern approach
- Understanding of how data flows from OLTP to OLAP via ETL pipelines

**🔍 Follow-up Questions:**
1. Why can't you run OLAP queries directly on your OLTP database?
2. What is HTAP and which databases support it?
3. How does columnar storage benefit OLAP workloads?

**⚠️ Common Mistakes:**
- Not knowing WHY they're separated — OLAP queries do full table scans and hold locks, which would block OLTP transactions
- Forgetting that OLAP databases use columnar storage (Redshift, BigQuery) while OLTP uses row storage — this is a fundamental architectural difference
- Not knowing the ETL pipeline that connects them: OLTP → ETL → Data Warehouse (OLAP)

**🧠 Edge Cases / Pitfalls:**
- HTAP systems (TiDB, SingleStore, SAP HANA) attempt to handle both workloads — they use separate storage engines internally (row store for OLTP, column store for OLAP)
- Read replicas are NOT a substitute for a proper OLAP system — they have the same row-oriented storage and schema as the primary
- Columnar storage compresses data much better than row storage for analytical workloads — a column of integers compresses 10-100x better than mixed-type rows

---

### Q47. Star Schema vs Snowflake Schema 🔴

**Definition:**
Both are dimensional modeling schemas used in data warehouses:
- **Star Schema**: Fact table surrounded by denormalized dimension tables (looks like a star)
- **Snowflake Schema**: Fact table with normalized dimension tables (dimensions have sub-dimensions)

**Code Example:**
```sql
-- STAR SCHEMA (denormalized dimensions)
CREATE TABLE fact_sales (
    sale_id     INT PRIMARY KEY,
    date_id     INT,
    product_id  INT,
    customer_id INT,
    amount      DECIMAL(10,2),
    quantity    INT
);

-- Denormalized dimension (all product info in one table)
CREATE TABLE dim_product (
    product_id      INT PRIMARY KEY,
    product_name    VARCHAR(100),
    category_name   VARCHAR(50),   -- Denormalized from category table
    subcategory     VARCHAR(50),   -- Denormalized
    brand_name      VARCHAR(50)    -- Denormalized from brand table
);

-- SNOWFLAKE SCHEMA (normalized dimensions)
CREATE TABLE dim_product_snowflake (
    product_id   INT PRIMARY KEY,
    product_name VARCHAR(100),
    category_id  INT  -- FK to separate category table
);

CREATE TABLE dim_category (
    category_id   INT PRIMARY KEY,
    category_name VARCHAR(50),
    subcategory   VARCHAR(50)
);
```

**Key Takeaway:**
Star schema is simpler and faster for queries (fewer JOINs); Snowflake schema saves storage and is easier to maintain but requires more JOINs.

**⚡ Interviewer Expects:**
- Understanding of when to choose star vs snowflake — star for query performance, snowflake for storage efficiency and data consistency
- Knowledge of fact tables (measures/metrics) vs dimension tables (descriptive attributes)
- Awareness that star schema is the industry standard for most data warehouses

**🔍 Follow-up Questions:**
1. What is a fact table and what is a dimension table?
2. When would you choose a snowflake schema over a star schema?
3. What is a slowly changing dimension (SCD) and how do you handle it?

**⚠️ Common Mistakes:**
- Not knowing the difference between measures (facts) and dimensions — facts are numeric metrics (sales amount, quantity), dimensions are descriptive attributes (product name, customer city)
- Thinking snowflake is always better because it's "more normalized" — in OLAP, denormalization (star schema) is preferred for query performance
- Forgetting about slowly changing dimensions — how do you handle a customer who moves to a different city? This is a critical data warehousing concept

**🧠 Edge Cases / Pitfalls:**
- **SCD Type 2** (most common): Add a new row with the new value and mark the old row as expired — preserves full history but increases table size
- Galaxy schema (fact constellation): Multiple fact tables sharing dimension tables — used when you have multiple business processes to analyze
- Modern cloud data warehouses (Snowflake, BigQuery) handle JOINs so efficiently that the star vs snowflake distinction matters less than it used to

---

### Q48. Horizontal vs Vertical Scaling 🔴

**Definition:**
- **Vertical Scaling (Scale Up)**: Add more resources (CPU, RAM, storage) to existing server
- **Horizontal Scaling (Scale Out)**: Add more servers to distribute the load

**Comparison:**

| Aspect | Vertical Scaling | Horizontal Scaling |
|--------|-----------------|-------------------|
| **Method** | Bigger machine | More machines |
| **Cost** | Exponentially expensive | Linearly expensive |
| **Limit** | Hardware ceiling | Theoretically unlimited |
| **Complexity** | Simple | Complex (distributed system) |
| **Downtime** | Usually required | No downtime |
| **ACID** | Easy to maintain | Difficult to maintain |

**Code Example:**
```sql
-- Vertical: Same database, bigger server
-- No code changes needed — just upgrade hardware

-- Horizontal: Sharding example
-- Route writes to shard based on user_id
-- Shard 1: user_id 1-1,000,000
-- Shard 2: user_id 1,000,001-2,000,000

-- Application-level routing:
-- IF user_id <= 1000000 → connect to shard1_db
-- ELSE → connect to shard2_db
```

**Key Takeaway:**
Vertical scaling is simpler but has limits; horizontal scaling is complex but theoretically unlimited. Most large-scale systems use both.

**⚡ Interviewer Expects:**
- Understanding that vertical scaling has a hard ceiling (the biggest available machine) while horizontal scaling is theoretically unlimited
- Knowledge that horizontal scaling introduces distributed systems complexity: data consistency, cross-node queries, distributed transactions
- Awareness that most real systems use a combination: scale vertically first (simpler), then horizontally when needed

**🔍 Follow-up Questions:**
1. What are the challenges of horizontal scaling for a relational database?
2. At what point would you switch from vertical to horizontal scaling?
3. How do stateless applications scale differently from stateful databases?

**⚠️ Common Mistakes:**
- Thinking horizontal scaling is always better — it introduces significant complexity; vertical scaling is often the right first step
- Not knowing that stateless application servers scale horizontally easily, but stateful databases are much harder to scale horizontally
- Forgetting that horizontal scaling requires solving data distribution, consistency, and cross-node query problems

**🧠 Edge Cases / Pitfalls:**
- The "shared nothing" architecture (each node has its own storage) is the foundation of horizontal database scaling — Cassandra, CockroachDB use this
- Read replicas are a form of horizontal scaling for reads only — writes still go to a single primary
- Connection pooling (PgBouncer, ProxySQL) is often needed before scaling — databases have connection limits that can be exhausted before hardware is the bottleneck

---

### Q49. Multi-Version Concurrency Control (MVCC) 🔴

**Definition:**
MVCC is a concurrency control method that maintains multiple versions of data simultaneously, allowing readers and writers to operate without blocking each other.

**Why it matters:**
MVCC enables non-blocking reads — readers never block writers and writers never block readers. This dramatically improves concurrency compared to lock-based approaches.

**How it works:**
```sql
-- MVCC Conceptual Example (PostgreSQL)

-- Initial state: row (id=1, balance=1000, xmin=100, xmax=null)

-- Transaction T1 (txid=200) starts:
BEGIN;
SELECT balance FROM accounts WHERE id = 1;
-- Sees version with xmin <= 200 and xmax IS NULL → reads 1000

-- Transaction T2 (txid=201) updates concurrently:
BEGIN;
UPDATE accounts SET balance = 900 WHERE id = 1;
-- Creates NEW version: (id=1, balance=900, xmin=201, xmax=null)
-- Marks OLD version: (id=1, balance=1000, xmin=100, xmax=201)
COMMIT;

-- T1 reads again (still in same transaction):
SELECT balance FROM accounts WHERE id = 1;
-- Still sees 1000! (xmin=100 <= 200, xmax=201 > 200 → old version visible)
-- T2's committed change is INVISIBLE to T1's snapshot

COMMIT; -- T1 commits

-- Now: old version (xmax=201) is no longer needed by any active transaction
-- VACUUM process will eventually clean up the old version
```

**Key Takeaway:**
MVCC enables non-blocking reads by maintaining multiple row versions. Readers see a consistent snapshot; writers create new versions. Garbage collection (VACUUM in PostgreSQL) reclaims old versions.

**⚡ Interviewer Expects:**
- Understanding that MVCC is what makes "readers don't block writers" possible — each transaction sees a consistent snapshot of the database
- Knowledge of how garbage collection works: PostgreSQL's VACUUM process removes old row versions (dead tuples) that are no longer visible to any active transaction
- Awareness of the MVCC bloat problem: if VACUUM doesn't run frequently enough, old versions accumulate and slow down queries

**🔍 Follow-up Questions:**
1. How does MVCC enable non-blocking reads?
2. What is the role of VACUUM in PostgreSQL's MVCC implementation?
3. What is "transaction ID wraparound" in PostgreSQL and why is it dangerous?

**⚠️ Common Mistakes:**
- Not knowing that MVCC stores multiple versions of the same row — each UPDATE creates a new row version, not an in-place modification
- Forgetting about the garbage collection aspect — old versions accumulate and must be cleaned up (VACUUM in PostgreSQL, undo log purge in MySQL InnoDB)
- Thinking MVCC eliminates all locking — MVCC eliminates read-write conflicts but write-write conflicts still require locks

**🧠 Edge Cases / Pitfalls:**
- **Table bloat**: In PostgreSQL, frequent UPDATEs create many dead tuples — if VACUUM doesn't run, the table grows indefinitely and queries slow down
- **Transaction ID Wraparound**: PostgreSQL uses 32-bit transaction IDs — after ~2 billion transactions, IDs wrap around, potentially making old data appear "in the future" — this is a catastrophic failure mode; `autovacuum` prevents it
- MySQL InnoDB implements MVCC differently: it uses an undo log (separate from the table) to reconstruct old versions — this avoids table bloat but adds undo log overhead
- Long-running transactions in PostgreSQL prevent VACUUM from cleaning up old versions — a transaction open for hours can cause significant table bloat

---

### Q50. Database Backup and Recovery 🔴

**Definition:**
Backup and recovery strategies ensure data can be restored after hardware failure, data corruption, accidental deletion, or disaster.

**Types of Backups:**
- **Full Backup**: Complete copy of all data
- **Incremental Backup**: Only changes since last backup (any type)
- **Differential Backup**: Only changes since last FULL backup
- **Transaction Log Backup**: Backup of transaction logs for point-in-time recovery

**Code Examples:**
```sql
-- MySQL: Full backup with mysqldump
-- mysqldump -u root -p --all-databases > full_backup.sql
-- mysqldump -u root -p mydb > mydb_backup.sql

-- MySQL: Restore from backup
-- mysql -u root -p mydb < mydb_backup.sql

-- PostgreSQL: Full backup with pg_dump
-- pg_dump -U postgres mydb > mydb_backup.sql
-- pg_dumpall -U postgres > all_databases.sql

-- PostgreSQL: Point-in-time recovery (PITR)
-- Requires WAL archiving enabled in postgresql.conf:
-- archive_mode = on
-- archive_command = 'cp %p /backup/wal/%f'

-- Restore to specific point in time:
-- recovery_target_time = '2024-01-15 14:30:00'

-- SQL Server: Backup commands
BACKUP DATABASE MyDB TO DISK = 'C:\Backups\MyDB_Full.bak';
BACKUP LOG MyDB TO DISK = 'C:\Backups\MyDB_Log.bak';

-- Restore with point-in-time
RESTORE DATABASE MyDB FROM DISK = 'C:\Backups\MyDB_Full.bak'
WITH NORECOVERY;
RESTORE LOG MyDB FROM DISK = 'C:\Backups\MyDB_Log.bak'
WITH RECOVERY, STOPAT = '2024-01-15 14:30:00';
```

**Recovery Concepts:**
- **RTO (Recovery Time Objective)**: Maximum acceptable downtime
- **RPO (Recovery Point Objective)**: Maximum acceptable data loss
- **PITR (Point-in-Time Recovery)**: Restore to any specific moment using WAL/transaction logs

**Key Takeaway:**
Backup strategy depends on RTO/RPO requirements. Full + incremental + log backups enable point-in-time recovery with minimal data loss.

**⚡ Interviewer Expects:**
- Understanding of RTO vs RPO and how they drive backup strategy decisions
- Knowledge of Write-Ahead Logging (WAL) and how it enables point-in-time recovery
- Awareness that backup is not the same as replication — replication propagates deletions, backup preserves historical state

**🔍 Follow-up Questions:**
1. What is the difference between RTO and RPO?
2. How does Write-Ahead Logging (WAL) enable point-in-time recovery?
3. Why is replication NOT a substitute for backup?

**⚠️ Common Mistakes:**
- Confusing replication with backup — if you accidentally DELETE all rows, the deletion replicates to all replicas immediately; only a backup can restore the deleted data
- Not knowing RTO and RPO — these are fundamental concepts for any database role; "how fast must we recover" (RTO) and "how much data can we lose" (RPO)
- Forgetting to test backups — a backup that has never been tested is not a backup; restoration drills are essential

**🧠 Edge Cases / Pitfalls:**
- **3-2-1 Backup Rule**: 3 copies of data, on 2 different media types, with 1 copy offsite — the industry standard for backup strategy
- Logical backups (mysqldump, pg_dump) are portable but slow to restore for large databases; physical backups (Percona XtraBackup, pg_basebackup) are faster but less portable
- Backup encryption is critical — unencrypted backups stored offsite are a security liability
- Cloud databases (RDS, Cloud SQL) handle backups automatically but you must still configure retention periods and test restoration procedures

---

## 📊 Key Comparison Tables

### SQL Commands Comparison

| Command | Category | Purpose | Rollback? | Example |
|---------|----------|---------|-----------|---------|
| **CREATE** | DDL | Create objects | No | `CREATE TABLE users` |
| **INSERT** | DML | Add data | Yes | `INSERT INTO users VALUES (1, 'Alice')` |
| **SELECT** | DQL | Query data | N/A | `SELECT * FROM users` |
| **GRANT** | DCL | Give permissions | No | `GRANT SELECT ON users TO john` |
| **COMMIT** | TCL | Save changes | N/A | `COMMIT;` |

### Normalization Forms Quick Reference

| Normal Form | Key Rule | Eliminates |
|-------------|----------|------------|
| **1NF** | Atomic values, no repeating groups | Repeating groups |
| **2NF** | 1NF + No partial dependencies | Partial dependencies |
| **3NF** | 2NF + No transitive dependencies | Transitive dependencies |
| **BCNF** | 3NF + Every determinant is a candidate key | Remaining anomalies |

### Keys Comparison

| Key Type | Unique? | NULL? | Count per Table | Purpose |
|----------|---------|-------|-----------------|---------|
| **Primary Key** | Yes | No | 1 | Unique identifier |
| **Foreign Key** | No | Yes | Multiple | Referential integrity |
| **Unique Key** | Yes | Yes (one NULL) | Multiple | Unique values |
| **Composite Key** | Yes | No | Multiple | Multi-column primary key |

---

## 🎯 Top 10 Most Asked Questions

1. **🟢 ACID Properties** - Foundation of database reliability
2. **🟢 Normalization (1NF, 2NF, 3NF)** - Most common design question
3. **🟡 Joins (INNER, LEFT, RIGHT, FULL)** - Query fundamentals
4. **🟢 Primary Key vs Foreign Key** - Relationship basics
5. **🟡 Indexes and their types** - Performance optimization
6. **🟡 Transactions and Isolation Levels** - Concurrency control
7. **🟢 DELETE vs TRUNCATE vs DROP** - Data removal operations
8. **🟡 Stored Procedures vs Triggers** - Database programming
9. **🔴 Query Optimization** - Performance tuning
10. **🟡 NoSQL vs SQL** - Modern database trends

---

## 📝 SQL Syntax Cheat Sheet

### Basic Queries
```sql
-- SELECT with conditions
SELECT column1, column2 FROM table WHERE condition ORDER BY column1 DESC;

-- JOIN
SELECT t1.col, t2.col FROM table1 t1 
JOIN table2 t2 ON t1.id = t2.foreign_id;

-- GROUP BY with HAVING
SELECT department, COUNT(*) as count FROM employees 
GROUP BY department HAVING count > 5;

-- Subquery
SELECT * FROM employees WHERE salary > (SELECT AVG(salary) FROM employees);
```

### Advanced Operations
```sql
-- Window Functions
SELECT name, salary, 
       RANK() OVER (PARTITION BY department ORDER BY salary DESC) as rank
FROM employees;

-- CTE (Common Table Expression)
WITH high_earners AS (
    SELECT * FROM employees WHERE salary > 100000
)
SELECT * FROM high_earners WHERE department = 'IT';

-- CASE Statement
SELECT name, 
       CASE 
           WHEN salary < 50000 THEN 'Low'
           WHEN salary < 100000 THEN 'Medium'
           ELSE 'High'
       END as salary_grade
FROM employees;
```

---

## 💡 Interview Tips

### Study Strategy
1. **Week 1**: Basic SQL (Q1-Q15) + Practice queries
2. **Week 2**: Joins, Subqueries, Normalization (Q16-Q25)
3. **Week 3**: Indexes, Transactions, Advanced topics (Q26-Q40)
4. **Week 4**: Optimization, NoSQL, System design (Q41-Q50)

### Common Mistakes to Avoid
❌ Not understanding the difference between WHERE and HAVING
❌ Forgetting to use FOREIGN KEY constraints
❌ Using SELECT * in production code
❌ Not considering NULL values in comparisons
❌ Ignoring query performance and indexing

### Interview Success Tips
✅ Always explain your thought process
✅ Draw ER diagrams when discussing design
✅ Mention trade-offs (normalization vs performance)
✅ Give real-world examples
✅ Know SQL syntax differences between MySQL, PostgreSQL, SQL Server

---

[⬆️ Back to Table of Contents](#-table-of-contents)

**Good luck with your DBMS interviews! 🚀**
