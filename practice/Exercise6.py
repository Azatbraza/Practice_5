import re

def main():
    
    try:
        text = input()
    except EOFError:
        return

    
    pattern = r"[ ,.]"
    
    
    result = re.sub(pattern, ":", text)
    
    
    print(result)

if __name__ == "__main__":
    main()