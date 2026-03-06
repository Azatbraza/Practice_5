import re

def main():
    
    try:
        text = input().strip()
    except EOFError:
        return

    
    pattern = r"^a.*b$"
    
    if re.fullmatch(pattern, text):
        print("Match")
    else:
        print("No match")

if __name__ == "__main__":
    main()