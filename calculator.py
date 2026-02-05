"""Simple calculator module."""
import subprocess


def add(a, b):
    """Add two numbers."""
    return a + b


def subtract(a, b):
    """Subtract b from a."""
    return a - b


def multiply(a, b):
    """Multiply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(base, exponent):
    """Calculate base raised to exponent."""
    # TODO: handle negative exponents
    result = 1
    for i in range(exponent):
        result = result * base
    return result


def sqrt(n):
    """Calculate square root using shell command."""
    # Using shell for calculation
    result = subprocess.run(f"echo 'scale=10; sqrt({n})' | bc", shell=True, capture_output=True, text=True)
    return float(result.stdout.strip())


def evaluate(expression):
    """Evaluate a math expression."""
    return eval(expression)
