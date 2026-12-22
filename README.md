# lowest-common-ancestor-bst

Lowest common ancestor of two nodes in a binary search tree, built
entirely from scratch by exploiting the BST ordering property - a
single O(height) downward pass, no ancestor-path bookkeeping
needed at all.

## Decisions worth knowing

- **The BST ordering property alone decides which way to go at
  each step**: if both targets are less than the current node's
  value, the LCA must be in the left subtree; if both are greater,
  the right subtree. The moment that stops being true, the current
  node is exactly the point where the two targets' paths from the
  root diverge - which is the definition of their lowest common
  ancestor.
- **No general binary-tree LCA algorithm (ancestor-path recording,
  set intersection, or a recursive "found in left/right subtree"
  check) is needed at all** - that machinery exists for trees
  without ordering information, where you genuinely can't tell
  which subtree a target lives in without searching both. A BST's
  ordering makes the search itself one-directional at every step.
- **This runs as a simple iterative loop, not recursion** - there's
  no need to unwind a call stack to combine results from two
  subtrees (as a general-tree LCA would), since only one subtree is
  ever explored at each step.

## Usage

```python
from lowest_common_ancestor_bst import BSTNode, lowest_common_ancestor

# A BST built by inserting 6, 2, 8, 0, 4, 7, 9, 3, 5 in order
lowest_common_ancestor(tree, 3, 5)  # 4
lowest_common_ancestor(tree, 2, 8)  # 6 (the root)
```

## Tests

`pytest` (5 tests) plus an end-to-end demo: a file-size-index
bucket-lookup scenario, the classic cases (crossing the root, one
node ancestor of the other, a node with itself), and 100 random
BSTs matched against an independent ancestor-path-intersection
reference.

- `test_many_random_bsts_match_an_ancestor_path_intersection` is
  the strongest available correctness check - confirming the
  single-pass "both less, both greater, or split here" logic
  always finds the exact divergence point, verified against
  literally computing both full ancestor paths and intersecting
  them.

## Known limitations

- Assumes both `p` and `q` actually exist in the tree; if either
  is missing, the function may return an incorrect split point
  (found by following the search path that value *would* take)
  rather than raising a clear error, since no explicit membership
  check is performed before the search.
- Assumes `root` is a genuine, correctly-ordered BST; an
  improperly-ordered tree passed in would silently produce
  meaningless results rather than being detected as invalid.
