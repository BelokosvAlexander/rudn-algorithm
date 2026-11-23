import unittest

from algorithms.avl_tree import AVLTree


def heights_bst_ok(tree):
    root = tree._root
    valid = True

    def check(node, lo, hi):
        nonlocal valid
        if node is None:
            return 0
        if lo is not None and node.key <= lo:
            valid = False
        if hi is not None and node.key >= hi:
            valid = False
        left_h = check(node.left, lo, node.key)
        right_h = check(node.right, node.key, hi)
        if abs(left_h - right_h) > 1:
            valid = False
        expected = 1 + max(left_h, right_h)
        if node.height != expected:
            valid = False
        return expected

    check(root, None, None)
    return valid


class TestAVLTree(unittest.TestCase):
    def test_search(self):
        tree = AVLTree()
        self.assertEqual(tree.inorder(), [])
        self.assertFalse(tree.search(10))
        tree.delete(10)
        self.assertEqual(tree.inorder(), [])
        for key in (20, 10, 30, 5, 15, 25, 35):
            tree.insert(key)
        for key in (20, 10, 30, 5, 15, 25, 35):
            self.assertTrue(tree.search(key))
        for key in (0, 7, 18, 33, 100):
            self.assertFalse(tree.search(key))

    def test_left_left_rotation(self):
        tree = AVLTree()
        for key in (30, 20, 10):
            tree.insert(key)
        self.assertEqual(tree.inorder(), [10, 20, 30])
        self.assertEqual(tree._root.key, 20)
        self.assertTrue(heights_bst_ok(tree))

    def test_right_right_rotation(self):
        tree = AVLTree()
        for key in (10, 20, 30):
            tree.insert(key)
        self.assertEqual(tree.inorder(), [10, 20, 30])
        self.assertEqual(tree._root.key, 20)
        self.assertTrue(heights_bst_ok(tree))

    def test_left_right_rotation(self):
        tree = AVLTree()
        for key in (30, 10, 20):
            tree.insert(key)
        self.assertEqual(tree.inorder(), [10, 20, 30])
        self.assertEqual(tree._root.key, 20)
        self.assertTrue(heights_bst_ok(tree))

    def test_right_left_rotation(self):
        tree = AVLTree()
        for key in (10, 30, 20):
            tree.insert(key)
        self.assertEqual(tree.inorder(), [10, 20, 30])
        self.assertEqual(tree._root.key, 20)
        self.assertTrue(heights_bst_ok(tree))

    def test_delete_leaf(self):
        tree = AVLTree()
        for key in (20, 10, 30, 5):
            tree.insert(key)
        tree.delete(5)
        self.assertEqual(tree.inorder(), [10, 20, 30])
        self.assertFalse(tree.search(5))
        self.assertTrue(heights_bst_ok(tree))

    def test_delete_node_with_one_child(self):
        tree = AVLTree()
        for key in (20, 10, 30, 5):
            tree.insert(key)
        tree.delete(10)
        self.assertEqual(tree.inorder(), [5, 20, 30])
        self.assertFalse(tree.search(10))
        self.assertTrue(tree.search(5))
        self.assertTrue(heights_bst_ok(tree))

    def test_delete_node_with_two_children(self):
        tree = AVLTree()
        for key in (20, 10, 30, 5, 15, 25, 35):
            tree.insert(key)
        tree.delete(20)
        self.assertEqual(tree.inorder(), [5, 10, 15, 25, 30, 35])
        self.assertFalse(tree.search(20))
        self.assertTrue(heights_bst_ok(tree))

    def test_inorder_sorted(self):
        tree = AVLTree()
        keys = [7, 3, 9, 1, 5, 8, 2, 6, 4, 0]
        for key in keys:
            tree.insert(key)
        self.assertEqual(tree.inorder(), sorted(keys))
        self.assertTrue(heights_bst_ok(tree))

    def test_no_duplicates_and_delete_missing(self):
        tree = AVLTree()
        for key in (10, 10, 20, 10, 30, 20):
            tree.insert(key)
        self.assertEqual(tree.inorder(), [10, 20, 30])
        tree.delete(99)
        self.assertEqual(tree.inorder(), [10, 20, 30])
        self.assertTrue(heights_bst_ok(tree))


if __name__ == "__main__":
    unittest.main()
