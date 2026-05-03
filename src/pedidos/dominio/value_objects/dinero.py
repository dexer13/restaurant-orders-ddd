from __future__ import annotations

class Dinero:
    def __init__(self, cantidad: float):
        from decimal import Decimal, ROUND_HALF_UP
        self._cantidad = Decimal(str(cantidad)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    
    @property
    def cantidad(self) -> float:
        return float(self._cantidad)
    
    def __add__(self, otro: Dinero) -> Dinero:
        return Dinero(float(self._cantidad + otro._cantidad))
    
    def __mul__(self, factor: int) -> Dinero:
        return Dinero(float(self._cantidad * factor))
    
    def __eq__(self, otro: object) -> bool:
        if not isinstance(otro, Dinero):
            return False
        return self._cantidad == otro._cantidad
    
    def __str__(self) -> str:
        return f"${self.cantidad:.2f}"
    
    def __repr__(self) -> str:
        return self.__str__()