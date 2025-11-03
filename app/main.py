import sys


def main():
    def repl():
        sys.stdout.write("$ ")
        userInput = input()
        print(f"{userInput}: command not found")
    while True:
        repl()
    
if __name__ == "__main__":
    main()
