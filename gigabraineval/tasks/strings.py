"""
GigaBrainEval string processing tasks.
Difficulty levels: easy, medium, hard.
"""


def count_vowels(s: str) -> int:
    """Write the body of this Python 3 function.
    Count and return the number of vowels (a, e, i, o, u) in the
    string s, case-insensitive.
    >>> count_vowels("Hello World")
    3
    >>> count_vowels("bcdfg")
    0
    >>> count_vowels("AEIOU")
    5
    """
    vowels = set("aeiouAEIOU")
    return sum(1 for c in s if c in vowels)


count_vowels._difficulty = "easy"


def test_count_vowels(candidate):
    assert candidate("Hello World") == 3
    assert candidate("bcdfg") == 0
    assert candidate("AEIOU") == 5
    assert candidate("") == 0
    assert candidate("rhythm") == 0
    assert candidate("AaEeIiOoUu") == 10


def longest_word(sentence: str) -> str:
    """Write the body of this Python 3 function.
    Given a sentence string, return the longest word. If there is a
    tie, return the first one that appears. Words are separated by
    single spaces. The sentence has no leading or trailing spaces.
    >>> longest_word("the quick brown fox")
    'quick'
    >>> longest_word("a bb ccc dddd")
    'dddd'
    >>> longest_word("hello")
    'hello'
    """
    words = sentence.split()
    longest = ""
    for w in words:
        if len(w) > len(longest):
            longest = w
    return longest


longest_word._difficulty = "easy"


def test_longest_word(candidate):
    assert candidate("the quick brown fox") == "quick"
    assert candidate("a bb ccc dddd") == "dddd"
    assert candidate("hello") == "hello"
    assert candidate("") == ""
    assert candidate("ab cd ef gh") == "ab"
    assert candidate("aaa bb c") == "aaa"


def is_anagram(s1: str, s2: str) -> bool:
    """Write the body of this Python 3 function.
    Return True if s1 and s2 are anagrams of each other
    (contain the same characters in the same quantities,
    ignoring case), and False otherwise.
    >>> is_anagram("listen", "silent")
    True
    >>> is_anagram("hello", "world")
    False
    >>> is_anagram("Abc", "cab")
    True
    """
    return sorted(s1.lower()) == sorted(s2.lower())


is_anagram._difficulty = "easy"


def test_is_anagram(candidate):
    assert candidate("listen", "silent") is True
    assert candidate("hello", "world") is False
    assert candidate("Abc", "cab") is True
    assert candidate("", "") is True
    assert candidate("a", "aa") is False
    assert candidate("a b", "b a") is True


def remove_duplicate_chars(s: str) -> str:
    """Write the body of this Python 3 function.
    Return a new string with duplicate characters removed,
    preserving the order of their first appearance.
    >>> remove_duplicate_chars("hello")
    'helo'
    >>> remove_duplicate_chars("aabbcc")
    'abc'
    >>> remove_duplicate_chars("abcabc")
    'abc'
    """
    seen = set()
    result = []
    for c in s:
        if c not in seen:
            seen.add(c)
            result.append(c)
    return "".join(result)


remove_duplicate_chars._difficulty = "medium"


def test_remove_duplicate_chars(candidate):
    assert candidate("hello") == "helo"
    assert candidate("aabbcc") == "abc"
    assert candidate("abcabc") == "abc"
    assert candidate("") == ""
    assert candidate("aaaa") == "a"
    assert candidate("aAbBcC") == "aAbBcC"


def capitalize_words(s: str) -> str:
    """Write the body of this Python 3 function.
    Capitalize the first letter of every word in the string s
    and make all other letters lowercase. Words are separated
    by spaces.
    >>> capitalize_words("hello world")
    'Hello World'
    >>> capitalize_words("PYTHON is FUN")
    'Python Is Fun'
    >>> capitalize_words("  hello   world  ")
    '  Hello   World  '
    """
    result = []
    i = 0
    while i < len(s):
        if s[i] == " ":
            result.append(" ")
            i += 1
        else:
            start = i
            while i < len(s) and s[i] != " ":
                i += 1
            word = s[start:i]
            result.append(word[0].upper() + word[1:].lower())
    return "".join(result)


capitalize_words._difficulty = "easy"


def test_capitalize_words(candidate):
    assert candidate("hello world") == "Hello World"
    assert candidate("PYTHON is FUN") == "Python Is Fun"
    assert candidate("  hello   world  ") == "  Hello   World  "
    assert candidate("") == ""
    assert candidate("a") == "A"
    assert candidate("a b c") == "A B C"


def longest_common_prefix(strs: list) -> str:
    """Write the body of this Python 3 function.
    Given a list of strings, return the longest common prefix
    shared by all strings. If there is none, return an empty string.
    >>> longest_common_prefix(["flower", "flow", "flight"])
    'fl'
    >>> longest_common_prefix(["dog", "racecar", "car"])
    ''
    >>> longest_common_prefix(["interspecies", "interstellar", "interstate"])
    'inters'
    """
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


