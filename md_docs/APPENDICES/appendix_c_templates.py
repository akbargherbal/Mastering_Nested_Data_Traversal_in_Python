"""
Appendix C: Complete Code Examples
Reusable templates for common traversal tasks
"""

# ============================================================================
# 1. Generic Recursive Traversal Template
# ============================================================================

def traverse(node, condition=None, max_depth=None):
    """
    Generic recursive traversal template.
    Adapt get_children() and get_value() for your data structure.
    
    Args:
        node: Current node to traverse
        condition: Function that returns True for nodes to collect
        max_depth: Maximum depth to traverse (None = unlimited)
    
    Returns:
        List of collected values
    """
    def get_children(n):
        """ADAPT THIS: Return list of children for your structure."""
        # Files: return os.listdir(n) if os.path.isdir(n) else []
        # Dict: return n.values() if isinstance(n, dict) else []
        # HTML: return n.children if hasattr(n, 'children') else []
        # AST: return n.children if hasattr(n, 'children') else []
        if isinstance(n, dict):
            return n.values()
        elif isinstance(n, list):
            return n
        return []
    
    def get_value(n):
        """ADAPT THIS: Extract value to collect from node."""
        return n
    
    def should_collect(n):
        """Determine if this node should be collected."""
        if condition is None:
            return True
        return condition(n)
    
    # Main traversal logic
    results = []
    
    def _traverse(current, depth=0):
        # Check depth limit
        if max_depth is not None and depth > max_depth:
            return
        
        # Collect if condition matches
        if should_collect(current):
            results.append(get_value(current))
        
        # Recurse on children
        try:
            children = get_children(current)
            for child in children:
                _traverse(child, depth + 1)
        except (TypeError, AttributeError):
            # Node has no children or isn't iterable
            pass
    
    _traverse(node)
    return results


# ============================================================================
# 2. Structure Explorer
# ============================================================================

def explore_structure(obj, max_depth=3, _depth=0, _prefix=""):
    """
    Print the structure of nested data to understand it.
    Works with dicts, lists, objects with attributes.
    
    Usage:
        explore_structure(my_complex_data)
        explore_structure(api_response, max_depth=2)
    """
    if _depth > max_depth:
        print(f"{_prefix}... (max depth reached)")
        return
    
    indent = "  " * _depth
    obj_type = type(obj).__name__
    
    # Handle different types
    if isinstance(obj, dict):
        print(f"{_prefix}dict with {len(obj)} keys:")
        for key, value in list(obj.items())[:5]:  # Show first 5
            print(f"{indent}  '{key}': ", end="")
            explore_structure(value, max_depth, _depth + 1, indent + "    ")
        if len(obj) > 5:
            print(f"{indent}  ... ({len(obj) - 5} more keys)")
    
    elif isinstance(obj, list):
        print(f"{_prefix}list with {len(obj)} items:")
        if obj:
            print(f"{indent}  [0]: ", end="")
            explore_structure(obj[0], max_depth, _depth + 1, indent + "    ")
            if len(obj) > 1:
                print(f"{indent}  ... ({len(obj) - 1} more items)")
        else:
            print(f"{indent}  (empty)")
    
    elif isinstance(obj, str):
        preview = obj[:50] + "..." if len(obj) > 50 else obj
        print(f"{_prefix}str: {repr(preview)}")
    
    elif isinstance(obj, (int, float, bool, type(None))):
        print(f"{_prefix}{obj_type}: {obj}")
    
    else:
        # Object with attributes
        attrs = [a for a in dir(obj) if not a.startswith('_')]
        print(f"{_prefix}{obj_type} with attributes: {attrs[:5]}")
        if hasattr(obj, 'children'):
            children = getattr(obj, 'children', [])
            if children:
                print(f"{indent}  children ({len(children)} items)")


# ============================================================================
# 3. Path Tracker
# ============================================================================

