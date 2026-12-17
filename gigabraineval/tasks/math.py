"""
GigaBrainEval math tasks.
Difficulty levels: easy, medium, hard.
"""


def is_prime(n: int) -> bool:
    """Write the body of this Python 3 function.
    Return True if the positive integer n is prime, and False
    otherwise. 1 is not prime.
    >>> is_prime(7)
    True
    >>> is_prime(10)
    False
    >>> is_prime(1)
    False
    """
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


is_prime._difficulty = "easy"


def test_is_prime(candidate):
    assert candidate(7) is True
    assert candidate(10) is False
    assert candidate(1) is False
    assert candidate(2) is True
    assert candidate(97) is True
    assert candidate(100) is False


def gcd(a: int, b: int) -> int:
    """Write the body of this Python 3 function.
    Return the greatest common divisor of the two positive
    integers a and b using the Euclidean algorithm.
    >>> gcd(48, 18)
    6
    >>> gcd(17, 13)
    1
    >>> gcd(100, 10)
    10
    """
    while b != 0:
        a, b = b, a % b
    return a


gcd._difficulty = "easy"


def test_gcd(candidate):
    assert candidate(48, 18) == 6
    assert candidate(17, 13) == 1
    assert candidate(100, 10) == 10
    assert candidate(1, 1) == 1
    assert candidate(0, 5) == 5
    assert candidate(12, 0) == 12


def sum_of_digits(n: int) -> int:
    """Write the body of this Python 3 function.
    Return the sum of the decimal digits of the non-negative
    integer n.
    >>> sum_of_digits(123)
    6
    >>> sum_of_digits(0)
    0
    >>> sum_of_digits(9999)
    36
    """
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total


sum_of_digits._difficulty = "easy"


def test_sum_of_digits(candidate):
    assert candidate(123) == 6
    assert candidate(0) == 0
    assert candidate(9999) == 36
    assert candidate(1000) == 1
    assert candidate(506) == 11


def is_perfect_square(n: int) -> bool:
    """Write the body of this Python 3 function.
    Return True if the non-negative integer n is a perfect
    square, and False otherwise.
    >>> is_perfect_square(16)
    True
    >>> is_perfect_square(14)
    False
    >>> is_perfect_square(0)
    True
    """
    if n < 0:
        return False
    root = int(n ** 0.5)
    return root * root == n


is_perfect_square._difficulty = "easy"


def test_is_perfect_square(candidate):
    assert candidate(16) is True
    assert candidate(14) is False
    assert candidate(0) is True
    assert candidate(1) is True
    assert candidate(10000) is True
    assert candidate(99) is False


def lcm(a: int, b: int) -> int:
    """Write the body of this Python 3 function.
    Return the least common multiple of the two positive
    integers a and b.
    >>> lcm(4, 6)
    12
    >>> lcm(7, 13)
    91
    >>> lcm(12, 12)
    12
    """
    def gcd_xy(x, y):
        while y != 0:
            x, y = y, x % y
        return x
    return a * b // gcd_xy(a, b)


lcm._difficulty = "medium"


def test_lcm(candidate):
    assert candidate(4, 6) == 12
    assert candidate(7, 13) == 91
    assert candidate(12, 12) == 12
    assert candidate(1, 1) == 1
    assert candidate(3, 7) == 21
    assert candidate(8, 12) == 24


# Helper function for binomial_coefficient - provided in prompt
def _factorial(n: int) -> int:
    """Return the factorial of non-negative integer n."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def binomial_coefficient(n: int, k: int) -> int:
    """Write the body of this Python 3 function.
    Use the _factorial helper function to compute the binomial
    coefficient C(n, k) = n! / (k! * (n-k)!). Assume 0 <= k <= n.
    >>> binomial_coefficient(5, 2)
    10
    >>> binomial_coefficient(10, 3)
    120
    >>> binomial_coefficient(4, 0)
    1
    """
    return _factorial(n) // (_factorial(k) * _factorial(n - k))


binomial_coefficient._difficulty = "medium"
binomial_coefficient._helper = _factorial


def test_binomial_coefficient(candidate):
    assert candidate(5, 2) == 10
    assert candidate(10, 3) == 120
    assert candidate(4, 0) == 1
    assert candidate(4, 4) == 1
    assert candidate(7, 5) == 21
    assert candidate(0, 0) == 1


def prime_factors(n: int) -> list:
    """Write the body of this Python 3 function.
    Return a list of the prime factors of the positive integer
    n > 1, in ascending order, with each factor repeated as many
    times as it divides n.
    >>> prime_factors(12)
    [2, 2, 3]
    >>> prime_factors(17)
    [17]
    >>> prime_factors(60)
    [2, 2, 3, 5]
    """
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


prime_factors._difficulty = "medium"


def test_prime_factors(candidate):
    assert candidate(12) == [2, 2, 3]
    assert candidate(17) == [17]
    assert candidate(60) == [2, 2, 3, 5]
    assert candidate(2) == [2]
    assert candidate(100) == [2, 2, 5, 5]
    assert candidate(49) == [7, 7]


def digital_root(n: int) -> int:
    """Write the body of this Python 3 function.
    Return the digital root of the non-negative integer n. The
    digital root is the recursive sum of digits until a single
    digit remains.
    >>> digital_root(123)
    6
    >>> digital_root(999)
    9
    >>> digital_root(0)
    0
    """
    if n == 0:
        return 0
    return 1 + (n - 1) % 9


digital_root._difficulty = "easy"


def test_digital_root(candidate):
    assert candidate(123) == 6
    assert candidate(999) == 9
    assert candidate(0) == 0
    assert candidate(9) == 9
    assert candidate(456) == 6
    assert candidate(1000) == 1


def is_armstrong_number(n: int) -> bool:
    """Write the body of this Python 3 function.
    Return True if the positive integer n is an Armstrong number
    (a number that equals the sum of its own digits each raised
    to the power of the number of digits), and False otherwise.
    >>> is_armstrong_number(153)
    True
    >>> is_armstrong_number(123)
    False
    >>> is_armstrong_number(9474)
    True
    """
    digits = [int(d) for d in str(n)]
    power = len(digits)
    return sum(d ** power for d in digits) == n


is_armstrong_number._difficulty = "medium"


def test_is_armstrong_number(candidate):
    assert candidate(153) is True
    assert candidate(123) is False
    assert candidate(9474) is True
    assert candidate(1) is True
    assert candidate(370) is True
    assert candidate(100) is False


def nth_prime(n: int) -> int:
    """Write the body of this Python 3 function.
    Return the n-th prime number, where n >= 1. The first prime
    (n=1) is 2.
    >>> nth_prime(1)
    2
    >>> nth_prime(5)
    11
    >>> nth_prime(10)
    29
    """
    def is_prime_n(m):
        if m < 2:
            return False
        for i in range(2, int(m ** 0.5) + 1):
            if m % i == 0:
                return False
        return True

    count = 0
    num = 1
    while count < n:
        num += 1
        if is_prime_n(num):
            count += 1
    return num


nth_prime._difficulty = "hard"


def test_nth_prime(candidate):
    assert candidate(1) == 2
    assert candidate(5) == 11
    assert candidate(10) == 29
    assert candidate(2) == 3
    assert candidate(25) == 97
    assert candidate(100) == 541
