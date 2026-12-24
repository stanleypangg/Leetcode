class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        const std::size_t n = nums.size();
        std::vector<int> res(n, 1);

        int pre = 1;
        for (std::size_t i = 0; i < n; i++) {
            res[i] *= pre;
            pre *= nums[i];
        }

        int post = 1;
        for (int i = static_cast<int>(nums.size()) - 1; i >= 0; --i) {
            res[i] *= post;
            post *= nums[i];
        }

        return res;
    }
};