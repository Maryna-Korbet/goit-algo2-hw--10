import random
import time
import matplotlib.pyplot as plt


def randomized_quick_sort(arr):
    """
    Randomized QuickSort: pivot is chosen randomly.
    Returns sorted array (creates a new list).
    """
    if len(arr) <= 1:
        return arr
    pivot_index = random.randint(0, len(arr) - 1)
    pivot = arr[pivot_index]
    less = [x for i, x in enumerate(arr) if x <= pivot and i != pivot_index]
    greater = [x for i, x in enumerate(arr) if x > pivot and i != pivot_index]
    return randomized_quick_sort(less) + [pivot] + randomized_quick_sort(greater)


def deterministic_quick_sort(arr):
    """
    Deterministic QuickSort: pivot chosen as middle element.
    Returns sorted array (creates a new list).
    """
    if len(arr) <= 1:
        return arr
    pivot_index = len(arr) // 2
    pivot = arr[pivot_index]
    less = [x for i, x in enumerate(arr) if x < pivot or (x == pivot and i != pivot_index)]
    greater = [x for i, x in enumerate(arr) if x > pivot]
    return deterministic_quick_sort(less) + [pivot] + deterministic_quick_sort(greater)


def measure_time(sort_func, arr, repeats=5):
    """
    Measures average execution time of sort_func on arr over 'repeats' runs.
    """
    total_time = 0
    for _ in range(repeats):
        arr_copy = arr[:]  
        start = time.perf_counter()
        sort_func(arr_copy)
        end = time.perf_counter()
        total_time += (end - start)
    return total_time / repeats


if __name__ == "__main__":
    sizes = [10_000, 50_000, 100_000, 500_000]
    random.seed(42)

    results = []

    print("Starting sorting benchmarks...\n")

    for size in sizes:
        array = [random.randint(0, 1_000_000) for _ in range(size)]

        print(f"Array size: {size}")

        t_rand = measure_time(randomized_quick_sort, array)
        print(f"   Randomized QuickSort: {t_rand:.4f} seconds")

        t_det = measure_time(deterministic_quick_sort, array)
        print(f"   Deterministic QuickSort: {t_det:.4f} seconds\n")

        results.append((size, t_rand, t_det))

    print("Summary Table (Size | Randomized QS | Deterministic QS):")
    for r in results:
        print(f"{r[0]:>8} | {r[1]:>14.6f} | {r[2]:>18.6f}")

    sizes_plot = [r[0] for r in results]
    times_rand = [r[1] for r in results]
    times_det = [r[2] for r in results]

    plt.figure(figsize=(10, 6))
    plt.plot(sizes_plot, times_rand, marker='o', label='Randomized QuickSort')
    plt.plot(sizes_plot, times_det, marker='o', label='Deterministic QuickSort')
    plt.xlabel('Array Size')
    plt.ylabel('Average Time (seconds)')
    plt.title('Randomized vs Deterministic QuickSort Performance')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    print("\nAnalysis:")
    print("Both algorithms have similar average performance on random arrays.")
    print("Randomized QuickSort can be more resilient to worst-case scenarios,")
    print("but on random data their times are close as shown.")
