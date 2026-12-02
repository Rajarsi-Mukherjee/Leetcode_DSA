class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
     final=[]
     nums.sort()
     n=len(nums)
     for i in range(n-2):
        if i>0 and nums[i]==nums[i-1]:
         continue
        left=i+1
        right=n-1
        target=-(nums[i])
        while left< right:
         if nums[left] + nums[right]==target:
            ans=[nums[i],nums[left],nums[right]]
            ans.sort()
            final.append(ans)
            left=left+1
            right=right-1
            while left<right and nums[left]==nums[left-1]:
             left=left+1
            while left < right and nums[right]==nums[right+1]:
                right=right-1
         elif nums[left] + nums[right] >target:
            right=right-1
         else:
            left=left+1
     return final
               
        