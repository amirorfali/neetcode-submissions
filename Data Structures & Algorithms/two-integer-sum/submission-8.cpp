class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        map<int, int> s; 
        for (int i=0; i<nums.size(); i++){
            int dif=target-nums[i];
            if (s.contains(dif)){
                return {s[dif], i};
            }
            else{
                s[nums[i]]=i;
            }
        }

    }
};
