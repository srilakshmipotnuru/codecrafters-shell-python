import sys
import os
import subprocess
import re

def stringRefine(s):
    parts = re.findall(r"'([^']*)'|(\S+)", s)
    result = [a or b for a, b in parts]
    return result

def echo(s):
        if s.startswith("'") and s.endswith("'"):
            print(s.replace("'", ""))
            return
        print("".join(stringRefine(s)))

def type(s):
    if s.strip() in ['echo', 'type', 'exit']:
        print(f"{s} is a shell builtin")
        return
    path_variable = os.getenv('PATH')
    split_paths = path_variable.split(os.pathsep)
    for path in split_paths:
        full_path = os.path.join(path, s)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            print(f"{s} is {full_path}")
            return
    print(f"{s}: not found")

def execute_command(command):
    path_variable = os.getenv('PATH')
    split_paths = path_variable.split(os.pathsep)
    splitInput = command.split(" ")
    if splitInput[0] == "cat":
        subprocess.run(splitInput[0], *stringRefine(command.replace("cat ", "")))
        return
    for path in split_paths:
        full_path = os.path.join(path, splitInput[0])
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            subprocess.run([splitInput[0], *splitInput[1:]])
            return
    print(f"{command}: not found")
    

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
        execute_command(userInput)