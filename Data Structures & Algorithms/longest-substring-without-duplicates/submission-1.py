# class Solution:
#     def lengthOfLongestSubstring(self, s: str) -> int:
#         # now we need a map to add basically few string so create empty set may be 
#         n = len(s)
#         seen = set()
#         max_len = set()
#         #if s[j] is in set already if not then 
#         for i in range(n):
#             if s[i] in seen:
#                 break

#             for j in range(i,n):
#                 seen.add(s[j])
#                 max_len = max(max_len, j - i + 1)
#         return max_len
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        seen = set()
        max_len = set()

        right = 0
        left = 0

        if s == "":
            return 0

        while right < n:
            if s[right] not in seen:
                seen.add(s[right])
                right +=1
                max_len.add(len(seen))
            elif s[right] in seen:
                seen.remove(s[left])
                left += 1
        
        return max(max_len)
            

            
        


        