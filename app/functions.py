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
        return output

def type(s):
    result=None
    if s.strip() in ['echo', 'type', 'exit']:
        result = f"{s} is a shell builtin"
    else:
        path_variable = os.getenv('PATH')
        split_paths = path_variable.split(os.pathsep)
        for path in split_paths:
            full_path = os.path.join(path, s)
            if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                result = f"{s} is {full_path}"
                break
        if result is None:
            result = f"{s} not found"
    print(result)
    return result

def execute_command(command):
    args = manualSplit(command)
    path = shutil.which(args[0])
    if path:
        return subprocess.run(args)
    else:
        result = f"{args[0]}: not found"
        print(result)
        return result

def functionNavigator(userInput):
    splitInput = manualSplit(userInput)
    if splitInput[0] == "exit":
        if len(splitInput) > 1:
            if splitInput[1] == "0" or splitInput[1] == "1":
                return sys.exit(int(splitInput[1]))
        return sys.exit(0)
    if splitInput[0] == "echo":
        return echo(userInput.replace("echo ", ""))
    elif splitInput[0] == "type":
        return type(userInput.replace("type ", ""))
    else:
        return execute_command(userInput)
        

def repl():
    sys.stdout.write("$ ")
    userInput = input()
    if not userInput:
        return
    functionNavigator(userInput)
