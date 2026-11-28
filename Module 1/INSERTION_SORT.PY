AV = [10, 5, 3, 8, 2, 6, 5, 1,16215684,1856455]

for vv in range(1,len(AV)):

    Value= AV[vv]


    j = vv- 1

    while j >= 0 and AV[j] > Value:
        AV[j + 1] = AV[j]
        j -= 1

    AV[j+1]= Value


print("Sorted array is:", AV)
for i in range(len(AV)):
    print("%d" % AV[i], end=" ")