class PathTracker:
    """
    Track paths during traversal to know where each item was found.
    
    Usage:
        tracker = PathTracker(data)
        for item, path in tracker.traverse():
            print(f"Found {item} at {path}")
    """
    
    def __init__(self, root):
        self.root = root
    
    def traverse(self, condition=None):
        """
        Traverse with path tracking.
        
        Yields:
            (value, path) tuples where path is a list of keys/indices
        """
        def _traverse(node, path):
            # Check if we should yield this node
            if condition is None or condition(node):
                yield (node, list(path))
            
            # Recurse based on type
            if isinstance(node, dict):
                for key, value in node.items():
                    yield from _traverse(value, path + [key])
            
            elif isinstance(node, list):
                for idx, item in enumerate(node):
                    yield from _traverse(item, path + [idx])
        
        yield from _traverse(self.root, [])
    
    def find_all_paths_to(self, target_value):
        """Find all paths that lead to a specific value."""
        paths = []
        for value, path in self.traverse():
            if value == target_value:
                paths.append(path)
        return paths
    
    def get_by_path(self, path):
        """Get value at specific path."""
        current = self.root
        for key in path:
            if isinstance(current, dict):
                current = current[key]
            elif isinstance(current, list):
                current = current[key]
            else:
                raise ValueError(f"Cannot navigate through {type(current)}")
        return current


# ============================================================================
# 4. Error-Resilient Traversal
# ============================================================================

class ResilientTraversal:
    """
    Traverse messy real-world data without crashing.
    Logs errors but continues traversal.
    
    Usage:
        traverser = ResilientTraversal()
        results = traverser.traverse(messy_data, lambda x: isinstance(x, str))
        if traverser.errors:
            print(f"Encountered {len(traverser.errors)} errors")
    """
    
    def __init__(self, log_errors=True):
        self.log_errors = log_errors
        self.errors = []
    
    def traverse(self, node, condition, max_depth=None):
        """
        Safely traverse structure, collecting items that match condition.
        
        Args:
            node: Root node
            condition: Function that returns True for items to collect
            max_depth: Maximum depth (None = unlimited)
        
        Returns:
            List of collected items
        """
        results = []
        
        def _traverse(current, path, depth):
            # Check depth limit
            if max_depth is not None and depth > max_depth:
                return
            
            # Try to evaluate condition
            try:
                if condition(current):
                    results.append(current)
            except Exception as e:
                self._log_error(f"Error checking condition at {path}: {e}")
            
            # Try to get children
            children = []
            try:
                if isinstance(current, dict):
                    children = [(k, v) for k, v in current.items()]
                elif isinstance(current, list):
                    children = [(i, v) for i, v in enumerate(current)]
                elif hasattr(current, 'children'):
                    children = [(i, c) for i, c in enumerate(current.children)]
            except Exception as e:
                self._log_error(f"Error getting children at {path}: {e}")
                return
            
            # Recurse on each child
            for key, child in children:
                try:
                    child_path = path + [str(key)]
                    _traverse(child, child_path, depth + 1)
                except Exception as e:
                    self._log_error(f"Error traversing {path + [str(key)]}: {e}")
        
        _traverse(node, [], 0)
        return results
    
    def _log_error(self, message):
        """Log an error for later inspection."""
        if self.log_errors:
            self.errors.append(message)


# ============================================================================
# 5. Generic Search Functions
# ============================================================================

def find_first(node, condition):
    """
    Find first node matching condition. Stops on first match.
    
    Args:
        node: Root node
        condition: Function that returns True for target
    
    Returns:
        First matching node or None
    """
    if condition(node):
        return node
    
    # Get children based on type
    children = []
    if isinstance(node, dict):
        children = node.values()
    elif isinstance(node, list):
        children = node
    elif hasattr(node, 'children'):
        children = node.children
    
    # Recurse on children
    for child in children:
        result = find_first(child, condition)
        if result is not None:
            return result
    
    return None


