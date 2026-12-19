def array(A1,A2,m,n):
    i,j=0,0
    while(i<m and j<n):
        if(A1[i]<A2[j]):
            print(A1[i],end=" ")
            i+=1
        elif(A1[i]>A2[j]):
            print(A2[j],end=" ")
            j+=1
        else:
            print(A2[j],end=" ")
            i+=1
            j+=1

    while (i<m):
        print(A1[i],end=" ")
        i+=1

    while (j<n):
        print(A2[j],end=" ")
        j+=1

a1 = [1, 2, 4, 5, 6]
a2 = [2, 3, 5, 7]

m = len(a1)
n = len(a2)
print("TWO")
array(a1, a2, m, n)