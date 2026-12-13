
def partition(A, low, high):

    pivot = A[high]

    i = low - 1

    for j in range(low, high):

        if A[j] <= pivot:
            i += 1

            A[i], A[j] = A[j], A[i]

    A[i + 1], A[high] = A[high], A[i + 1]

    return i + 1


def quickSort(A, low, high):

    if low < high:

        pi = partition(A, low, high)

        quickSort(A, low, pi - 1)

        quickSort(A, pi + 1, high)


# Driver Code

A = [8, 17, 22, 12, 0, 2, 5, 69, 8, 25, 4, 9,
     22, 5, 47, 5, 56, 95, 87, 4, 21, 3, 65, 74]

print("Unsorted Array")
print(A)

n = len(A) - 1

quickSort(A, 0, n)

print("Sorted Array")
print(A)
