
#include <iostream>
#include <string>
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

    int _next(Node* node, int x) {
        if (node == nullptr) {
            return -1;
        }

        if (node->data >= x) {
            int res = _next(node->left, x);

            if (res != -1) {
                return res;
            }

            return node->data;
        }

        return _next(node->right, x);
    }

public:
    BinarySearchTree() {
        root = nullptr;
    }

    void insert(int key) {
        root = _insert(root, key);
    }

    int next(int x) {
        return _next(root, x);
    }
};

int main() {
    BinarySearchTree tree;

    int n;
    cin >> n;

    int last = -1;
    bool prev = false;

    for (int i = 0; i < n; i++) {
        string op;
        int x;

        cin >> op >> x;

        if (op == "+") {
            if (prev && last != -1) {
                x = (x + last) % 1000000000;
            }

            tree.insert(x);
            prev = false;
        }

        else if (op == "?") {
            last = tree.next(x);
            cout << last << endl;
            prev = true;
        }
    }

    return 0;
}
