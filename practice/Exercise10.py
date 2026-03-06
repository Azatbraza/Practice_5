import re

def camel_to_snake(text):
    
    str1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text)
    
    
    result = re.sub('([a-z0-9])([A-Z])', r'\1_\2', str1).lower()
    
    return result


test_inputs = [
    "CamelCase",
    "camelCaseExample",
    "getHTTPResponse",
    "simple",
    "ThisIsATest"
]

for item in test_inputs:
    print(f"Camel: {item:20} -> Snake: {camel_to_snake(item)}")