import re

def insert_spaces(text):
    
    pattern = r'(?=[A-Z])'
    
    result = re.sub(pattern, ' ', text)
    
    return result.strip()


test_inputs = [
    "InsertSpacesBetweenWords",
    "camelCaseExample",
    "PythonIsAwesome",
    "MyFEDisplay"
]

for item in test_inputs:
    print(f"Original: {item:25} -> Result: {insert_spaces(item)}")