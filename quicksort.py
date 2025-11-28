def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high
    while(i<j):
        while(arr[i]<=pivot and i<=high):
            i=i+1
        while(arr[j]>pivot and j>=low):
            j=j-1
        if(i<j):
            arr[i],arr[j]=arr[j],arr[i]
        else:
            break
    arr[low],arr[j]=arr[j],arr[low]
    return j
def quick_sort(arr,low,high):
    if (low<high):
        pindex=partition(arr,low,high)
        quick_sort(arr,low,pindex-1)
        quick_sort(arr,pindex+1,high)
arr=[4,5,2,3,9,1]
n=len(arr)
low=0
high=n-1
quick_sort(arr,low,high)
print(arr)

