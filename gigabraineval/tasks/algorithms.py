"""
GigaBrainEval algorithm tasks.
Difficulty levels: easy, medium, hard.
"""


def binary_search(arr: list, target: int) -> int:
    """Write the body of this Python 3 function.
    Given a sorted list arr of integers in ascending order and a
    target integer, return the index of target in arr. If target
    is not found, return -1. Use binary search.
    >>> binary_search([1, 3, 5, 7, 9], 5)
    2
    >>> binary_search([1, 3, 5, 7, 9], 6)
    -1
    >>> binary_search([], 1)
    -1
    """
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


binary_search._difficulty = "medium"


def test_binary_search(candidate):
    assert candidate([1, 3, 5, 7, 9], 5) == 2
    assert candidate([1, 3, 5, 7, 9], 6) == -1
    assert candidate([], 1) == -1
    assert candidate([0], 0) == 0
    assert candidate([1, 2, 3, 4, 5], 1) == 0
    assert candidate([1, 2, 3, 4, 5], 5) == 4


def merge_sorted_arrays(arr1: list, arr2: list) -> list:
    """Write the body of this Python 3 function.
    Given two sorted lists arr1 and arr2 in ascending order,
    return a new sorted list containing all elements from both
    inputs, also in ascending order.
    >>> merge_sorted_arrays([1, 3, 5], [2, 4, 6])
    [1, 2, 3, 4, 5, 6]
    >>> merge_sorted_arrays([], [1, 2])
    [1, 2]
    >>> merge_sorted_arrays([1, 1, 2], [1, 3])
    [1, 1, 1, 2, 3]
    """
    result = []
    i = j = 0
    while i < len(arr1) and j < len(arr2):
        if arr1[i] <= arr2[j]:
            result.append(arr1[i])
            i += 1
        else:
            result.append(arr2[j])
            j += 1
    result.extend(arr1[i:])
    result.extend(arr2[j:])
    return result


merge_sorted_arrays._difficulty = "easy"


