from typing import Any, Type, Optional, List, Callable
from datetime import date
from decimal import Decimal


class Laptop:
    def __init__(
            self,
            brand: str,
            model: str,
            year: date.year,
            ram: int, 
            webcam: Optional[bool] = True
            ):
        self.brand = brand
        self.model = model
        self.year = year
        self.ram = ram
        self.webcam = webcam

