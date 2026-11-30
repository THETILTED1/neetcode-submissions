class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        unordered_map<int, int> cts{};
        for (int n : nums)
            cts[n]++;
        vector<pair<int, int>> has{};
        for (auto [k, v] : cts)
            has.emplace_back(v, k);
        sort(has.rbegin(), has.rend());
        vector<int> res(k);
        for (int i = 0; i < k; i++)
            res[i] = has[i].second;
        return res;
    }
};
