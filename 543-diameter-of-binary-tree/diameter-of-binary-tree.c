int max(int a, int b) {
    return a > b ? a : b;
}

int height(struct TreeNode* root, int *diameter) {

    if(root == NULL)
        return 0;

    int left = height(root->left, diameter);
    int right = height(root->right, diameter);

    int current = left + right;

    if(current > *diameter) {
        *diameter = current;
    }

    return max(left, right) + 1;
}

int diameterOfBinaryTree(struct TreeNode* root) {

    int diameter = 0;

    height(root, &diameter);

    return diameter;
}