import subprocess
from app.utils import manualSplit

def pipeline(cmd):
    if '|' not in cmd:
        return 
    commands = cmd.split('|')
    cmd1, cmd2 = commands[0].strip(), commands[1].strip()
    
    args1 = manualSplit(cmd1)
    args2 = manualSplit(cmd2)
    
    p1 = subprocess.Popen(args1, stdout=subprocess.PIPE,text=True)
    p2 = subprocess.Popen(args2, stdin=p1.stdout, stdout=subprocess.PIPE,text=True)
    p1.stdout.close()  # allow head to see EOF

# Read head output line by line
    for line in p2.stdout:
        print(line, end="")  # prints each line as it arrives

    p2.stdout.close()
    p1.kill()  # stop tail after head exits