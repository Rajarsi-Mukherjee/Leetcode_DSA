class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        low=0
        high=0
        total=0
        n=len(nums)
        mini=float('inf')
        while high<n and low<n:
            total+=nums[high]
            while total>=target:
                mini=min(mini,high-low+1)
                total-=nums[low]
                low+=1
                
            high+=1
        return 0 if mini==float('inf') else mini


        