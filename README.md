# Flask Notes App

A simple Flask web application for managing personal notes with user authentication.

## Features
- User registration and login
- Secure password hashing
- Add, view, and delete notes
- SQLite database (default, can be changed)
- Responsive UI with Bootstrap
- Session management with Flask-Login

## Setup & Installation

1. Make sure you have Python 3.8+ installed.
2. Clone the repository:
   ```bash
   git clone <repo-url>
   cd Flask_Notes_Login_Logout
   ```
3. (Recommended) Create and activate a virtual environment:
   - **macOS / Linux**
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```
   - **Windows (PowerShell)**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
4. Install dependencies (includes `pytest` for running tests):
   ```bash
   pip install -r requirements.txt
   ```

## Project Structure

```text
Flask_Notes_Login_Logout/
├─ main.py              # Application entrypoint
├─ website/             # Application package
│  ├─ __init__.py       # App factory, DB, login manager
│  ├─ models.py         # User and Note models
│  ├─ views.py          # Note views (home, delete-note)
│  └─ auth.py           # Authentication routes (login, logout, sign-up)
├─ tests/               # Pytest test suite
│  ├─ test_auth.py
│  ├─ test_views.py
│  ├─ test_models.py
│  └─ conftest.py
└─ requirements.txt     # Python dependencies
```

## Environment Variables

Set these for production security and custom database:

- `SECRET_KEY`: Secret string for session security (required for production)
- `DATABASE_URI`: SQLAlchemy database URI (optional, defaults to SQLite)

Example (Linux/macOS):
```bash
export SECRET_KEY="your-very-secure-secret-key"
export DATABASE_URI="sqlite:///database.db"
```

## Running The App

```bash
python3 main.py
```

## Viewing The App

Open your browser and go to: [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Testing

Run all tests to verify authentication and CRUD operations:
```bash
pytest
```

## Troubleshooting

- If you see deprecation warnings, update dependencies or Python version as needed.
- If you get `ModuleNotFoundError`, ensure you installed all requirements and activated your virtual environment.
- For production, use a proper WSGI server (e.g., Gunicorn) and set a strong `SECRET_KEY`.


