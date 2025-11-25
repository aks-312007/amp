import os

def calculator():
    expr = input("Enter math expression: ")  # e.g., "2+2"
    # VULNERABILITY: eval executes arbitrary code
    print("Result:", eval(expr))

def list_files():
    directory = input("Directory to list: ")
    # VULNERABILITY: unsanitized shell command allows injection (e.g., ".; rm -rf /")
    os.system(f"ls {directory}")

if __name__ == "__main__":
    calculator()
    list_files()
