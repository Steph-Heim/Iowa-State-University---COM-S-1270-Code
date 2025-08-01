# test_myMath.py
import pytest
from myMath import (
    add, subtract, multiply, divide, power, factorial,
    is_prime, sum_of_digits, gcd, fib, lcm, square_root,
    abs_diff, log, mod, mean, median, mode,
    celsius_to_fahrenheit, fahrenheit_to_celsius, inverse,
    triangular_number
)

# --- Arithmetic Operations ---

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (-1, -1, -2),
    (0, 0, 0),
    (5, -3, 2),
    (-10, 7, -3),
])
def test_add(a, b, expected):
    assert add(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, -1),
    (-1, -1, 0),
    (0, 0, 0),
    (5, 3, 2),
    (-10, 7, -17),
])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 2),
    (-1, -1, 1),
    (0, 0, 0),
    (5, -3, -15),
    (0, 100, 0),
])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [
    (6, 2, 3),
    (-6, 2, -3),
    (0, 1, 0),
    (5, 2, 2.5), # Test float division
    (-10, -5, 2),
])
def test_divide(a, b, expected):
    assert divide(a, b) == expected

def test_divide_by_zero_raises_error():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(0, 0)

# --- Power, Factorial, Prime ---

@pytest.mark.parametrize("base, exp, expected", [
    (1, 2, 1),
    (2, 2, 4),
    (0, 0, 1),  # Common definition in programming
    (2, 3, 8),
    (5, 0, 1),
    (2, -1, 0.5), # Test negative exponent
    (4, 0.5, 2),  # Test fractional exponent
])
def test_power(base, exp, expected):
    assert power(base, exp) == expected

@pytest.mark.parametrize("n, expected", [
    (0, 1),
    (1, 1),
    (5, 120),
    (6, 720), # (6*5*4*3*2*1)
])
def test_factorial(n, expected):
    assert factorial(n) == expected

def test_factorial_negative_raises_error():
    with pytest.raises(ValueError, match="Factorial is defined for non-negative integers only"):
        factorial(-1)
    with pytest.raises(ValueError): # More general catch
        factorial(1.5)

@pytest.mark.parametrize("n, expected", [
    (1, False), # 1 is not prime
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (7, True),
    (9, False),
    (11, True),
    (13, True),
    (17, True),
    (0, False), # Edge case
    (-5, False), # Edge case
])
def test_is_prime(n, expected):
    assert is_prime(n) == expected

# --- Number Properties ---

@pytest.mark.parametrize("n, expected", [
    (12, 3),
    (2, 2),
    (0, 0),
    (12345, 15),
    (-78, 15), # Should work with absolute value
])
def test_sum_of_digits(n, expected):
    assert sum_of_digits(n) == expected

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 1),
    (6, 8, 2),  # Corrected GCD for (6,8)
    (6, 9, 3),
    (10, 15, 5),
    (0, 5, 5),  # GCD(0, n) = n
    (0, 0, 0),  # GCD(0,0) is typically 0 by convention for algorithm
])
def test_gcd(a, b, expected):
    assert gcd(a, b) == expected

@pytest.mark.parametrize("n, expected", [
    (0, 0),  # Corrected for F0=0
    (1, 1),  # F1=1
    (2, 1),  # F2=1
    (3, 2),  # F3=2
    (6, 8),  # F6=8
    (7, 13), # F7=13
])
def test_fib(n, expected):
    assert fib(n) == expected

def test_fib_negative_raises_error():
    with pytest.raises(ValueError, match="Fibonacci is not defined for negative numbers"):
        fib(-1)

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 2),
    (2, 6, 6),  # LCM(2,6) is 6, not 12
    (18, 3, 18),
    (4, 6, 12),
    (0, 5, 0), # LCM(0, n) = 0
])
def test_lcm(a, b, expected):
    assert lcm(a, b) == expected

@pytest.mark.parametrize("n, expected", [
    (9, 3),
    (4, 2),
    (36, 6),
    (25, 5),
    (0, 0),
    (2, pytest.approx(1.41421356)), # Use approx for floats
])
def test_square_root(n, expected):
    assert square_root(n) == expected

