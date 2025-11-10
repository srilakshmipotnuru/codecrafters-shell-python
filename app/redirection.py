from app.utils import manualSplit
import os

def redirection(string):
    splitInput = manualSplit(string)
    operators = ['>', '1>', '2>']
    if any(op in splitInput for op in operators):
        index = next(i for i, op in enumerate(operators) if op in splitInput)
        cmd=splitInput[:index]
        outfile=splitInput[index+1]
        pid = os.fork()
        if pid==0:
            fd=os.open(outfile, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
            if operators[index] in ['2>']:
                os.dup2(fd,2)
            else:
                os.dup2(fd,1)
            os.close(fd)
            os.execvp(cmd[0],cmd)
        else:
            os.waitpid(pid,0)
        
