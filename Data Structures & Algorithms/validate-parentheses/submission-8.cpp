class Solution {
public:
    bool isValid(string s) {
        unordered_map<char, char> pairs = {{'}', '{'}, {')', '('}, {']', '['}};

        stack<char> seen;

        for (char c : s){
            if (pairs.count(c)){
                if (seen.empty() || seen.top()!=pairs[c]) return false;
                seen.pop();  
            } 
            else{
                    seen.push(c);
            } 
            
        }

        return seen.empty();
    }
};