def find_all(node, condition):
    """
    Find all nodes matching condition.
    
    Args:
        node: Root node
        condition: Function that returns True for targets
    
    Returns:
        List of all matching nodes
    """
    results = []
    
    def _search(current):
        if condition(current):
            results.append(current)
        
        # Get children
        children = []
        if isinstance(current, dict):
            children = current.values()
        elif isinstance(current, list):
            children = current
        elif hasattr(current, 'children'):
            children = current.children
        
        # Recurse
        for child in children:
            _search(child)
    
    _search(node)
    return results


def find_path_to(node, condition):
    """
    Find path to first node matching condition.
    
    Returns:
        List of keys/indices from root to target, or None
    """
    def _search(current, path):
        if condition(current):
            return path
        
        # Get children with keys
        children = []
        if isinstance(current, dict):
            children = current.items()
        elif isinstance(current, list):
            children = enumerate(current)
        elif hasattr(current, 'children'):
            children = enumerate(current.children)
        
        # Recurse
        for key, child in children:
            result = _search(child, path + [key])
            if result is not None:
                return result
        
        return None
    
    return _search(node, [])


# ============================================================================
# 6. Context-Aware Traversal
# ============================================================================

class ContextTraversal:
    """
    Traverse while maintaining context (parent, siblings, ancestors).
    
    Usage:
        traverser = ContextTraversal(root)
        for node, context in traverser.traverse():
            print(f"Node: {node}")
            print(f"Parent: {context['parent']}")
            print(f"Depth: {context['depth']}")
    """
    
    def __init__(self, root):
        self.root = root
    
    def traverse(self):
        """
        Yield (node, context) tuples.
        
        Context dict contains:
            - parent: Parent node
            - depth: Depth in tree
            - index: Index among siblings
            - path: Path from root
            - ancestors: List of ancestor nodes
        """
        def _traverse(node, parent=None, depth=0, index=0, path=None, ancestors=None):
            if path is None:
                path = []
            if ancestors is None:
                ancestors = []
            
            # Build context
            context = {
                'parent': parent,
                'depth': depth,
                'index': index,
                'path': list(path),
                'ancestors': list(ancestors)
            }
            
            yield (node, context)
            
            # Get children
            children = []
            if isinstance(node, dict):
                children = [(k, v) for k, v in node.items()]
            elif isinstance(node, list):
                children = [(i, v) for i, v in enumerate(node)]
            elif hasattr(node, 'children'):
                children = [(i, c) for i, c in enumerate(node.children)]
            
            # Recurse with updated context
            for idx, (key, child) in enumerate(children):
                yield from _traverse(
                    child,
                    parent=node,
                    depth=depth + 1,
                    index=idx,
                    path=path + [key],
                    ancestors=ancestors + [node]
                )
        
        yield from _traverse(self.root)


# ============================================================================
# Example Usage
# ============================================================================

if __name__ == "__main__":
    # Example 1: Generic traversal on nested dict
    data = {
        'users': [
            {'name': 'Alice', 'age': 30},
            {'name': 'Bob', 'age': 25}
        ],
        'settings': {'theme': 'dark'}
    }
    
    print("=== Generic Traversal ===")
    strings = traverse(data, condition=lambda x: isinstance(x, str))
    print(f"All strings: {strings}")
    
    # Example 2: Explore structure
    print("\n=== Structure Explorer ===")
    explore_structure(data, max_depth=2)
    
    # Example 3: Path tracking
    print("\n=== Path Tracker ===")
    tracker = PathTracker(data)
    for value, path in tracker.traverse(lambda x: isinstance(x, str)):
        print(f"Found '{value}' at {' -> '.join(map(str, path))}")
    
    # Example 4: Find first
    print("\n=== Find First ===")
    result = find_first(data, lambda x: isinstance(x, dict) and 'name' in x)
    print(f"First user dict: {result}")
    
    # Example 5: Context-aware
    print("\n=== Context Traversal ===")
    traverser = ContextTraversal(data)
    for node, ctx in traverser.traverse():
        if isinstance(node, str):
            print(f"String '{node}' at depth {ctx['depth']}, path: {ctx['path']}")