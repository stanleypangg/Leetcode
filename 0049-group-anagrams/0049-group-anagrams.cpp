class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        std::unordered_map<std::string, std::vector<std::string>> groups;
        for (const auto& word : strs) {
            std::string key = word;
            std::sort(key.begin(), key.end());
            groups[key].push_back(word);
        }
        std::vector<std::vector<std::string>> res;
        for (const auto& [key, group] : groups) res.push_back(group);
        return res;
    }
};