from src.file_reader import read_target

# Test 1: single valid file
print("=== Test 1: Single valid file ===")
result = read_target("src/file_reader.py")
print(result.keys())

# Test 2: directory with mixed files
print("\n=== Test 2: Directory ===")
result = read_target("src/")
print(result.keys())


# Test 3: invalid path
print("\n=== Test 3: Invalid path ===")
try:
    result = read_target("nonexistent/path")
except FileNotFoundError as e:
    print(f"Caught expected error: {e}")

# Test 4: directory with no code files
print("\n=== Test 4: Directory with no code files ===")
try:
    result = read_target("output/")
except ValueError as e:
    print(f"Caught expected error: {e}")

# Test 5: valid file but disallowed extension
print("\n=== Test 5: Disallowed extension ===")
try:
    result = read_target("README.md")
except ValueError as e:
    print(f"Caught expected error: {e}")

