import io
import subprocess
import sys
from app.utils import manualSplit, builtins, echo, type

def pipeline(cmd):
    if '|' not in cmd:
        return 
    commands = [c.strip() for c in cmd.split('|')]
    if not commands:
        return

    processes=[]
    prev_stdout = None
    
    for command in commands:
        args=manualSplit(command)
        if args[0] in builtins:
            if prev_stdout:
                prev_stdout.close()
            if args[0] == "echo":
                prev_stdout = echo(command.replace("echo ", ""), print_output=False).encode('utf-8')
                prev_stdout = io.BytesIO(prev_stdout)
            elif args[0] == "type":
                prev_stdout = type(command.replace("type ", ""), print_output=False).encode('utf-8')
                prev_stdout = io.BytesIO(prev_stdout)
            elif args[0] == "exit":
                sys.exit(0)
        else:
            p= subprocess.Popen(args, stdin=prev_stdout, stdout=subprocess.PIPE)
            if prev_stdout:
                prev_stdout.close()
            prev_stdout = p.stdout
            processes.append(p)
    last_process = processes[-1]
    for line in last_process.stdout:
        print(line.decode("utf-8"), end="")
        
    last_process.stdout.close()
    for p in processes[:-1]:
        try:
            p.kill()
        except:
            pass