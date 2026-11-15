#include <iostream>
using namespace std;

class Node {
public:
    int data;
    int count;
    Node* left;
    Node* right;

    Node(int value) {
        data = value;
        count = 1;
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
        else if (key > node->data) {
            node->right = _insert(node->right, key);
        }
        else {
            node->count++;
        }

        return node;
    }

    void order_up(Node* node) {
        if (node == nullptr) {
            return;
        }

        order_up(node->left);
        cout << node->data << " " << node->count << endl;
        order_up(node->right);
    }

public:
    BinarySearchTree() {
        root = nullptr;
    }

    void insert(int key) {
        root = _insert(root, key);
    }

    void order_up() {
        order_up(root);
    }
};

int main() {
    BinarySearchTree tree;

    int x;
    while (cin >> x && x != 0) {
        tree.insert(x);
    }

    tree.order_up();

    return 0;
}
