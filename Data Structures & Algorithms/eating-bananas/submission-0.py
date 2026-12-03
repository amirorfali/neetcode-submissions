class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi= 1, max(piles)
        ans=hi

        while lo<=hi:
            hrs=0
            k=(lo+hi)//2

            for p in piles:
                hrs+=math.ceil(p/k)
                
            if hrs<=h:
                ans=k
                hi=k-1
            else:
                lo=k+1


        return ans
                

                    
