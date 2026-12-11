class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n=len(nums)
       
        while k>0:
            updated=list(nums)
            for i in range(n):
                if i > 0 and nums[i] > nums[i - 1]:
                    updated[i]=updated[i]+1
                if i < n - 1 and nums[i] <= nums[i + 1]:
                    updated[i]=updated[i]-1
            nums=updated
            k=k-1
        return nums


              
        