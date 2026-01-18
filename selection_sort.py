arr=[5,4,3,2,1]
for i in range(len(arr)):
    min=i
    for j in range(i,len(arr)):
        if arr[j]<len(arr):
            min=j
    arr[i],arr[min]=arr[min],arr[i]
print(arr)