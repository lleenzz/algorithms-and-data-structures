#include <iostream>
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

    Node* _insert(Node* node, int key) {
        if (node == nullptr) {
            return new Node(key);
        }

        if (key < node->data) {
            node->left = _insert(node->left, key);
        }

        if (key > node->data) {
            node->right = _insert(node->right, key);
        }

        return node;
    }

public:
    BinarySearchTree() {
        root = nullptr;
    }

    void insert(int key) {
        root = _insert(root, key);
    }

    void leaf(Node* node) {
        if (node == nullptr) {
            return;
        }

        leaf(node->left);

        if (node->left == nullptr && node->right == nullptr) {
            cout << node->data << " ";
            return;
        }

        leaf(node->right);
    }

    void print_leaves() {
        leaf(root);
    }
};

int main() {
    BinarySearchTree tree;

    int x;
    while (cin >> x && x != 0) {
        tree.insert(x);
    }

    tree.print_leaves();

    return 0;
}
