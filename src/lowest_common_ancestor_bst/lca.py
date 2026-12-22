"""Lowest common ancestor of two nodes in a binary search tree,
built from scratch by exploiting the BST ordering property
directly - no general-tree ancestor-path bookkeeping is needed at
all, since the BST property alone tells you, at every node, which
direction both targets must lie in."""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["BSTNode", "lowest_common_ancestor", "LCAError"]


@dataclass
class BSTNode:
    value: int
    left: "BSTNode | None" = None
    right: "BSTNode | None" = None


class LCAError(ValueError):
    pass


def lowest_common_ancestor(root: BSTNode, p: int, q: int) -> int:
    """Returns the value of the lowest common ancestor of the
    nodes holding values `p` and `q` in the BST rooted at `root`.

    Starting at the root, if both `p` and `q` are less than the
    current node's value, the LCA must be somewhere in the left
    subtree (both targets are too small to be at or below this
    node in the "ancestor" sense); symmetrically for both greater.
    The moment this is no longer true - one target is less than or
    equal and the other is greater than or equal to the current
    node's value, which includes the current node itself matching
    one of them - the current node is exactly the split point
    where the two targets' paths from the root diverge, which is
    the definition of their lowest common ancestor. No explicit
    path-recording or set-intersection is ever needed, since the
    BST ordering directly indicates which way to go at each step.
    """
    node: BSTNode | None = root
    while node is not None:
        if p < node.value and q < node.value:
            node = node.left
        elif p > node.value and q > node.value:
            node = node.right
        else:
            return node.value

    raise LCAError("fell off the tree without finding a split point")
