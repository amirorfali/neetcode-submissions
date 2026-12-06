class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        ans=[]
        nums=sorted(nums)

        start=0
        i, j= start+1, len(nums)-1
        print(nums)

        while start<len(nums)-2:

            if nums[start]==nums[start-1] and start>0:
                start+=1
                i=start+1
                j=len(nums)-1
                continue
            
            while i<j:

                if nums[start]+nums[i]+nums[j]==0:
                    ans.append([nums[start], nums[i], nums[j]])
                    i+=1
                    j-=1
                    print(i)
                    while nums[i]==nums[i-1] and i<len(nums)-1: 
                        i+=1


                elif nums[start]+nums[i]+nums[j]>0:
                    j-=1

                else: i+=1
            
            start+=1
            i=start+1
            j=len(nums)-1
        
        return ans
            



