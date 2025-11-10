from app.utils import manualSplit
import subprocess

def redirection(string):
    splitInput = manualSplit(string)
    if '>' in splitInput:
        index = splitInput.index('>')
        cmd=splitInput[:index]
        outfile=splitInput[index+1]
        with open(outfile, 'w') as f:
            subprocess.run(cmd, shell=True, stdout=f)
        
