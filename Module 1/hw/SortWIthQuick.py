# Quick sort in Python

# function to find the partition position
def partition(A, low, high):

    # choosing the rightmost element as pivot
    pivot = A[high]

    # pointer for greater element
    i = low - 1

    # compare each element with the pivot
    for j in range(low, high):
        if A[j] <= pivot:
            # if element smaller than pivot is found
            # swap it with the greater element pointed by i
            i = i + 1

            # swapping element at i with element at j
            (A[i], A[j]) = (A[j], A[i])

    # swap the pivot element with the greater element specified by i
    (A[i + 1], A[high]) = (A[high], A[i + 1])

    # return the position from where the partition is done
    return i + 1

# function to perform quicksort
def quickSort(A, low, high):

    if low < high:

   
        pi = partition(A, low, high)

        
        quickSort(A, low, pi - 1)

        
        quickSort(A, pi + 1, high)


print("Enter numbers separated by space:")
input_str = input()
A = list(map(int, input_str.split()))
print("Unsorted Array:")
print(A)

n = len(A) - 1

quickSort(A, 0, n)

print('Sorted Array:')
print(A)