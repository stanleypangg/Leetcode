class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        std::unordered_map<std::string, std::vector<std::string>> groups;
        for (const auto& word : strs) {
            std::array<int, 26> count{};
            for (const char c : word) count[c - 'a']++;
            std::string key;
            for (int x : count) {
                key += std::to_string(x);
                key += '#';
            }
            groups[key].push_back(word);
        }
        std::vector<std::vector<std::string>> res;
        res.reserve(groups.size());
        for (auto& [key, group] : groups) res.push_back(std::move(group));
        return res;
    }
};