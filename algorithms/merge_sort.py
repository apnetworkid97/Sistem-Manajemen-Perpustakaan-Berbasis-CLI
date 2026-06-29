from algorithms.base_sort import BaseSort


class MergeSort(BaseSort):

    @staticmethod
    def sort(data, key=lambda x: x):

        arr = data.copy()

        MergeSort._merge_sort(arr, key)

        return arr

    @staticmethod
    def _merge_sort(arr, key):

        if len(arr) <= 1:

            return

        mid = len(arr) // 2

        left = arr[:mid]

        right = arr[mid:]

        MergeSort._merge_sort(left, key)

        MergeSort._merge_sort(right, key)

        i = j = k = 0

        while i < len(left) and j < len(right):

            if key(left[i]) < key(right[j]):

                arr[k] = left[i]

                i += 1

            else:

                arr[k] = right[j]

                j += 1

            k += 1

        while i < len(left):

            arr[k] = left[i]

            i += 1

            k += 1

        while j < len(right):

            arr[k] = right[j]

            j += 1

            k += 1
