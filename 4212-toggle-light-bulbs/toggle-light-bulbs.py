class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        ans=[]
        n=len(bulbs)
        for i in range(n):
            if bulbs[i] in freq:
               freq[bulbs[i]]+=1
            else:
                freq[bulbs[i]]=1
        for key,val in freq.items():
            if val%2==1:
                ans.append(key)
        return sorted(ans)
        