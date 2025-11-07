import sys
import os
import subprocess
import shutil
import shlex


def manualSplit(s):
    tokens=[]
    current=""
    singlequote=False
    doublequote=False
    backslash=False
    for ch in s:
        if backslash:
            if doublequote and ch not in ['"', '\\']:
                current += "\\"  # Keep the backslash literal
            current += ch
            backslash = False
        elif ch == "\\":
            # Backslash rules differ depending on quote mode
            if singlequote:
                current += "\\"
            else:
                backslash = True
        elif ch=="'" and not doublequote:
            singlequote=not singlequote
        elif ch=='"' and not singlequote:
            doublequote=not doublequote
        elif ch==" " and not singlequote and not doublequote:
            if current:
                tokens.append(current)
                current=""
        else:
            current+=ch
    if current:
        tokens.append(current)
    return tokens

def echo(s):
        split = manualSplit(s)
        output = ' '.join(split)
        print(output)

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
    args = manualSplit(command)
    temps = shlex.split(command)
    print(args)
    print(temps)
    path = shutil.which(args[0])
    if path:
        subprocess.run(args)
    else:
        print(f"{args[0]}: not found")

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