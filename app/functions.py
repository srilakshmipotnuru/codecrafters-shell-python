import sys
import os
import subprocess
import shutil
from app.pipeline import pipeline
from app.autocomplete import AutoCompleter
from app.redirection import redirection
from app.utils import cd, history_command, manualSplit, operators, builtins,echo,type,history
import readline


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
    history.append(userInput)
    splitInput = manualSplit(userInput)
    if splitInput[0] == "exit":
        if 'HISTFILE' in os.environ and os.environ['HISTFILE'] :
                histfile = os.environ['HISTFILE']
                try:
                    with open(histfile, 'w') as f:
                        for cmd in history:
                            f.write(cmd + '\n')
                except Exception as e:
                    pass 
        if len(splitInput) > 1:
            if splitInput[1] == "0" or splitInput[1] == "1":
                return sys.exit(int(splitInput[1]))
        return sys.exit(0)
    elif splitInput[0] == "history":
        return history_command(userInput.replace("history ", "") if len(splitInput) > 1 else None)
    elif '|' in splitInput:
        return pipeline(userInput)
    elif any(op in splitInput for op in operators):
        return redirection(userInput)
    elif splitInput[0] == "echo":
        return echo(userInput.replace("echo ", ""))
    elif splitInput[0] == "type":
        return type(userInput.replace("type ", ""))
    elif splitInput[0] == "pwd":
        print(os.getcwd())
    elif splitInput[0] == "cd":
        path = splitInput[1] if len(splitInput) > 1 else os.path.expanduser("~")
        return cd(path)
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
