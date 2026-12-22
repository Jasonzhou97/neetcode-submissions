class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        window = set()
        l,r = 0,0
        maxlen = 0

        while r<len(s):
            right = s[r]
            while right in window:
                window.remove(s[l])
                l+=1
            
            window.add(right)
            maxlen = max(maxlen,r-l+1)
            r+=1
        
        return maxlen