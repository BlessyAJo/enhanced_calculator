import pytest
import datetime
from app.calculator_memento import CalculatorMemento
from app.calculation import Calculation

# Dummy Calculation class for testing
class DummyCalculation:
    def __init__(self, a, b, result):
        self.a = a
        self.b = b
        self.result = result

    def to_dict(self):
        return {"a": self.a, "b": self.b, "result": self.result}

    @classmethod
    def from_dict(cls, data):
        return cls(data["a"], data["b"], data["result"])


@pytest.fixture
def sample_memento(monkeypatch):
    # Patch Calculation to use DummyCalculation for tests
    monkeypatch.setattr("app.calculator_memento.Calculation", DummyCalculation)

    calc1 = DummyCalculation(2, 3, 5)
    calc2 = DummyCalculation(4, 5, 9)
    return CalculatorMemento(history=[calc1, calc2], timestamp=datetime.datetime(2026, 2, 23, 12, 0, 0))


def test_to_dict(sample_memento):
    data = sample_memento.to_dict()
    
    assert isinstance(data, dict)
    assert "history" in data
    assert "timestamp" in data
    assert data["timestamp"] == sample_memento.timestamp.isoformat()
    
    # Check that history is serialized correctly
    assert data["history"] == [calc.to_dict() for calc in sample_memento.history]


def test_from_dict(sample_memento):
    data = sample_memento.to_dict()
    new_memento = CalculatorMemento.from_dict(data)

    # Check timestamp
    assert new_memento.timestamp == sample_memento.timestamp
    # Check history length
    assert len(new_memento.history) == len(sample_memento.history)
    
    # Check that each Calculation object is reconstructed correctly
    for orig, new in zip(sample_memento.history, new_memento.history):
        assert orig.a == new.a
        assert orig.b == new.b
        assert orig.result == new.result