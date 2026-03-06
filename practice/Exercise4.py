import re

def find_title_sequences(text):
    
    pattern = r'[A-Z][a-z]+'
    
    
    return re.findall(pattern, text)


test_inputs = [
    "Hello World",
    "PYTHON is Great",
    "Abc Def Ghij",
    "apple Orange Banana",
    "A",
    "Ab"
]

for text in test_inputs:
    matches = find_title_sequences(text)
    print(f"Input: '{text}' -> Found: {matches}")