class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        m=len(word)
        n=len(chars)
        o=len(limits)
        freq={}
        for i in range(m):
            if word[i] in freq:
                freq[word[i]]+=1
            else:
                freq[word[i]]=1
        ans=0
        for i in range(n):
            if chars[i] in freq:
                ans+=min(freq[chars[i]],limits[i])
            else:
                continue
        return ans
        