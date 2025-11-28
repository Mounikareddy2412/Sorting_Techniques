arr=[13,25,24,10,5]
n=len(arr)
for i in range(0,n):
    j=i
    while(j>0 and arr[j-1]>arr[j]):
        arr[j-1],arr[j]=arr[j],arr[j-1]
        j=j-1
print(arr)
