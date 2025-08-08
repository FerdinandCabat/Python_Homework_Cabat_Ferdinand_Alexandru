# 🧮 MathProjectClean – Python Microservice

Acest proiect oferă o aplicație modulară în Python care permite efectuarea de operații matematice precum:

- calculul factorialului
- calculul unui termen Fibonacci
- calculul unei puteri (`base^exp`)

Proiectul este construit sub forma unui **microserviciu**, expune un **API REST** cu FastAPI, include interfață CLI, interfață grafică simplă, salvare în bază de date locală SQLite și validare a datelor cu Pydantic.

---

## 🚀 Funcționalități

- ✅ Interfață CLI cu `click`
- ✅ Meniu text cu `input()` (`run.py`)
- ✅ Interfață grafică cu `tkinter` (`gui.py`)
- ✅ API REST cu FastAPI (`api.py`)
- ✅ Salvare automată în SQLite (`requests.db`)
- ✅ Validare cu `Pydantic`
- ✅ Verificare stil cu `flake8`

---

## 📁 Structura proiectului

```
MathProjectClean/
├── cli.py             # CLI cu click
├── run.py             # Interfață tip meniu (input)
├── gui.py             # Interfață grafică simplă
├── api.py             # API REST cu FastAPI
├── core/
│   ├── logic.py       # Funcții matematice (business logic)
│   ├── db.py          # Interacțiune cu SQLite
│   ├── models.py      # Schemas Pydantic
│   └── __init__.py
├── requests.db        # Baza de date locală (creată automat)
├── requirements.txt
└── README.md
```

---

## 🧱 Arhitectura microserviciu

Proiectul respectă principiile de organizare ale unui microserviciu:

- **Separare clară a responsabilităților**:
  - logică matematică (`core/logic.py`)
  - persistență (`core/db.py`)
  - validare (`core/models.py`)
  - interfețe: `cli.py`, `run.py`, `gui.py`, `api.py`
- **Extensibilitate**: pot fi adăugate ușor operații noi
- **API REST** expus cu FastAPI (`GET` endpoints)
- **Persistență locală** în `SQLite` fără setup suplimentar

---

## ▶️ Cum se rulează

### 1. Activează mediul virtual:

```bash
cd MathProjectClean
.\.venv\Scripts\activate.bat       # CMD
# sau
.\.venv\Scripts\Activate.ps1       # PowerShell
```

### 2. Instalează dependențele:

```bash
pip install -r requirements.txt
```

---

## 🧪 Modalități de testare

### ✅ Varianta CLI cu `click`:

```bash
python cli.py fact 5
python cli.py fib 8
python cli.py pow 2 3
python cli.py history
```

---

### ✅ Varianta `run.py` (meniu interactiv cu input):

```bash
python run.py
```

---

### ✅ Varianta grafică cu `tkinter`:

```bash
python gui.py
```

---

### ✅ Varianta API REST cu FastAPI:

```bash
uvicorn api:app --reload
```

→ Accesează:
```
http://127.0.0.1:8000/docs
```

---

## 📦 Exemple de API:

| Endpoint                        | Funcție             |
|---------------------------------|----------------------|
| `/factorial?n=5`               | Returnează `5!`       |
| `/fibonacci?n=10`              | Al 10-lea număr fib   |
| `/pow?base=2&exp=3`            | Calculează `2^3 = 8`  |
| `/history`                     | Returnează apelurile |

---

## 📑 Exemplu de răspuns JSON:

```json
{
  "result": 120,
  "operation": "fact",
  "input": "5"
}
```

---

## 🧼 Verificare PEP8

Codul a fost verificat cu `flake8`:

```bash
flake8 cli.py core/
```

---



---

## 👤 Autor

- **Nume**: Ferdinand-Alexandru Cabat
- **Tema**: Proiect Python 

