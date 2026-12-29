# class Solution:
#     @staticmethod
#     def contains(windowfreq, tfreq):
#         for ch in tfreq:
#             if windowfreq.get(ch, 0) < tfreq[ch]:
#                 return False
#         return True

#     def minWindow(self, s: str, t: str) -> str:
#         # naive approcah
#         tfreq = {}
#         for i in t:
#             tfreq[i] = tfreq.get(i,0) + 1
#         e = 0
#         minlen = len(s)
#         res = ""
        
#         for e in range(len(s)):
#             startindex = e
#             windowfreq = {}
#             for f in range(e,len(s)):
#                 # a valid window is the one which has all tfreq required
#                 windowfreq[s[f]] = windowfreq.get(s[f],0) +1
#                 # now once u have freq compare freqs
#                 if self.contains(windowfreq, tfreq) == True:
#                     window_len = f- e+1
#                     if window_len < minlen:
#                         minlen = window_len
#                         res = s[startindex:f+1]
#                         break
#                     elif window_len == minlen:
#                         res= s
#         return res


# class Solution:
#     def minWindow(self, s: str, t: str) -> str:
#         if not s or not t or len(s) < len(t):
#             return ""

#         tfreq = {}
#         for ch in t:
#             tfreq[ch] = tfreq.get(ch, 0) + 1

#         minlen = float("inf")
#         res = ""

#         for e in range(len(s)):
#             windowfreq = {}
#             formed = 0
#             required = len(tfreq)

#             for f in range(e, len(s)):
#                 ch = s[f]

#                 # Track only characters required in t
#                 if ch in tfreq:
#                     windowfreq[ch] = windowfreq.get(ch, 0) + 1

#                     # A character becomes satisfied
#                     if windowfreq[ch] == tfreq[ch]:
#                         formed += 1

#                 # All required character frequencies are satisfied
#                 if formed == required:
#                     window_len = f - e + 1

#                     if window_len < minlen:
#                         minlen = window_len
#                         res = s[e:f + 1]

#                     # No need to expand this starting position further
#                     break

#         return res

#optimized approach
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need= {}
        for i in t:
            need[i] = need.get(i,0)+1
        required = len(need)
        right = 0
        window = {}
        formed = 0
        left=0

        start = 0
        minlen = float("inf")

        while right < len(s):
            # when window is valid ? when windlow_len has need adn when required is formed
            char= s[right]

            window[char] = window.get(char,0) + 1

            if char in need and window[char] == need[char]:
                formed +=1
            
            while required == formed:
                windowlen =  right - left + 1
                if windowlen < minlen:
                    minlen = windowlen
                    start = left
            
                #remove left
                char = s[left]
                window[char] -= 1
                # now check - after char is removed , it shd also removre from formed so that we can continnue reading 
                if char in need and window[char] < need[char]:
                    formed -=1
                left+=1
            right +=1
        
        
        if minlen == float("inf"):
            return ""
        return s[start:start+minlen]






