
import time
import matplotlib.pyplot as plt

from sorting import merge_sort


def measure_time(function, *args):

    start = time.perf_counter()
    result = function(*args)
    end = time.perf_counter()

    return result, end - start


def display_performance(results):

    print("\n========== PERFORMANCE REPORT ==========")

    for name, runtime in results.items():
        print(f"{name}: {runtime:.8f} seconds")


def test_dataset_sizes():

    print("\n========== DATASET TESTING ==========")

    for size in [10, 100, 500, 1000]:

        data = []

        for i in range(size):
            data.append({
                "id": i,
                "priority": size - i
            })

        start = time.perf_counter()
        merge_sort(data)
        end = time.perf_counter()

        print(
            f"Dataset Size: {size} | "
            f"Merge Sort Time: {end - start:.8f} seconds"
        )


def create_performance_chart():

    sizes = [10, 100, 500, 1000]
    runtimes = []

    for size in sizes:

        data = []

        for i in range(size):
            data.append({
                "id": i,
                "priority": size - i
            })

        start = time.perf_counter()
        merge_sort(data)
        end = time.perf_counter()

        runtimes.append(end - start)

    plt.figure(figsize=(8, 5))

    plt.plot(sizes, runtimes, marker="o")

    plt.title("Merge Sort Performance Analysis")
    plt.xlabel("Dataset Size")
    plt.ylabel("Execution Time (seconds)")

    plt.grid(True)
    plt.savefig("performance_chart.png")

    print("\nPerformance chart saved successfully!")

    plt.show()

