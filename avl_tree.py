import random
import time
class Node:
    def __init__(self, key):
        self.key = key
        self.right = None
        self.left = None
        self.height = 1
class AVLTree:
    def __init__(self):
        self.root = None
    def get_height(self, node):
        return node.height if node else 0
    def height(self):
        return self.get_height(self.root)
    def insert(self, key):
        self.root = self._insert(self.root, key)
    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key > node.key:
            node.right = self._insert(node.right, key)
        elif key < node.key:
            node.left = self._insert(node.left, key)
        else:
            return node
        self.update_height(node)
        return self.balance(node)
    def update_height(self, node):
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))
    def get_balance(self, node):
        return self.get_height(node.right) - self.get_height(node.left) if node else 0
    def rotate_right(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        self.update_height(y)
        self.update_height(x)
        return x
    def rotate_left(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        self.update_height(x)
        self.update_height(y)
        return y
    def balance(self, node):
        balance = self.get_balance(node)
        if balance < -1:
            if self.get_balance(node.left) <= 0:
                return self.rotate_right(node)
            else:
                node.left = self.rotate_left(node.left)
                return self.rotate_right(node)
        if balance > 1:
            if self.get_balance(node.right) >= 0:
                return self.rotate_left(node)
            else:
                node.right = self.rotate_right(node.right)
                return self.rotate_left(node)
        return node
    def _in_order(self):
        ans = []
        self.in_order(self.root, ans)
        return ans
    def in_order(self, root, ans):
        if root:
            self.in_order(root.left, ans)
            ans.append(root.key)
            self.in_order(root.right, ans)
    def delete(self, key):
        if self.root is None:
            return
        self.root = self.deleting(self.root, key)
    def deleting(self, root, key):
        if root is None:
            return root
        if root.key > key:
            root.left = self.deleting(root.left, key)
        elif root.key < key:
            root.right = self.deleting(root.right, key)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            temp = self.find_min(root.right)
            root.key = temp.key  # исправлено
            root.right = self.deleting(root.right, temp.key)
        self.update_height(root)
        return self.balance(root)
    def find_min(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current
    def search(self, key):
        return self.searching(self.root, key)
    def searching(self, node, key):
        if node is None or node.key == key:
            return node
        if key > node.key:
            return self.searching(node.right, key)
        return self.searching(node.left, key)