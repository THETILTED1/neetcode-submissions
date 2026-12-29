class Solution {
public:
    int characterReplacement(string s, int k) {
        array<int, 26> cts{};
        int res = 0;
        int l = 0;
        for (int r = 0; r < s.size(); r++){
            cts[s[r] - 'A']++;
            while (r - l + 1 - *max_element(cts.begin(), cts.end()) > k){
                cts[s[l] - 'A']--;
                l++;
            }
            res = max(r - l + 1, res);
        }
        return res;
    }
};
