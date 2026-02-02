from functions.get_file_content import get_file_content

def test():
    
    file = get_file_content("calculator", "lorem.txt")
    print(f"Characters in file: {len(file)}")
    print(f"... {file[-60:]}")

    file = get_file_content("calculator", "main.py")
    print(f"Characters in file: {len(file)}")
    print(f"{file}")

    file = get_file_content("calculator", "pkg/calculator.py")
    print(f"Characters in file: {len(file)}")
    print(f"{file}")

    file = get_file_content("calculator", "/bin/cat") # (this should return an error string)
    print(file)

    file = get_file_content("calculator", "pkg/does_not_exist.py") # (this should return an error string)
    print(file)

if __name__ == "__main__":
    test()