class Solution:
    def isPalindrome(self, s: str) -> bool:
        sl = s.lower()
        l = 0
        r = len(s) - 1
        
        while r > l:
            print(l,r)
            while l < r and not sl[r].isalnum():
                r -=1 
            while l < r and not sl[l].isalnum():
                l += 1
            if sl[l] == sl[r]:
                l += 1
                r -= 1
            else:
                return False
        return True