#include <iostream>
#include <algorithm>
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

    int _height(Node* node) {
        if (node == nullptr) {
            return 0;
        }

        return 1 + max(_height(node->left), _height(node->right));
    }

public:
    BinarySearchTree() {
        root = nullptr;
    }

    void insert(int key) {
        root = _insert(root, key);
    }

    int height() {
        return _height(root);
    }
};

int main() {
    BinarySearchTree tree;

    int x;
    while (cin >> x && x != 0) {
        tree.insert(x);
    }

    cout << tree.height() << endl;

    return 0;
}
