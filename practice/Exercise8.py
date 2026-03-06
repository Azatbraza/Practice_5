import re

def split_at_uppercase(text):
    
    pattern = r'(?=[A-Z])'
    
   
    result = re.split(pattern, text)
    
   
    return [word for word in result if word]


test_inputs = [
    "SplitThisString",
    "camelCaseExample",
    "Simple",
    "KeepITTogether"
]

for item in test_inputs:
    print(f"Input: {item:20} -> Output: {split_at_uppercase(item)}")