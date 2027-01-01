/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    void serialize(TreeNode* root, vector<int>& res){
        if (!root){
            res.push_back(INT_MAX);
            return;
        }
        res.push_back(root->val);
        serialize(root->left, res);
        serialize(root->right, res);
    }
    bool isSubtree(TreeNode* root, TreeNode* subRoot) {
        vector<int> a{}, b{};
        serialize(root, a);
        serialize(subRoot, b);

        int n = b.size();
        vector<int> lps(n, 0);
        for (int i = 1, j = 0; i < n; i++){
            while (j > 0 and b[i] != b[j])
                j = lps[j - 1];
            
            if (b[i] == b[j])
                j++;

            lps[i] = j;
        }
        for (int i = 0, j = 0; i < a.size(); i++){
            while (j > 0 and a[i] != b[j])
                j = lps[j - 1];
            
            if (a[i] == b[j])
                j++;
            
            if (j == n)
                return true;
        }

        return false;
    }
};
