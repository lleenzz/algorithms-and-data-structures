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

    int second_max() {
        Node* node = root;
        Node* parent = nullptr;

        while (node->right != nullptr) {
            parent = node;
            node = node->right;
        }

        if (node->left != nullptr) {
            node = node->left;

            while (node->right != nullptr) {
                node = node->right;
            }

            return node->data;
        }

        return parent->data;
    }
};

int main() {
    BinarySearchTree tree;

    int x;
    while (cin >> x && x != 0) {
        tree.insert(x);
    }

    cout << tree.second_max();

    return 0;
}