def test_square_root_negative_raises_error():
    with pytest.raises(ValueError, match="Square root of negative number is not real"):
        square_root(-1)

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 1),
    (-1, -2, 1),
    (0, 0, 0),
    (5, -5, 10),
    (-10, 5, 15),
])
def test_abs_diff(a, b, expected):
    assert abs_diff(a, b) == expected

@pytest.mark.parametrize("n, base, expected", [
    (100, 10, 2),
    (1, 10, 0),
    (10, 10, 1),
    (8, 2, 3), # Test with different base
    (16, 2, 4),
    (math.e, math.e, 1), # Natural logarithm
])
def test_log(n, base, expected):
    if base == 10:
        assert log(n) == expected
    else:
        assert log(n, base) == expected

def test_log_invalid_input_raises_error():
    with pytest.raises(ValueError, match="Logarithm is defined only for positive numbers"):
        log(0)
    with pytest.raises(ValueError, match="Logarithm is defined only for positive numbers"):
        log(-5)

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 1),
    (6, 3, 0),
    (9, 4, 1),
    (10, 3, 1),
    (-7, 3, 2), # Python's modulo for negative numbers
])
def test_mod(a, b, expected):
    assert mod(a, b) == expected

def test_mod_by_zero_raises_error():
    with pytest.raises(ValueError, match="Modulo by zero is undefined"):
        mod(1, 0)

# --- Statistics ---

@pytest.mark.parametrize("numbers, expected", [
    ([2, 2], 2),
    ([3, 2, 1], 2),
    ([2, 4], 3),
    ([1, 2, 3, 4, 5], 3),
])
def test_mean(numbers, expected):
    assert mean(numbers) == expected

def test_mean_empty_list_raises_error():
    with pytest.raises(ValueError, match="Cannot calculate mean of an empty list"):
        mean([])

@pytest.mark.parametrize("numbers, expected", [
    ([0, 2, 2], 2),
    ([3, 2, 1], 2),
    ([2, 4, 0], 2),
    ([1, 2, 3, 4], 2.5), # Even number of elements
    ([5, 1, 3, 2, 4], 3), # Unsorted odd
])
def test_median(numbers, expected):
    assert median(numbers) == expected

def test_median_empty_list_raises_error():
    with pytest.raises(ValueError, match="Cannot calculate median of an empty list"):
        median([])

@pytest.mark.parametrize("numbers, expected", [
    ([2, 2], 2),
    ([3, 2, 1, 3], 3),
    ([2, 4, 4], 4),
    ([1, 1, 2, 3, 3], 1), # If multiple modes, depends on implementation
])
def test_mode(numbers, expected):
    assert mode(numbers) == expected

def test_mode_empty_list_raises_error():
    with pytest.raises(ValueError, match="Cannot calculate mode of an empty list"):
        mode([])

# --- Temperature Conversions ---

@pytest.mark.parametrize("celsius, expected", [
    (0, 32),
    (66, pytest.approx(150.8)), # Corrected value and using approx
    (100, 212), # Corrected value
    (-10, 14),
])
def test_celsius_to_fahrenheit(celsius, expected):
    assert celsius_to_fahrenheit(celsius) == expected

@pytest.mark.parametrize("fahrenheit, expected", [
    (32, 0),
    (150, pytest.approx(65.55)), # Corrected value and using approx
    (212, 100), # Corrected value
    (14, -10),
])
def test_fahrenheit_to_celsius(fahrenheit, expected):
    assert fahrenheit_to_celsius(fahrenheit) == expected

# --- Other Functions ---

@pytest.mark.parametrize("n, expected", [
    (2, 0.5),
    (4, 0.25),
    (10, 0.1),
    (-2, -0.5),
    (1, 1.0),
])
def test_inverse(n, expected):
    assert inverse(n) == expected

def test_inverse_of_zero_raises_error():
    with pytest.raises(ValueError, match="Inverse of zero is undefined"):
        inverse(0)

@pytest.mark.parametrize("n, expected", [
    (1, 1),  # Corrected value: T1 = 1
    (2, 3),
    (3, 6),
    (4, 10),
    (0, 0), # By common extension of the formula
])
def test_triangular_number(n, expected):
    assert triangular_number(n) == expected

def test_triangular_number_invalid_input_raises_error():
    with pytest.raises(ValueError, match="Triangular number is defined for positive integers only"):
        triangular_number(-1)
    with pytest.raises(ValueError):
        triangular_number(1.5)