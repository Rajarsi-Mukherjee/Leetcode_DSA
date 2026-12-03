class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s=set(nums)
        # for i in range(len(nums)):
        #     s.add(nums[i])
        for i in range(len(nums)):
            num=nums[i]
            rev=0
            while num>0:
                d=num%10
                rev=rev*10+d
                num=num//10
            if rev not in s:
                return nums[i]
        return -1
                

        