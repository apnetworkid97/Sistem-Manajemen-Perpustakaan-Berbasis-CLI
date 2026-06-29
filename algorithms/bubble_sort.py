from algorithms.base_sort import BaseSort


class BubbleSort(BaseSort):

    @staticmethod
    def sort(data, key=lambda x: x):

        arr = data.copy()

        n = len(arr)

        for i in range(n):

            swapped = False

            for j in range(0, n - i - 1):

                if key(arr[j]) > key(arr[j + 1]):

                    arr[j], arr[j + 1] = arr[j + 1], arr[j]

                    swapped = True

            if not swapped:

                break

        return arr
