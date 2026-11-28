A = [6,2,3,4,5,6,5,4,3,2,1]

start =  0 

end = len(A) - 1

while start < end:
    
    A[start], A[end] = A[end], A[start]
    start += 1
    end -= 1

print("Reversed array is:", A)

for i in range (len(A)):
    print(A[i], end=" ")