longest_common_prefix._difficulty = "medium"


def test_longest_common_prefix(candidate):
    assert candidate(["flower", "flow", "flight"]) == "fl"
    assert candidate(["dog", "racecar", "car"]) == ""
    assert candidate(["interspecies", "interstellar", "interstate"]) == "inters"
    assert candidate([]) == ""
    assert candidate(["abc"]) == "abc"
    assert candidate(["", "abc"]) == ""
    assert candidate(["same", "same", "same"]) == "same"


def compress_string(s: str) -> str:
    """Write the body of this Python 3 function.
    Perform basic run-length encoding: replace each run of
    identical consecutive characters with the character followed
    by the count. If the compressed version is not shorter than
    the original, return the original.
    >>> compress_string("aabbb")
    'a2b3'
    >>> compress_string("abc")
    'abc'
    >>> compress_string("aaabbbccc")
    'a3b3c3'
    """
    if not s:
        return ""
    result = []
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result.append(s[i - 1] + str(count))
            count = 1
    result.append(s[-1] + str(count))
    compressed = "".join(result)
    return compressed if len(compressed) < len(s) else s


compress_string._difficulty = "medium"


def test_compress_string(candidate):
    assert candidate("aabbb") == "a2b3"
    assert candidate("abc") == "abc"
    assert candidate("aaabbbccc") == "a3b3c3"
    assert candidate("") == ""
    assert candidate("a") == "a"
    assert candidate("aa") == "aa"
    assert candidate("aaab") == "aaab"
    assert candidate("aaaab") == "a4b1"


def is_valid_ip(s: str) -> bool:
    """Write the body of this Python 3 function.
    Return True if s is a valid IPv4 address. A valid IPv4
    address consists of four decimal numbers separated by dots,
    each number ranging from 0 to 255, with no leading zeros
    (except for the number 0 itself).
    >>> is_valid_ip("192.168.1.1")
    True
    >>> is_valid_ip("256.1.1.1")
    False
    >>> is_valid_ip("192.168.01.1")
    False
    """
    parts = s.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
    return True


is_valid_ip._difficulty = "medium"


def test_is_valid_ip(candidate):
    assert candidate("192.168.1.1") is True
    assert candidate("256.1.1.1") is False
    assert candidate("192.168.01.1") is False
    assert candidate("") is False
    assert candidate("1.2.3.4.5") is False
    assert candidate("0.0.0.0") is True
    assert candidate("255.255.255.255") is True
    assert candidate("1.2.3.a") is False


# Helper function for most_frequent_char - provided in prompt
def _char_count(s: str, c: str) -> int:
    """Return the number of times character c appears in string s."""
    count = 0
    for ch in s:
        if ch == c:
            count += 1
    return count


def most_frequent_char(s: str) -> str:
    """Write the body of this Python 3 function.
    Use the _char_count helper function to find and return the
    most frequently occurring character in s. If there is a tie,
    return the character that comes first alphabetically.
    If s is empty, return an empty string.
    >>> most_frequent_char("aabbb")
    'b'
    >>> most_frequent_char("hello world")
    'l'
    >>> most_frequent_char("abcd")
    'a'
    """
    if not s:
        return ""
    best_char = s[0]
    best_count = _char_count(s, best_char)
    for c in sorted(s):
        cnt = _char_count(s, c)
        if cnt > best_count:
            best_count = cnt
            best_char = c
    return best_char


most_frequent_char._difficulty = "medium"
most_frequent_char._helper = _char_count


def test_most_frequent_char(candidate):
    assert candidate("aabbb") == "b"
    assert candidate("hello world") == "l"
    assert candidate("abcd") == "a"
    assert candidate("") == ""
    assert candidate("aa") == "a"
    assert candidate("aabbcc") == "a"


def find_and_replace(s: str, old: str, new: str) -> str:
    """Write the body of this Python 3 function.
    Return a new string with all non-overlapping occurrences of
    the substring old in s replaced by new.
    >>> find_and_replace("hello world", "world", "there")
    'hello there'
    >>> find_and_replace("aaa", "a", "bb")
    'bbbbbb'
    >>> find_and_replace("abcabc", "abc", "x")
    'xx'
    """
    result = []
    i = 0
    old_len = len(old)
    if old_len == 0:
        return s
    while i < len(s):
        if s[i:i + old_len] == old:
            result.append(new)
            i += old_len
        else:
            result.append(s[i])
            i += 1
    return "".join(result)


find_and_replace._difficulty = "easy"


def test_find_and_replace(candidate):
    assert candidate("hello world", "world", "there") == "hello there"
    assert candidate("aaa", "a", "bb") == "bbbbbb"
    assert candidate("abcabc", "abc", "x") == "xx"
    assert candidate("hello", "zz", "yy") == "hello"
    assert candidate("", "a", "b") == ""
    assert candidate("hello", "hello", "") == ""
