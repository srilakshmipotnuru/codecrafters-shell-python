import sys


def main():
    def echo(s):
        print(s)

    def repl():
        sys.stdout.write("$ ")
        userInput = input()
        if "exit" in userInput:
            if " 0" in userInput:
                return 0
            if " 1" in userInput:
                return 1
            return -1
        elif "echo" in userInput:
            echo(userInput.replace("echo ", ""))
        else:
            print(f"{userInput}: command not found")
    while True:
        val= repl()
        if val is not None:
            return val
    
if __name__ == "__main__":
    main()
