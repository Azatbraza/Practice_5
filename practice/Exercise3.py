import re


def find_sequences(text):

    pattern = r'[a-z]+_[a-z]+'

    matches = re.findall(pattern, text)

    return matches


test_inputs = [
    "hello_world",
    "This_is_a_Test",
    "python_regex_is_cool",
    "no_underscore",
    "UPPER_case",
    "joined_word"
]

for item in test_inputs:
    result = find_sequences(item)
    print(f"Input: '{item}' -> Matches: {result}")
