class Solution:
    def next_char(self,ch,k):
        c1=ch
        return chr((ord(c1)-ord('a') +k) % 26 + ord('a'))
    def replaceDigits(self, s: str) -> str:
        n=len(s)
        ans=''
        for i in range(0,n,2):
            if i+1 <n:
             c=self.next_char(s[i],int(s[i+1]))
             ans+=s[i] + c
            else:
                ans+=s[i]
        return ans
            
        