# Math Microservice Project

## Overview

This project implements a modular Python microservice that exposes mathematical operations via multiple interfaces:

- Command-line interface (CLI) using `click`
- RESTful API using `FastAPI`
- Graphical User Interface (GUI) using `tkinter`
- Optional input-based menu interface (`input()`)

The system supports three mathematical operations:
- Factorial
- Fibonacci
- Power

All operations are logged to a local SQLite database.

---

## Technologies Used

- Python 3.11
- SQLite (via `sqlite3` module)
- FastAPI (REST API)
- Click (command-line interface)
- Pydantic (data validation and serialization)
- Tkinter (GUI)
- Uvicorn (ASGI server for FastAPI)

---

## Project Structure

```
project_root/
│
├── core/
│   ├── db.py           # SQLite database functions
│   ├── logic.py        # Mathematical operation implementations
│   ├── models.py       # Pydantic models
│   └── __init__.py     # Makes 'core' a module
│
├── cli.py              # Click-based CLI commands
├── gui.py              # Graphical interface using tkinter
├── api.py              # FastAPI service with documented endpoints
├── run.py              # Menu-based interface via input()
├── main.py             # Master runner with menu to choose interface
├── requests.db         # SQLite database (auto-created)
└── requirements.txt    # Python dependencies
```

---

## How to Run

### CLI (Click interface)

```bash
python cli.py fact 5
python cli.py fib 10
python cli.py pow 2 8
python cli.py history
```

### GUI

```bash
python gui.py
```

### REST API

```bash
uvicorn api:app --reload
```

Then open `http://127.0.0.1:8000/docs` in your browser to access the Swagger UI.

### Menu Interface

```bash
python run.py
```

### Combined launcher

```bash
python main.py
```

---

## Database

All operations are saved to a SQLite database named `requests.db`, stored in the root directory. This includes:

- Operation name
- Input values
- Result
- Timestamp

Table: `math_requests`

---

## Notes

- The project uses `Pydantic` for request/response modeling and validation.
- Logic is separated from interfaces for clarity and testability.
- GUI and API interfaces both use the same underlying functions and DB.

---

## Requirements

Install required packages using:

```bash
pip install -r requirements.txt
```

---

## Evaluation

This project meets the main assignment criteria:
- Implements math operations with modular logic
- Offers CLI and RESTful API
- Persists results in SQLite
- Uses Click and Pydantic
- Is easy to test and run locally without Docker
