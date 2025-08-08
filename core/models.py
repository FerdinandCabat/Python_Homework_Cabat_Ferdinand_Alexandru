from pydantic import BaseModel
from typing import Optional


class MathRequest(BaseModel):
    operation: str
    value: Optional[int] = None
    base: Optional[float] = None
    exponent: Optional[int] = None
