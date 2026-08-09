# Maderera ERP — API Engine

A robust backend service for industrial woodworking inventory and quotation management, built with **FastAPI** and **PostgreSQL**.

---

## ⚙️ Technical Features

| Feature | Description |
|---|---|
| **Authentication** | OAuth2 with JWT tokens and Bcrypt password hashing |
| **Database Management** | Relational persistence via SQLAlchemy; migrations with Alembic |
| **Project Module** | UUID-based code generation (`COT-XXXXX`) and ownership-based access control (`403 Forbidden`) |
| **Inventory Module** | Resource pagination for memory optimization and dynamic filtering |
| **Data Integrity** | `SET NULL` foreign key constraints to preserve inventory history upon user deletion |

---

## 📋 Prerequisites

- Python 3.10+
- PostgreSQL instance running

---

## 🚀 Quick Start

**1. Clone and setup**
```bash
git clone <your-repo-url>
cd maderera-erp-api
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Configure environment variables**

Create a `.env` file in the root directory:
```env
DB_CREDENTIALS=your_postgres_uri
SECRET_KEY=your_secret_key
ALGORITHM=HS256
```

---

## 🗄️ Database Setup

```bash
alembic upgrade head
```

---

## ▶️ Run the server

```bash
uvicorn app.main:app --reload
```

API documentation available at **`/docs`** (Swagger UI).
