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

public:
    BinarySearchTree() {
        root = nullptr;
    }

    void insert(int key) {
        root = insert(root, key);
    }

    void branches(Node* node) {
        if (node == nullptr) {
            return;
        }

        branches(node->left);

        if ((node->left != nullptr && node->right == nullptr) ||
            (node->left == nullptr && node->right != nullptr)) {
            cout << node->data << " ";
        }

        branches(node->right);
    }

    void print_branches() {
        branches(root);
    }
};

int main() {
    BinarySearchTree tree;

    int x;
    while (cin >> x && x != 0) {
        tree.insert(x);
    }

    tree.print_branches();

    return 0;
}
