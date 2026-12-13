def Mergesort(A):
    if len(A) > 1:
        mid  = len(A) // 2
        Left = A[:mid]
        Right = A[mid:]


        Mergesort(Left)
        Mergesort(Right)


        j= 0
        i= 0

        k= 0

        while i < len(Left) and j < len(Right):
            if Left[i] < Right[j]:
                A[k] = Left[i]
                i += 1
            else:
                A[k] = Right[j]
                j += 1

            k +=1

        while i < len(Left):
            A[k] = Left[i]
            i += 1
            k +=1

        while j < len(Right):
            A[k] = Right[j]
            j += 1
            k += 1

A= [50, 23, 9, 18, 61, 32, 12, 5, 7, 3]
print("Unsorted Array: {}".format(A))
Mergesort(A)
print("Sorted Array: {}".format(A))
