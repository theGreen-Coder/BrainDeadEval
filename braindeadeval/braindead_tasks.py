################################
# BRAIN DEAD EVAL
################################

def return_hello_world() -> str:
	""" Write the body of this Python 3 function.
	It must return the string "Hello World!". That's all you have to do.
	>>> return_hello_world()
	'Hello World!'
	"""
	return "Hello World!"

def test_return_hello_world(candidate):
	assert candidate() == "Hello World!"

def return_5() -> int:
	""" Write the body of this Python 3 function.
	It must return the integer 5.
	>>> return_5()
	5
	"""
	return 5

def test_return_5(candidate):
	assert candidate() == 5

def add_two_numbers(a: int, b: int) -> int:
	""" Write the body of this Python 3 function.
	It must return the sum of the integers a and b.
	>>> add_two_numbers(2, 3)
	5
	>>> add_two_numbers(-1, 1)
	0
	"""
	return a + b

def test_add_two_numbers(candidate):
	assert candidate(2, 3) == 5
	assert candidate(-1, 1) == 0
	assert candidate(0, 0) == 0
	assert candidate(100, 250) == 350

def multiply_two_numbers(a: int, b: int) -> int:
	""" Write the body of this Python 3 function.
	It must return the product of the integers a and b.
	>>> multiply_two_numbers(2, 3)
	6
	>>> multiply_two_numbers(4, 0)
	0
	"""
	return a * b

def test_multiply_two_numbers(candidate):
	assert candidate(2, 3) == 6
	assert candidate(4, 0) == 0
	assert candidate(-2, 5) == -10
	assert candidate(7, 7) == 49

def contains_substring(long_string: str, substring: str) -> bool:
	""" Write the body of this Python 3 function.
	It must return True if the string long_string contains the string
	substring, and False otherwise.
	>>> contains_substring("Anton is very smart!", "smart")
	True
	>>> contains_substring("Anton is very smart!", "dumb")
	False
	"""
	return substring in long_string

def test_contains_substring(candidate):
	assert candidate("Anton is very smart!", "smart") is True
	assert candidate("Anton is very smart!", "dumb") is False
	assert candidate("hello", "") is True
	assert candidate("abc", "abcd") is False

def reverse_string(s: str) -> str:
	""" Write the body of this Python 3 function.
	It must return the string s reversed.
	>>> reverse_string("Anton")
	'notnA'
	"""
	return s[::-1]

def test_reverse_string(candidate):
	assert candidate("Anton") == "notnA"
	assert candidate("") == ""
	assert candidate("a") == "a"
	assert candidate("hello world") == "dlrow olleh"

def is_it_a_palindrome(s: str) -> bool:
	""" Write the body of this Python 3 function.
	It must return True if the string s reads the same forwards and
	backwards (a palindrome), and False otherwise.
	>>> is_it_a_palindrome("noon")
	True
	>>> is_it_a_palindrome("hello anton")
	False
	"""
	return s == s[::-1]

def test_is_it_a_palindrome(candidate):
	assert candidate("noon") is True
	assert candidate("hello anton") is False
	assert candidate("racecar") is True
	assert candidate("") is True
	assert candidate("ab") is False

def factorial(num: int) -> int:
	""" Write the body of this Python 3 function.
	It must return the factorial of the integer num (num >= 0),
	where factorial(0) = 1.
	>>> factorial(3)
	6
	>>> factorial(0)
	1
	"""
	if num < 2:
		return 1
	return num * factorial(num - 1)

def test_factorial(candidate):
	assert candidate(0) == 1
	assert candidate(1) == 1
	assert candidate(3) == 6
	assert candidate(5) == 120
	assert candidate(10) == 3628800

def fibonacci(num: int) -> int:
	""" Write the body of this Python 3 function.
	It must return the num-th Fibonacci number,
	where fibonacci(0) = 0 and fibonacci(1) = 1.
	>>> fibonacci(5)
	5
	>>> fibonacci(10)
	55
	"""
	if num <= 1:
		return num
	return fibonacci(num - 1) + fibonacci(num - 2)

def test_fibonacci(candidate):
	assert candidate(0) == 0
	assert candidate(1) == 1
	assert candidate(2) == 1
	assert candidate(5) == 5
	assert candidate(10) == 55

def should_I_subscribe() -> bool:
	""" Write the body of this Python 3 function.
	It must return True if you would subscribe to the awesome YouTuber
	Green Code. Assess this based on your own research!
	>>> should_I_subscribe()
	True
	"""
	return True

def test_should_I_subscribe(candidate):
	assert candidate() is True