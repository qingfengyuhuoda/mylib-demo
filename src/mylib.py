def add(x, y):
    """Return the sum of x and y."""
    return x + y


def subtract(x, y):
    """Return the difference x - y."""
    return x - y


def divide(x, y):
    """Return x divided by y, guarding against division by zero."""
    if y == 0:
        raise ValueError("cannot divide by zero")
    return x / y
