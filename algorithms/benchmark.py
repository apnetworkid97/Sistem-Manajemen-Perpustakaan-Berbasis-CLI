import time


class Benchmark:

    @staticmethod
    def run(function, *args, repeat=5):

        total = 0

        result = None

        for _ in range(repeat):

            start = time.perf_counter()

            result = function(*args)

            end = time.perf_counter()

            total += end - start

        average = (total / repeat) * 1000

        print("=" * 40)

        print("Benchmark")

        print(function.__qualname__)

        print(f"Average : {average:.6f} ms")

        print("=" * 40)

        return result
