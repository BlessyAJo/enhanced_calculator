from dataclasses import dataclass, field
import datetime
from decimal import Decimal, InvalidOperation
import logging
from typing import Any, Dict

from app.exceptions import OperationError


@dataclass
class Calculation:
    operation: str
    operand1:Decimal
    operand2:Decimal
    result:Decimal = field(init=False)
    timestamp:datetime.datetime = field(default_factory=datetime.datetime.now)

    def __post_init__(self):
        self.result = self.calculate()

    def calculate(self) -> Decimal:
        operations={
            "Addition": lambda x, y: x + y,
            "Subtraction": lambda x, y: x - y,
            "Multiplication": lambda x, y: x * y,
            "Division": lambda x, y: x / y if y != 0 else self._raise_div_zero(),
            "Power": lambda x, y: Decimal(pow(float(x), float(y))) if y >= 0 else self._raise_neg_power(),
            "Root": lambda x, y: (Decimal(pow(float(x), 1/float(y))) if x >=0 and y != 0 else self._raise_invalid_root(x,y))
        }
        op =operations.get(self.operation)
        if not op:
            raise OperationError(f"Unsupported operation: {self.operation}")
        
        try:
            return op(self.operand1, self.operand2)
        except (InvalidOperation, ValueError, ArithmeticError) as e:
            raise OperationError(f"Error during calculation: {str()}") #pragma: no cover
        
    @staticmethod
    def _raise_div_zero(): #pragma: no cover
        raise OperationError("Division by zero is not allowed.")
    @staticmethod
    def _raise_neg_power(): #pragma: no cover
        raise OperationError("Negative exponent is not allowed.")
    @staticmethod
    def _raise_invalid_root(x: Decimal ,y: Decimal): #pragma: no cover
        if y == 0:
            raise OperationError("Root degree cannot be zero.")
        if x < 0:
            raise OperationError("Cannot calculate root of a negative number.")
        raise OperationError("Invalid root operation.")
    
    def to_dict(self) -> Dict[str, Any]:
        # Convert the Calculation instance to a dictionary for serialization
        return {
            "operation": self.operation,
            "operand1": str(self.operand1),
            "operand2": str(self.operand2),
            "result": str(self.result),
            "timestamp": self.timestamp.isoformat()
        }
    @staticmethod
    def from_dict(data: Dict[str, Any]) -> 'Calculation':

        try:
            # Create a Calculation instance from a dictionary 
            calc = Calculation(
                operation=data["operation"],
                operand1=Decimal(data["operand1"]),
                operand2=Decimal(data["operand2"])
            )

            calc.timestamp = datetime.datetime.fromisoformat(data["timestamp"])

            saved_result = Decimal(data["result"])
            if calc.result != saved_result:
                logging.warning(f"Calculated result {calc.result} does not match saved result {saved_result}. Using calculated result.") #pragma: no cover
            return calc
        except (KeyError, InvalidOperation, ValueError) as e:
            raise OperationError(f"Invalid calculation data: {str(e)}")
        
    def __str__(self) -> str:
        return f"{self.operation}: {self.operand1} and {self.operand2} = {self.result}"
    
    def __repr__(self) -> str:
        return (
            f"Calculation(operation='{self.operation}', operand1={self.operand1}, "
            f"operand2={self.operand2}, result={self.result}, "
            f"timestamp='{self.timestamp.isoformat()}')"
        )
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Calculation):
            return NotImplemented
        return (
            self.operation == other.operation and
            self.operand1 == other.operand1 and
            self.operand2 == other.operand2 and
            self.result == other.result
        )
    
    def format_result(self, precision: int = 10) -> str:
        """Format the result with specified decimal places."""
        try:
            return str(self.result.normalize().quantize(
                Decimal('0.'+ '0' * precision)). normalize())
        except InvalidOperation: #pragma: no cover
            return str(self.result)

