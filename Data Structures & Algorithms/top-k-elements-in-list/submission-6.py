class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        vals=defaultdict(list)

        for i in range(len(nums)):
            vals[nums[i]]=vals.get(nums[i], 0)+1

        buckets=[[] for _ in range(len(nums)+1)]

        for key, val in vals.items():
            buckets[val].append(key)

        ans=[]

        for i in range(len(nums), 0 , -1):
            for num in buckets[i]:
                ans.append(num)
                if len(ans)==k:
                    return ans



        
        
