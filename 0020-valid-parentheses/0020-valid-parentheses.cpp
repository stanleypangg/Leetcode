class Solution {
public:
    bool isValid(string s) {
        const std::unordered_map<char, char> pairs = {
            {')', '('},
            {']', '['},
            {'}', '{'},
        };
        std::string st;

        for (char c : s) {
            const auto lt = pairs.find(c);
            if (lt == pairs.end()) {
                st.push_back(c);
            } else if (st.empty() || st.back() != lt->second) {
                return false;
            } else {
                st.pop_back();
            }
        }
        
        return st.empty();
    }
};