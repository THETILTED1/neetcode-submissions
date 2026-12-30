class Solution {
public:
    double findMedianSortedArrays(vector<int>& nums1, vector<int>& nums2) {
        if (nums1.size() < nums2.size())
            swap(nums1, nums2);
        
        int m1 = nums1.size();
        int m2 = nums2.size();

        int target = (m1 + m2) / 2;
        int l = 0, r = m1;
        int m, c;
        while (l < r){
            m = l + (r - l) / 2;
            auto it = upper_bound(nums2.begin(), nums2.end(), nums1[m]);
            c = it - nums2.begin();
            if (m + c + 1 > target)
                r = m;
            else
                l = m + 1;
        }

        int j = target - r;
        if ((m1 + m2) & 1)
            return min(r < m1 ? nums1[r] : INT_MAX, j < m2 ? nums2[j] : INT_MAX);

        int u = max(r > 0 ? nums1[r - 1] : INT_MIN, j > 0 and j - 1 < m2 ? nums2[j - 1] : INT_MIN);
        int v = min(r < m1 ? nums1[r] : INT_MAX, j < m2 ? nums2[j] : INT_MAX);      
        
        return (u + v) / 2.0;

    }
};
