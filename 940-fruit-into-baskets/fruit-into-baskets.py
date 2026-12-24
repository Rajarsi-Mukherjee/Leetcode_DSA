class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        low=0
        high=0
        freq={}
        maxi=0
        n=len(fruits)
        while high<n:
            if fruits[high] in freq:
                freq[fruits[high]]+=1
            else:
                freq[fruits[high]]=1
            while len(freq) >2:
                freq[fruits[low]]-=1
                if freq[fruits[low]]==0:
                  del freq[fruits[low]]
                low+=1
        
            maxi=max(maxi,high-low+1)
            high+=1
        return maxi

        