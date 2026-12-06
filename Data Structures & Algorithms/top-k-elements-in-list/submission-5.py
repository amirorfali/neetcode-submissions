class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        vals=defaultdict(list)
        nums=sorted(nums)

        for i in range(len(nums)):
            vals[nums[i]]=vals.get(nums[i], 0)+1

        
        sortVals = sorted(vals, key=vals.get, reverse=True)
        ans=[]
        for i in range(k):
            ans.append(sortVals[i])
        
        return ans

         

        
                
        
            