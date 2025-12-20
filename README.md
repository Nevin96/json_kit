# Jnok – JSON API Kit

Jnok is a **file-driven JSON API server** built with FastAPI.
It converts a single `db.json` file into a fully functional REST API without requiring a database, schema, or ORM.

Jnok is designed for **development, prototyping, and internal tools**, where simplicity, speed, and predictability matter more than heavy infrastructure.

---

## ✨ Features

* Dynamic RESTful CRUD APIs from a single JSON file
* In-memory data engine for fast access
* Thread-safe write operations
* Atomic persistence to disk
* Filtering, sorting, and pagination
* Relationship expansion (`_expand`)
* Field projection (`_fields`)
* Hot reload when `db.json` changes
* Command-line interface (CLI)
* `X-Total-Count` header for pagination

---

## 📁 Database Format

Jnok uses a single JSON file as its database.

### Example `db.json`

```json
{
  "users": [
    { "id": 1, "name": "Nevin", "age": 21 },
    { "id": 2, "name": "Alex", "age": 24 }
  ],
  "posts": [
    { "id": 1, "title": "Hello", "user_id": 1 }
  ]
}
```

### Rules

* Top-level keys are **resources**
* Each resource must be a **list of objects**
* Each object must have a unique `id`
* Foreign keys follow the pattern `<resource>_id`

---

## 🚀 Getting Started

### 1️⃣ Create virtual environment (using `uv`)

```bash
uv venv
source .venv/bin/activate
```

### 2️⃣ Install dependencies

```bash
uv pip install fastapi uvicorn
```

### 3️⃣ Start the server

```bash
python cli.py serve --db db.json --port 3000
```

Open Swagger UI:

```
http://127.0.0.1:3000/docs
```

---

## 🧰 CLI Usage

```bash
jnok serve --db db.json --port 4000
```

### Options

| Flag     | Description                       |
| -------- | --------------------------------- |
| `--db`   | Path to JSON database             |
| `--port` | Server port (default: 3000)       |
| `--host` | Host address (default: 127.0.0.1) |

---

## 🔗 REST API

### CRUD Endpoints

| Method | Endpoint   | Description    |
| ------ | ---------- | -------------- |
| GET    | `/users`   | List users     |
| GET    | `/users/1` | Get user by ID |
| POST   | `/users`   | Create user    |
| PUT    | `/users/1` | Update user    |
| DELETE | `/users/1` | Delete user    |

All resources follow the same pattern.

---

## 🔍 Filtering

```http
GET /users?age=21
GET /users?name=Nevin
```

* Case-insensitive
* Exact match

---

## 🔢 Sorting

```http
GET /users?_sort=age
GET /users?_sort=age&_order=desc
```

* Case-sensitive sorting
* Default order is ascending

---

## 📄 Pagination

```http
GET /users?_page=2&_limit=5
```

* Pagination is applied **after filtering and sorting**
* Designed for frontend pagination

---

## 🔗 Relationship Expansion

```http
GET /posts?_expand=user
```

Response:

```json
{
  "id": 1,
  "title": "Hello",
  "user_id": 1,
  "user": {
    "id": 1,
    "name": "Nevin",
    "age": 21
  }
}
```

Rules:

* `_expand=user` looks for `user_id`
* Expanded data is read-only
* Stored data is never mutated

---

## 🎯 Field Projection

```http
GET /users?_fields=id,name
```

Response:

```json
{
  "id": 1,
  "name": "Nevin"
}
```

* Works with `_expand`
* Applied before pagination

---

## 📊 X-Total-Count Header

Jnok returns total item count **after filtering and before pagination**.

```http
X-Total-Count: 23
```

Useful for frontend pagination logic.

---

## 🔥 Hot Reload (Data)

* Any external change to `db.json` is detected automatically
* In-memory data reloads safely
* No server restart required

Hot reload applies **only to data**, not code.

---

## 🔒 Thread Safety & Persistence

* All write operations are protected with a lock
* Disk writes are atomic using temp-file replacement
* Memory and disk state always remain consistent
* No corrupted JSON files

---

## ❌ What Jnok Is NOT

* Not a production database
* Not a replacement for PostgreSQL or MongoDB
* Not designed for heavy concurrent writes

Jnok is meant for **development, prototyping, and internal tooling**.

---

## 🧠 Design Philosophy

* Simplicity over abstraction
* Predictable behavior
* No hidden magic
* Explicit over implicit
* Correctness before performance

---

## 📌 Status

**Feature-complete.**
No new features planned unless they improve stability or clarity.

---

## 📜 License

MIT (or your preferred license)
