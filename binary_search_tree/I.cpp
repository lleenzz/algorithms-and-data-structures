#include <iostream>
#include <algorithm>
#include <cmath>
using namespace std;

class Node {
public:
    int data;
    Node* left;
    Node* right;

    Node(int value) {
        data = value;
        left = nullptr;
        right = nullptr;
    }
};

class BinarySearchTree {
private:
    Node* root;

    Node* insert(Node* node, int key) {
        if (node == nullptr) {
            return new Node(key);
        }

        if (key < node->data) {
            node->left = insert(node->left, key);
        }

        if (key > node->data) {
            node->right = insert(node->right, key);
        }

        return node;
    }

    int height(Node* node) {
        if (node == nullptr) {
            return 0;
        }

        return 1 + max(height(node->left), height(node->right));
    }

    bool is_balanced(Node* node) {
        if (node == nullptr) {
            return true;
        }

        int left_height = height(node->left);
        int right_height = height(node->right);

        if (abs(left_height - right_height) > 1) {
            return false;
        }

        return is_balanced(node->left) && is_balanced(node->right);
    }

public:
    BinarySearchTree() {
        root = nullptr;
    }

    void insert(int key) {
        root = insert(root, key);
    }

    bool is_balanced() {
        return is_balanced(root);
    }
};

int main() {
    BinarySearchTree tree;

    int x;
    while (cin >> x && x != 0) {
        tree.insert(x);
    }

    cout << (tree.is_balanced() ? "YES" : "NO");

    return 0;
}
