# Python SaaS Boilerplate (Backend)

This is a robust backend boilerplate built with Python and FastAPI, designed for building scalable SaaS applications. It includes database integration, authentication, and Docker support.

## 🚀 Tech Stack

- **Framework:** [FastAPI](https://fastapi.tiangolo.com/)
- **Language:** Python 3.10+
- **Database ORM:** [SQLAlchemy](https://www.sqlalchemy.org/) (Async)
- **Database:** PostgreSQL (via `psycopg2-binary`)
- **Validation:** [Pydantic](https://docs.pydantic.dev/)
- **Migrations:** [Alembic](https://alembic.sqlalchemy.org/)
- **Authentication:** JWT (via `python-jose`) & Hashing (`passlib` + `bcrypt`)
- **Server:** [Uvicorn](https://www.uvicorn.org/)

## 🛠️ Getting Started

### Prerequisites

- Python 3.10+
- Docker & Docker Compose (optional, for database)

### Installation

1. Navigate to the project directory:
   ```bash
   cd python
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Create a `.env` file based on your configuration needs (e.g., `DATABASE_URL`, `SECRET_KEY`).

### Running the Application

1. **Start the Database (if using Docker):**
   ```bash
   docker-compose up -d
   ```

2. **Run Migrations:**
   ```bash
   alembic upgrade head
   ```

3. **Start the Server:**
   ```bash
   uvicorn main:app --reload
   ```

   The API will be available at [http://localhost:8000](http://localhost:8000).
   Interactive API docs (Swagger UI) are at [http://localhost:8000/docs](http://localhost:8000/docs).

## 📂 Project Structure

- `app/`: Main application code.
- `main.py`: Entry point for the application.
- `alembic/`: Database migration scripts.
- `docker-compose.yml`: Docker configuration for services.

## 🧪 Testing

(Add instructions for running tests if applicable, e.g., `pytest`)
