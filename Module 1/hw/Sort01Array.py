def setZeroOne(A,n):
    count = 0

    for i in range(n):
        if(A[i] == 0):
            count += 1

    for i in range(count):
        A[i] = 0

    for i in range(count, n):
        A[i] = 1

# Driver Code
A = [0,1,0,1,0,0,1,0,1,0,1]
n = len(A)
setZeroOne(A, n)

print("Sorted Array:")
for i in range(n):
    print(A[i], end=' ')

