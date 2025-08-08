from fastapi import FastAPI, Query
from pydantic import BaseModel

from core.db import init_db, log_request, get_all_requests
from core.logic import factorial, fibonacci, power

app = FastAPI(title="Math API")
init_db()


class MathResponse(BaseModel):
    result: float
    operation: str
    input: str


@app.get("/", tags=["Root"])
def root():
    """
    Endpoint principal. Întoarce un mesaj de întâmpinare și lista de rute disponibile.
    """
    return {
        "message": "Bine ai venit la Math API!",
        "docs": "/docs",
        "routes": {
            "factorial": "/factorial?n=",
            "fibonacci": "/fibonacci?n=",
            "power": "/pow?base=&exp=",
            "history": "/history"
        }
    }


@app.get("/factorial", response_model=MathResponse, tags=["Math"])
def factorial_api(n: int = Query(..., ge=0)):
    result = factorial(n)
    log_request("fact", str(n), str(result))
    return MathResponse(result=result, operation="fact", input=str(n))


@app.get("/fibonacci", response_model=MathResponse, tags=["Math"])
def fibonacci_api(n: int = Query(..., ge=0)):
    result = fibonacci(n)
    log_request("fib", str(n), str(result))
    return MathResponse(result=result, operation="fib", input=str(n))


@app.get("/pow", response_model=MathResponse, tags=["Math"])
def pow_api(base: float, exp: int):
    result = power(base, exp)
    log_request("pow", f"{base},{exp}", str(result))
    return MathResponse(result=result, operation="pow", input=f"{base},{exp}")


class HistoryRecord(BaseModel):
    id: int
    operation: str
    input: str
    result: str
    timestamp: str


@app.get("/history", response_model=list[HistoryRecord], tags=["History"])
def history_api():
    rows = get_all_requests()
    return [
        HistoryRecord(
            id=row[0],
            operation=row[1],
            input=row[2],
            result=row[3],
            timestamp=row[4],
        )
        for row in rows
    ]
