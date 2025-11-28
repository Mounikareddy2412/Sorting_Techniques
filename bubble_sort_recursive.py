def recursive_bubblesort(nums,n=None):
    if n is None:
        n=len(nums)
    if n==1:
        return nums
    def bubble_pass(i):
        if i==n-1:
            return
        if nums[i]>nums[i+1]:
            nums[i],nums[i+1]=nums[i+1],nums[i]
        bubble_pass(i+1)

    bubble_pass(0)
    return recursive_bubblesort(nums,n-1)
nums=[13,26,43,54,27]
recursive_bubblesort(nums)
print(nums)



