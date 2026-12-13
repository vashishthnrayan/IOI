A = [9,8,7,6,5,4,8,4,2,4,5,6,9,7,1,23,65,7,8,52,3,2,45,89,6,51,12,3,36,2019,2011,9,8,7,6,5,4,8,4,2,4,5,6,9,7,1,23,65,7,8,52,3,2,45,89,6,51,12,3,36,2019,2011,]

n  = len(A) 


interval =  n //2 

while interval >-1  :

    for i in range(interval,n):
        temp = A[i]

        j = i

        while j >= interval and A[j - interval]> temp:
            A[j] = A[j- interval]

            j-=interval

        A[j] =  temp
    interval //=2


# driver code
print('Sorted Array')
print(A)


