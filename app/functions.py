import sys
def echo(s):
        print(s)
    
def type(s):
    if s.strip() in ['echo', 'type', 'exit']:
        print(f"{s} is a shell builtin")
    else:
        print(f"{s}: not found")

def repl():
    sys.stdout.write("$ ")
    userInput = input()
    if not userInput:
        return
    splitInput = userInput.split(" ")
    if splitInput[0] == "exit":
        if len(splitInput) > 1:
            if splitInput[1] == "0" or splitInput[1] == "1":
                return sys.exit(int(splitInput[1]))
        return -1
    if splitInput[0] == "echo":
        echo(userInput.replace("echo ", ""))
    elif splitInput[0] == "type":
        type(userInput.replace("type ", ""))
    else:
        print(f"{userInput}: command not found")