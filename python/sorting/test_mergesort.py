import sys
from pathlib import Path

# Allow `python/tests` to import from `python/`
sys.path.append(str(Path(__file__).resolve().parents[1]))

from algorithms.sorting.mergesort import mergesort


def test_mergesort_basic():
    assert mergesort([3, 1, 2]) == [1, 2, 3]


def test_mergesort_empty_and_single():
    assert mergesort([]) == []
    assert mergesort([42]) == [42]


def test_mergesort_duplicates():
    assert mergesort([2, 1, 2, 1]) == [1, 1, 2, 2]


def test_mergesort_does_not_mutate_input():
    xs = [3, 2, 1]
    ys = mergesort(xs)
    assert xs == [3, 2, 1]
    assert ys == [1, 2, 3]