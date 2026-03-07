# 1. 
def match_a_b0(s):
    pattern = r"ab*"
    if re.fullmatch(pattern,s):
        print("Match")
    else:
        print("Not match")
    

# 2. 
def match_a_b23(s):
    pattern = r"ab{2,3}"
    if re.fullmatch(pattern,s):
        print("Match")
    else:
        print("Not match")
    

# 3. 
def find_lowercase_underscore(s):
    pattern = r"[a-z]+_[a-z]+"
    result = re.findall(pattern, s)
    print(result)

# 4.
def find_capital_words(s):
    pattern = r"[A-Z][a-z]+"
    res =  re.findall(pattern, s)
    print(res)

# 5. 
def match_a_any_b(s):
    pattern = r"a.*b$"
    if re.match(pattern,s):
        print("Match")
    else:
        print("Not match")

# 6. 
def replace_symbols(s):
    res =  re.sub(r"[ ,\.]", ":", s)
    print(res)

# 7. 
def snake_to_camel(s):
    return re.sub(r"_([a-z])", lambda m: m.group(1).upper(), s)

# 8. 
def split_at_uppercase(s):
    return re.split(r"(?=[A-Z])", s)

# 9. 
def insert_spaces(s):
    return re.sub(r"([A-Z])", r" \1", s).strip()

# 10. 
def camel_to_snake(s):
    return re.sub(r"([A-Z])", r"_\1", s).lower()

# Example tests
if name == "main":
    print(match_a_b0("abbb"))
    print(match_a_b0("aabbbb"))
    print(match_a_b23("abb"))
    print(match_a_b23("abbaa")
    print(find_lowercase_underscore("hello_world testik_mestik"))
    print(find_capital_words("Hello World python"))
    print(match_a_any_b("a123b"))
    print(match_a_any_b("aabbbc")
    print(replace_symbols("Aza,braza has 13. dollars"))
    print(snake_to_camel("hello_world_test"))
    print(split_at_uppercase("HelloWorldKazakhstan"))
    print(insert_spaces("HelloWorldPython"))
    print(camel_to_snake("TheLasttesttt))
