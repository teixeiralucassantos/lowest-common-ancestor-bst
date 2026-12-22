import random

from lowest_common_ancestor_bst import BSTNode, lowest_common_ancestor


def _insert(root, value):
    if root is None:
        return BSTNode(value)
    if value < root.value:
        root.left = _insert(root.left, value)
    elif value > root.value:
        root.right = _insert(root.right, value)
    return root


def _ancestors(root, target):
    path = []
    node = root
    while node is not None:
        path.append(node.value)
        if target == node.value:
            return path
        node = node.left if target < node.value else node.right
    return None


def _brute_force_lca(root, p, q):
    p_ancestors = set(_ancestors(root, p))
    for value in reversed(_ancestors(root, q)):
        if value in p_ancestors:
            return value
    return None


def _build(values):
    tree = None
    for v in values:
        tree = _insert(tree, v)
    return tree


class TestKnownExamples:
    def setup_method(self):
        self.tree = _build([6, 2, 8, 0, 4, 7, 9, 3, 5])

    def test_lca_across_the_root(self):
        assert lowest_common_ancestor(self.tree, 2, 8) == 6

    def test_lca_where_one_node_is_an_ancestor_of_the_other(self):
        assert lowest_common_ancestor(self.tree, 2, 4) == 2

    def test_lca_deep_in_a_subtree(self):
        assert lowest_common_ancestor(self.tree, 3, 5) == 4

    def test_lca_of_a_node_with_itself(self):
        assert lowest_common_ancestor(self.tree, 0, 0) == 0


class TestRandomStressAgainstBruteForce:
    def test_many_random_bsts_match_an_ancestor_path_intersection(self):
        """The core correctness property: the ordering-based
        single downward pass must find the same lowest common
        ancestor as an independent brute-force approach (computing
        each target's full ancestor path from the root, then
        finding the deepest value common to both) - confirming the
        "both less, both greater, or split here" logic correctly
        identifies the exact point of divergence."""
        rng = random.Random(1)
        for _ in range(100):
            values = list({rng.randint(0, 200) for _ in range(rng.randint(2, 30))})
            tree = _build(values)
            p, q = rng.sample(values, 2) if len(values) >= 2 else (values[0], values[0])
            assert lowest_common_ancestor(tree, p, q) == _brute_force_lca(tree, p, q)
