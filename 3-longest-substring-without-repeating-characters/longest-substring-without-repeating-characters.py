class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        low=0
        high=0
        freq={}
        maxi=0
        n=len(s)
        while high<n:
            if s[high] in freq:
                freq[s[high]]+=1
            else:
                freq[s[high]]=1
            while max(freq.values())>1:
                freq[s[low]]-=1
                if freq[s[low]]==0:
                    del freq[s[low]]
                low+=1
            maxi=max(maxi,high-low+1)
            high+=1
        return maxi

        