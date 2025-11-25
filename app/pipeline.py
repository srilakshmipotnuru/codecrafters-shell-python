import io
import os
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
            if args[0] == "exit":
                sys.exit(0)
            if prev_stdout and prev_stdout != sys.stdin:
                try:
                    prev_stdout.close()
                except Exception:
                    pass
            if args[0] == "echo":
                prev_stdout = echo(command.replace("echo ", ""), print_output=False)
            elif args[0] == "type":
                prev_stdout = type(command.replace("type ", ""), print_output=False)
            r_fd,w_fd = os.pipe()
            os.write(w_fd, prev_stdout.encode('utf-8'))
            os.close(w_fd)
            prev_stdout = os.fdopen(r_fd, 'r', encoding='utf-8')
            processes.append(None)  # Placeholder for built-in commands
        else:
            p= subprocess.Popen(args, stdin=prev_stdout, stdout=subprocess.PIPE)
            if prev_stdout and prev_stdout != sys.stdin:
                print('hey39')
                try:
                    prev_stdout.close()
                except Exception:
                    pass
            prev_stdout = p.stdout
            processes.append(p)
    last_process = processes[-1]
    if not last_process and prev_stdout:
        for line in prev_stdout:
            print(line)
    else:
        for line in last_process.stdout:
            print(line.decode("utf-8"), end="")
        
    last_process and last_process.stdout.close()
    for p in processes[:-1]:
        try:
            p.kill()
        except:
            pass