# class Solution:
#     def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
#         ans=x
#         while ans<100: 
#          if ans>=70: 
#           if slowRate<=t:
#             t=t-slowRate
#             ans+=1
#           else:
#             break
#          else:
#             if fastRate<=t:
#              t=t-fastRate
#              ans+=1
#             else:
#              break
#         return ans

class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        ans = x

        while ans < 100:
            if ans < 70 and t >= fastRate:
                t -= fastRate
                ans += 1

            elif ans >= 70 and t >= slowRate:
                t -= slowRate
                ans += 1

            else:
                break

        return ans

        