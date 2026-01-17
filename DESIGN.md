# Mini-RDBMS Design Document

## Overview

This project implements a **lightweight in-memory relational database (RDBMS)** with a **web interface** and **interactive REPL**.  
It demonstrates **CRUD operations**, **primary key enforcement**, **inline editing**, and **JOIN functionality** in a professional, Oracle-style table interface.

---

## Components

### 1. rdbms.py – Core Database Engine

- Supports SQL-like commands:
  - `CREATE TABLE` – define tables
  - `INSERT INTO` – add rows
  - `SELECT * FROM` – fetch rows, including **INNER JOIN**
  - `UPDATE ... WHERE ...` – modify rows
  - `DELETE FROM ... WHERE ...` – remove rows
- Data stored in Python **dictionaries and lists** (in-memory)
- Enforces **primary key uniqueness**

### 2. web_demo.py – Flask Web App

- Routes:
  - `/` → display users table
  - `/add` → add user
  - `/update` → update user (ID & Name)
  - `/delete` → remove user
  - `/join` → view **users JOIN orders**

### 3. templates/index.html

- Displays **users table** with inline editable cells
- Hover actions reveal **Update** and **Delete** buttons
- Form to **add new users**

### 4. templates/join.html

- Displays **users + orders** combined table using JOIN
- Example query:

```sql
SELECT * FROM users JOIN orders ON users.id=orders.user_id;
```
