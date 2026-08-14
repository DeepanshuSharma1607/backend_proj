# FastAPI Backend Project

A production-oriented backend API built with **FastAPI**, **SQLModel**, **PostgreSQL**, and **Alembic**. The project follows a modular structure to separate authentication, database logic, and book-related functionality.

## 🚀 Features

- FastAPI-based REST API
- Modular application architecture
- PostgreSQL database
- Async database access using `asyncpg`
- SQLModel for database models and validation
- SQLAlchemy integration
- Alembic database migrations
- Pydantic-based request/response validation
- Environment-based configuration
- Authentication module
- Books management module
- Automatic API documentation with Swagger UI and ReDoc

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API framework |
| SQLModel | Database models and ORM |
| SQLAlchemy | Database abstraction |
| PostgreSQL | Relational database |
| asyncpg | Asynchronous PostgreSQL driver |
| Alembic | Database migrations |
| Pydantic | Data validation and schemas |
| Uvicorn | ASGI server |
| python-dotenv | Environment configuration |

## 📁 Project Structure

```text
backend_proj/
│
├── migrations/
│   ├── versions/
│   ├── env.py
│   ├── script.py.mako
│   └── README
│
├── src/
│   ├── auth/
│   ├── books/
│   ├── db/
│   ├── __init__.py
│   └── config.py
│
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

The `src` directory currently contains separate modules for authentication, books, database functionality, and application configuration.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/DeepanshuSharma1607/backend_proj.git
cd backend_proj
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The project dependencies include FastAPI, Uvicorn, SQLModel, SQLAlchemy, asyncpg, Alembic, Pydantic, and related packages.

## 🔐 Environment Variables

Create a `.env` file in the project root.

Example:

```env
DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/database_name
```

Do **not** commit `.env` or database credentials to GitHub.

## 🗄️ Database & Migrations

This project uses **Alembic** to manage database schema changes.

The migration configuration is located in:

```text
alembic.ini
migrations/
```

The repository already contains the Alembic migration environment and `versions` directory.

### Apply migrations

```bash
alembic upgrade head
```

### Create a new migration

```bash
alembic revision --autogenerate -m "describe your change"
```

### Roll back the latest migration

```bash
alembic downgrade -1
```

## ▶️ Running the Application

Start the FastAPI application with Uvicorn:

```bash
uvicorn src.main:app --reload
```

If your application entry point is located elsewhere, adjust the module path accordingly.

The development server will normally be available at:

```text
http://127.0.0.1:8000
```

## 📚 API Documentation

Once the application is running, FastAPI automatically provides interactive documentation.

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

## 🏗️ Architecture

The project uses a modular backend architecture:

```text
                Client
                  │
                  ▼
             FastAPI API
                  │
        ┌─────────┴─────────┐
        │                   │
     Auth Module       Books Module
        │                   │
        └─────────┬─────────┘
                  ▼
             DB Layer
                  │
                  ▼
          SQLModel / SQLAlchemy
                  │
                  ▼
             PostgreSQL
                  ▲
                  │
              Alembic
            Migrations
```

This separation makes the application easier to maintain and allows individual modules to grow independently.

## 🧪 Development Workflow

Typical development workflow:

```bash
# Activate environment
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Start development server
uvicorn src.main:app --reload
```

When modifying database models:

```bash
alembic revision --autogenerate -m "update database schema"
alembic upgrade head
```

## 🔒 Security

For local development:

- Store secrets in `.env`
- Never commit API keys or database passwords
- Keep `.env` in `.gitignore`
- Use environment variables for deployment configuration
- Use secure credentials for production databases

## 📌 Project Status

This project is currently under development and serves as a backend engineering project for building and understanding a scalable FastAPI application with PostgreSQL and database migrations.

## 👨‍💻 Author

**Deepanshu Sharma**

GitHub:  
https://github.com/DeepanshuSharma1607

## 📄 License

This project is intended for educational and development purposes.