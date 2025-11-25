import subprocess
from app.utils import manualSplit

def pipeline(cmd):
    if '|' not in cmd:
        return 
    commands = cmd.split('|')
    cmd1, cmd2 = commands[0].strip(), commands[1].strip()
    
    args1 = manualSplit(cmd1)
    args2 = manualSplit(cmd2)
    print(f"Executing pipeline: {args1} | {args2}")
    p1 = subprocess.Popen(args1, stdout=subprocess.PIPE)
    p2 = subprocess.Popen(args2, stdin=p1.stdout, stdout=subprocess.PIPE)
    p1.stdout.close()
    out, _ = p2.communicate()
    try:
        p1.kill()
    except Exception:
        pass 
    decoded = out.decode("utf-8")
    print(decoded, end='')
    return decoded