import sys
import os
import subprocess
import shlex
import shutil
def echo(s):
        if s.startswith("'") and s.endswith("'"):
            print(s.replace("'", ""))
            return
        s = s.strip()
        res=""
        quote=False
        for ch in s:
            if ch=="'":
                quote=not quote
                continue
            if ch==" " and quote:
                res+= " "
            else:
                if res and res[-1]==" " and ch==" ":
                    continue
                res+=ch
        print(res)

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
    # path_variable = os.getenv('PATH')
    # split_paths = path_variable.split(os.pathsep)
    # splitInput = command.split(" ")
    # for path in split_paths:
    #     full_path = os.path.join(path, splitInput[0])
    #     if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
    #         subprocess.run([splitInput[0], *splitInput[1:]])
    #         return
    # print(f"{command}: not found")
    args = shlex.split(command)
    if not args:
        return
    executable = shutil.which(args[0])
    if executable:
        subprocess.run([executable, *args[1:]])
    else:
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