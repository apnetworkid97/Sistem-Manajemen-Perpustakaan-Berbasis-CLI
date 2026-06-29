from algorithms.base_sort import BaseSort


class SelectionSort(BaseSort):

    @staticmethod
    def sort(data, key=lambda x: x):

        arr = data.copy()

        n = len(arr)

        for i in range(n):

            minimum = i

            for j in range(i + 1, n):

                if key(arr[j]) < key(arr[minimum]):

                    minimum = j

            arr[i], arr[minimum] = arr[minimum], arr[i]

        return arr
