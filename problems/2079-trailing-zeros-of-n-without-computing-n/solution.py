def factorial_trailing_zeros(n):
    """Return the number of trailing zeros of n! in base 10."""
    zeros = 0
    while n >= 5:
        n //= 5
        zeros += n
    return zeros
