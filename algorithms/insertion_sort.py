from algorithms.base_sort import BaseSort


class InsertionSort(BaseSort):

    @staticmethod
    def sort(data, key=lambda x: x):

        arr = data.copy()

        for i in range(1, len(arr)):

            current = arr[i]

            j = i - 1

            while j >= 0 and key(arr[j]) > key(current):

                arr[j + 1] = arr[j]

                j -= 1

            arr[j + 1] = current

        return arr
