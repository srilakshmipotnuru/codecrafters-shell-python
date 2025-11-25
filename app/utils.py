import os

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
operators = ['>', '1>', '2>', '>>','1>>','2>>']
builtins = ['echo', 'type', 'exit','history','pwd']
history = []
appended_history_index = [0]  # Using list to make it mutable in functions

def echo(s,print_output=True):
        split = manualSplit(s)
        output = ' '.join(split)
        if print_output:
            print(output)
        return output

def type(s,print_output=True):
    result=None
    if s.strip() in builtins:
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
    if print_output:
        print(result)
    return result

def history_command(cmd):
    args = manualSplit(cmd) if cmd else []
    if not args or args[0].isdigit():
        limit = int(args[0]) if args else None
        idx= len(history) - (limit if limit else len(history))
        for cmd in history[-limit:] if limit else history:
            print(f"{idx+1}  {cmd}")
            idx+=1
        return
    action,filepath = args[0], args[1] if len(args) > 1 else None
    if not action or not filepath:
        return
    if action == '-r':
        try:
            with open(filepath, 'r') as f:
                for line in f:
                    history.append(line.strip())
        except Exception as e:
            pass
    elif action == '-w':
        try:
            with open(filepath, 'w') as f:
                for cmd in history:
                    f.write(cmd + '\n')
        except Exception as e:
            pass
    elif action == '-a':
        try:
            with open(filepath, 'a') as f:
                for i in range(appended_history_index[0], len(history)):
                    f.write(history[i] + '\n')
            appended_history_index[0] = len(history)
        except Exception as e:
            pass
    return

def cd(path):
    if path == "~" or path == "":
        path = os.path.expanduser("~")
    try:
        os.chdir(path)
    except Exception as e:
        print(f"cd: {path}: No such file or directory")