def test_merge_sorted_arrays(candidate):
    assert candidate([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]
    assert candidate([], [1, 2]) == [1, 2]
    assert candidate([1, 1, 2], [1, 3]) == [1, 1, 1, 2, 3]
    assert candidate([], []) == []
    assert candidate([5], [3]) == [3, 5]
    assert candidate([1, 2, 3], []) == [1, 2, 3]


def two_sum(nums: list, target: int) -> list:
    """Write the body of this Python 3 function.
    Given a list of integers nums and an integer target, return
    the indices (as a list of two integers) of the two numbers
    that add up to target. Exactly one solution is guaranteed.
    >>> two_sum([2, 7, 11, 15], 9)
    [0, 1]
    >>> two_sum([3, 2, 4], 6)
    [1, 2]
    >>> two_sum([3, 3], 6)
    [0, 1]
    """
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


two_sum._difficulty = "medium"


def test_two_sum(candidate):
    assert candidate([2, 7, 11, 15], 9) == [0, 1]
    assert candidate([3, 2, 4], 6) == [1, 2]
    assert candidate([3, 3], 6) == [0, 1]
    assert candidate([0, 1], 1) == [0, 1]
    assert candidate([-1, -2, -3, -4, -5], -8) == [2, 4]


def rotate_array(arr: list, k: int) -> list:
    """Write the body of this Python 3 function.
    Return a new list that is arr rotated to the right by k
    positions. If k is larger than the length of arr, wrap
    around. Do not modify the input list.
    >>> rotate_array([1, 2, 3, 4, 5], 2)
    [4, 5, 1, 2, 3]
    >>> rotate_array([1, 2, 3], 1)
    [3, 1, 2]
    >>> rotate_array([1, 2, 3], 3)
    [1, 2, 3]
    """
    if not arr:
        return []
    k = k % len(arr)
    return arr[-k:] + arr[:-k]


rotate_array._difficulty = "easy"


def test_rotate_array(candidate):
    assert candidate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert candidate([1, 2, 3], 1) == [3, 1, 2]
    assert candidate([1, 2, 3], 3) == [1, 2, 3]
    assert candidate([], 5) == []
    assert candidate([1], 100) == [1]
    assert candidate([1, 2], 0) == [1, 2]


def max_subarray_sum(arr: list) -> int:
    """Write the body of this Python 3 function.
    Given a list of integers arr, return the maximum sum of any
    contiguous subarray. The subarray must contain at least one
    element.
    >>> max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    6
    >>> max_subarray_sum([1, 2, 3, 4])
    10
    >>> max_subarray_sum([-1, -2, -3])
    -1
    """
    max_ending = max_so_far = arr[0]
    for x in arr[1:]:
        max_ending = max(x, max_ending + x)
        max_so_far = max(max_so_far, max_ending)
    return max_so_far


max_subarray_sum._difficulty = "medium"


def test_max_subarray_sum(candidate):
    assert candidate([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert candidate([1, 2, 3, 4]) == 10
    assert candidate([-1, -2, -3]) == -1
    assert candidate([1]) == 1
    assert candidate([5, -2, 3]) == 6
    assert candidate([0, 0, 0]) == 0


def remove_duplicates_sorted(arr: list) -> list:
    """Write the body of this Python 3 function.
    Given a sorted list arr of integers in ascending order,
    return a new list with duplicates removed, preserving order.
    >>> remove_duplicates_sorted([1, 1, 2, 2, 3])
    [1, 2, 3]
    >>> remove_duplicates_sorted([1, 2, 3])
    [1, 2, 3]
    >>> remove_duplicates_sorted([])
    []
    """
    if not arr:
        return []
    result = [arr[0]]
    for x in arr[1:]:
        if x != result[-1]:
            result.append(x)
    return result


remove_duplicates_sorted._difficulty = "easy"


def test_remove_duplicates_sorted(candidate):
    assert candidate([1, 1, 2, 2, 3]) == [1, 2, 3]
    assert candidate([1, 2, 3]) == [1, 2, 3]
    assert candidate([]) == []
    assert candidate([5, 5, 5]) == [5]
    assert candidate([0]) == [0]
    assert candidate([-2, -1, -1, 0, 1, 1]) == [-2, -1, 0, 1]


def flatten_list(nested: list) -> list:
    """Write the body of this Python 3 function.
    Given a list that may contain integers and arbitrarily nested
    sub-lists of integers, return a flat list of all integers in
    their original order.
    >>> flatten_list([1, [2, [3, 4], 5], 6])
    [1, 2, 3, 4, 5, 6]
    >>> flatten_list([1, 2, 3])
    [1, 2, 3]
    >>> flatten_list([])
    []
    """
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


flatten_list._difficulty = "medium"


def test_flatten_list(candidate):
    assert candidate([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]
    assert candidate([1, 2, 3]) == [1, 2, 3]
    assert candidate([]) == []
    assert candidate([[]]) == []
    assert candidate([[1, 2], [3, [4, [5]]]]) == [1, 2, 3, 4, 5]
    assert candidate([1, [], 2]) == [1, 2]


def group_anagrams(words: list) -> list:
    """Write the body of this Python 3 function.
    Given a list of strings words, group the strings that are
    anagrams of each other into sub-lists. Return a list of
    these groups. The groups may be in any order, and within
    each group the words may be in any order. Case-sensitive.
    >>> group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    >>> group_anagrams([""])
    [['']]
    >>> group_anagrams(["a"])
    [['a']]
    """
    groups = {}
    for word in words:
        key = "".join(sorted(word))
        groups.setdefault(key, []).append(word)
    return list(groups.values())


group_anagrams._difficulty = "hard"


def test_group_anagrams(candidate):
    result = candidate(["eat", "tea", "tan", "ate", "nat", "bat"])
    sorted_result = sorted([sorted(g) for g in result])
    expected = sorted([sorted(g) for g in [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]])
    assert sorted_result == expected
    assert candidate([""]) == [[""]]
    assert candidate(["a"]) == [["a"]]
    assert sorted([sorted(g) for g in candidate(["abc", "cba", "bca", "def"])]) == sorted([sorted(["abc", "cba", "bca"]), sorted(["def"])])
    assert sorted([sorted(g) for g in candidate(["listen", "silent", "enlist"])]) == sorted([sorted(["listen", "silent", "enlist"])])


def dutch_flag_sort(arr: list) -> list:
    """Write the body of this Python 3 function.
    Given a list containing only the integers 0, 1, and 2, return
    a new list with all elements sorted in ascending order (all
    0s, then 1s, then 2s). Do not use the built-in sort method.
    >>> dutch_flag_sort([2, 0, 1, 2, 0, 1])
    [0, 0, 1, 1, 2, 2]
    >>> dutch_flag_sort([0, 0, 0])
    [0, 0, 0]
    >>> dutch_flag_sort([])
    []
    """
    count0 = count1 = count2 = 0
    for x in arr:
        if x == 0:
            count0 += 1
        elif x == 1:
            count1 += 1
        else:
            count2 += 1
    return [0] * count0 + [1] * count1 + [2] * count2


dutch_flag_sort._difficulty = "medium"


def test_dutch_flag_sort(candidate):
    assert candidate([2, 0, 1, 2, 0, 1]) == [0, 0, 1, 1, 2, 2]
    assert candidate([0, 0, 0]) == [0, 0, 0]
    assert candidate([]) == []
    assert candidate([2, 2, 2]) == [2, 2, 2]
    assert candidate([1, 0]) == [0, 1]
    assert candidate([2, 1, 0, 1, 2, 0]) == [0, 0, 1, 1, 2, 2]


def quickselect(arr: list, k: int) -> int:
    """Write the body of this Python 3 function.
    Given an unsorted list arr of integers and a positive integer
    k (1-indexed), return the k-th smallest element without fully
    sorting the list. Assume 1 <= k <= len(arr). The input list
    may be modified.
    >>> quickselect([7, 10, 4, 3, 20, 15], 4)
    10
    >>> quickselect([1, 2, 3, 4, 5], 3)
    3
    >>> quickselect([5, 5, 5, 5], 2)
    5
    """
    def partition(lo, hi, pivot_idx):
        pivot = arr[pivot_idx]
        arr[pivot_idx], arr[hi] = arr[hi], arr[pivot_idx]
        store = lo
        for i in range(lo, hi):
            if arr[i] < pivot:
                arr[store], arr[i] = arr[i], arr[store]
                store += 1
        arr[store], arr[hi] = arr[hi], arr[store]
        return store

    def select(lo, hi, k_smallest):
        if lo == hi:
            return arr[lo]
        pivot_idx = lo
        pivot_idx = partition(lo, hi, pivot_idx)
        if k_smallest == pivot_idx:
            return arr[k_smallest]
        elif k_smallest < pivot_idx:
            return select(lo, pivot_idx - 1, k_smallest)
        else:
            return select(pivot_idx + 1, hi, k_smallest)

    return select(0, len(arr) - 1, k - 1)


quickselect._difficulty = "hard"


def test_quickselect(candidate):
    assert candidate([7, 10, 4, 3, 20, 15], 4) == 10
    assert candidate([1, 2, 3, 4, 5], 3) == 3
    assert candidate([5, 5, 5, 5], 2) == 5
    assert candidate([1], 1) == 1
    assert candidate([9, 8, 7, 6, 5], 1) == 5
    assert candidate([9, 8, 7, 6, 5], 5) == 9
