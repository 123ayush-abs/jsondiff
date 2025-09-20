import hashlib
import json

# helper function to get a consistent hash for any JSON object
def get_hash(node):
   
    # Convert a JSON object (dict/list/value) into a canonical string and hash it.
    # This helps us quickly check if two subtrees are identical.
    return hashlib.md5(json.dumps(node, sort_keys=True).encode()).hexdigest()

def compare_json(original_json, updated_json):
 
    # Compare two JSON objects and print the differences.
    # Uses iterative DFS traversal + hashing optimization.
   
    # stack holds tuples of (path, old_value, new_value)
    stack = [("", original_json, updated_json)]
    while stack:
        path, old_value, new_value = stack.pop()

        # If both are dict or list, try hashing first (optimization)
        if isinstance(old_value, (dict, list)) and isinstance(new_value, (dict, list)):
            if get_hash(old_value) == get_hash(new_value):
                # hashes match → subtree is same then skip
                continue

        # case 1: both are dict  go through all keys
        if isinstance(old_value, dict) and isinstance(new_value, dict):
            all_keys = set(old_value.keys()) | set(new_value.keys())
            for key in all_keys:
                new_path = f"{path}.{key}" if path else key
                stack.append((new_path, old_value.get(key), new_value.get(key)))

        # case 2: both are list go through indexes
        elif isinstance(old_value, list) and isinstance(new_value, list):
            max_len = max(len(old_value), len(new_value))
            for i in range(max_len):
                new_path = f"{path}[{i}]"
                old_item = old_value[i] if i < len(old_value) else None
                new_item = new_value[i] if i < len(new_value) else None
                stack.append((new_path, old_item, new_item))

        # case 3: one side is None  means key added/removed
        elif old_value is None and new_value is not None:
            print(f"Added at {path}: {new_value}")
        elif old_value is not None and new_value is None:
            print(f"Removed at {path}: {old_value}")

        # case 4: leaf node comparison
        else:
            if old_value != new_value:
                print(f"Changed at {path}: {old_value} → {new_value}")
