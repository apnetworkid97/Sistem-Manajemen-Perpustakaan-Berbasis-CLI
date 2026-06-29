from algorithms.base_sort import BaseSort


class ShellSort(BaseSort):

    @staticmethod
    def sort(data, key=lambda x: x):

        arr = data.copy()

        gap = len(arr) // 2

        while gap > 0:

            for i in range(gap, len(arr)):

                temp = arr[i]

                j = i

                while j >= gap and key(arr[j - gap]) > key(temp):

                    arr[j] = arr[j - gap]

                    j -= gap

                arr[j] = temp

            gap //= 2

        return arr
