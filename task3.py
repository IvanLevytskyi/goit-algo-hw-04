import random
import timeit

SORT_SIZES = (1_000, 5_000, 10_000)
MEASUREMENTS = 10
MAX_RANDOM_VALUE = 100_000

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

def timsort(arr):
    return sorted(arr)

def measure_time(sort_function, data):
    total_time = timeit.timeit(
        lambda: sort_function(data.copy()),
        number=MEASUREMENTS,
    )

    return total_time / MEASUREMENTS

def main():
    print("-" * 48)
    print(f"{'Size':<12}{'Merge':<12}{'Insertion':<12}{'Timsort':<12}")
    print("-" * 48)

    for size in SORT_SIZES:
        data = [random.randint(0, MAX_RANDOM_VALUE) for _ in range(size)]

        merge_time = measure_time(merge_sort, data)
        insertion_time = measure_time(insertion_sort, data)
        timsort_time = measure_time(timsort, data)

        print(f"{size:<12}{merge_time:<12.6f}{insertion_time:<12.6f}{timsort_time:<12.6f}")

if __name__ == "__main__":
    main()
