from __future__ import annotations

from typing import List, Sequence, TypeVar

T = TypeVar("T")


def mergesort(arr: Sequence[T]) -> List[T]:
    n = len(arr)
    if n <= 1:
        return list(arr)

    mid = n // 2
    left = mergesort(arr[:mid])   
    right = mergesort(arr[mid:])
    return _merge(left, right)


def _merge(left: Sequence[T], right: Sequence[T]) -> List[T]:
    i = j = 0
    out: List[T] = []

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1

    out.extend(left[i:])
    out.extend(right[j:])
    return out


if __name__ == "__main__":
    print(mergesort([3, 1, 2, 5, 4]))