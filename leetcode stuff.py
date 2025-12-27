class Solution:
    def __init__(self, nums, target):
        self.nums= nums
        self.target= target

      
        i=0
        while i<len(nums):
            if nums[i]+nums[i+1]==target:
                return nums.index()

a=Solution([1,2,5,4],3)
print(a)