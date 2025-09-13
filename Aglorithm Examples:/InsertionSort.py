def insertion_sort(arr):
    for i in range(1,len(arr)):
        j = i - 1

        while arr[j] > arr[i] and j > 0:
            arr[j],arr[i] = arr[i],arr[j]
            j -= 1
        

arr = [1,3,4,7,6,8,5,9,2]
insertion_sort(arr)

print(arr)