
######################################Tryingggggggg##############################


# class Solution:
#     def isPrefixString(self, s: str, words: list[str]) -> bool:
#         n=len(s)
#         m=len(words)
#         w=""
#         for i in range(m):
#             w+=words[i]
            
#         m1=len(w)
#         first=0
#         sec=0
#         check=True
#         while sec<m1 and first<n :
        
#             if  w[sec] != s[first]:
#                 check=False
#                 break
#             else:
#                 first+=1
#                 sec+=1
#         if check and first==n:
#             return True
#         else:
#             return False
        

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        w=""
        n=len(words)
        for i in range(n):
            w+=words[i]
            if len(w) > len(s):
             return False
            if s==w:
             return True
        return False
        