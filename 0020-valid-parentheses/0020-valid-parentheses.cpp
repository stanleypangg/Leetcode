class Solution {
public:
    bool isValid(string s) {
        const std::unordered_set<char> open{'(', '[', '{'};
        const std::unordered_map<char, char> pairs = {
            {')', '('},
            {']', '['},
            {'}', '{'},
        };
        std::string st;

        for (char c : s) {
            if (open.contains(c)) {
                st.push_back(c);
            } else if (st.empty() || st.back() != pairs.at(c)) {
                return false;
            } else {
                st.pop_back();
            }
        }
        
        return st.empty();
    }
};