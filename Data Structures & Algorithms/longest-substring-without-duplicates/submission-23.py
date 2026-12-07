class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l, r=0, 1
        ans=1
        seen=set()

        if s=='': return 0

        while r<len(s):
            
            seen.add(s[l])

            while s[r] in seen:
                seen.discard(s[l])
                l+=1
            
            
            seen.add(s[r])
            r+=1
            ans=max(ans, r-l)

        print(seen)       
        return ans




