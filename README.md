Maderera ERP - API Engine
A robust backend service for industrial woodworking inventory and quotation management. Built with FastAPI and PostgreSQL.

Technical Features
Authentication: OAuth2 implementation with JWT tokens and Bcrypt password hashing.

Database Management: Relational persistence via SQLAlchemy; schema migrations managed with Alembic.

Project Module: UUID-based code generation (COT-XXXXX) and ownership-based access control (403 Forbidden).

Inventory Module: Resource pagination for memory optimization and dynamic filtering.

Data Integrity: SET NULL foreign key constraints to preserve inventory history upon user deletion.

Prerequisites
Python 3.10+

PostgreSQL instance running.

Quick Start

Clone and Setup:
git clone <repo-url>
python -m venv venv
source venv/bin/activate  # venv\Scripts\activate on Windows

Install Dependencies:
pip install -r requirements.txt
Environment Variables:
Create a .env file containing DB credentials, SECRET_KEY, and ALGORITHM.

Database Deployment

To build the table structure and relationships:
alembic upgrade head

Execution
uvicorn app.main:app --reload

Interactive documentation is available at /docs.
