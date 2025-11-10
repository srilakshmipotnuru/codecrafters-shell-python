from app.utils import manualSplit
import os

def redirection(string):
    splitInput = manualSplit(string)
    print(splitInput)
    if '>' in splitInput or '1>' in splitInput:
        index = splitInput.index('>') if '>' in splitInput else splitInput.index('1>')
        cmd=splitInput[:index]
        outfile=splitInput[index+1]
        pid = os.fork()
        if pid==0:
            fd=os.open(outfile, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
            os.dup2(fd,1)
            os.close(fd)
            os.execvp(cmd[0],cmd)
        else:
            os.waitpid(pid,0)
        
