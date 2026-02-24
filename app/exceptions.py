class CalculatorError(Exception):
    """Base class for exceptions in the calculator application."""
    pass

class ValidationError(CalculatorError):
    """Exception raised for validation errors in user input."""
    pass

class OperationError(CalculatorError):
    """Exception raised for errors during mathematical operations."""
    pass

class ConfigurationError(CalculatorError):
    """Exception raised for errors in configuration settings."""
    pass