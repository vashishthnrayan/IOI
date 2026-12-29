arr = [ 4,5,8,2,6,57,6,9,2,3,1,0]

n= len(arr)

count = 0

for i in range(1,n):

    if(arr[i - 1] > arr[i]):
        count += 1

if (arr[n - 1] > arr[0]):
    count += 1

print ( count <= 1 )