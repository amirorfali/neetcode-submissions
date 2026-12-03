class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1

        while l < r:                    # stop when l and r meet
            mid = (l + r) // 2
            if nums[mid] > nums[r]:     # mid is before the drop
                l = mid + 1             # min is strictly right of mid
            else:                       # mid..r is sorted
                r = mid                 # min is mid or left of it

        return nums[l]                  # l == r → the minimum