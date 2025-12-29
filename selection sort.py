def selectionsort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(i+1,n):
            if arr[j]<arr[i]:
                arr[i],arr[j]=arr[j],arr[j]
        return arr
arr=[1,3,5,7,8]
print(selectionsort(arr))
