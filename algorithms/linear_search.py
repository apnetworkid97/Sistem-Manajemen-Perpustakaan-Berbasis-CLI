class LinearSearch:

    @staticmethod
    def search(data, target, key=lambda x: x):

        for index, item in enumerate(data):

            if key(item) == target:

                return index

        return -1
