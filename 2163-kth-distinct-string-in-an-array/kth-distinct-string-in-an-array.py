class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n=len(arr)
        freq={}
        for i in range(n):
            if arr[i] in freq:
             freq[arr[i]]+=1
            else:
                freq[arr[i]]=1
        for key,value in freq.items():
            if value==1:
                k=k-1
                if k==0:
                 return key
            else:
                continue
        return ''
        