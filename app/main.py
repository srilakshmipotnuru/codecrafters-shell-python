import sys


def main():
    def echo(s):
        print(s)
    def repl():
        sys.stdout.write("$ ")
        userInput = input()
        if "exit" in userInput:
            if " 0" in userInput:
                sys.exit(0)
            if " 1" in userInput:
                sys.exit(1)
            return -1
        elif "echo" in userInput:
            echo(userInput.replace("echo ", ""))
        else:
            print(f"{userInput}: command not found")
    while True:
        val= repl()
        if val is not None:
            if val != -1:
                return val
            return 
    
if __name__ == "__main__":
    main()
