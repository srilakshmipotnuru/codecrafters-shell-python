import sys
import os
import subprocess
import shutil
from app.pipeline import pipeline
from app.autocomplete import AutoCompleter
from app.redirection import redirection
from app.utils import manualSplit, operators
import readline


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
    elif '|' in splitInput:
        return pipeline(userInput)
    elif any(op in splitInput for op in operators):
        return redirection(userInput)
    elif splitInput[0] == "echo":
        return echo(userInput.replace("echo ", ""))
    elif splitInput[0] == "type":
        return type(userInput.replace("type ", ""))
    else:
        return execute_command(userInput)
        

def repl():
    readline.parse_and_bind("tab: complete")
    completer = AutoCompleter(["echo", "exit"])
    readline.set_completer(completer.completer)

    userInput = input('$ ')
    if not userInput:
        return
    functionNavigator(userInput)
