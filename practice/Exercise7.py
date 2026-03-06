def snake_to_camel(text):

    components = text.split('_')

    camel_case_str = components[0].lower(
    ) + ''.join(x.capitalize() for x in components[1:])

    return camel_case_str


test_strings = ["hello_world", "convert_snake_to_camel",
                "python_is_fun", "user_id"]

for s in test_strings:
    print(f"Snake: {s:25} -> Camel: {snake_to_camel(s)}")
