import subprocess

def pipeline(cmd):
    if '|' not in cmd:
        return 
    commands = cmd.split('|')
    cmd1, cmd2 = commands[0].strip(), commands[1].strip()
    p1 = subprocess.Popen(cmd1, shell=True, stdout=subprocess.PIPE)
    p2 = subprocess.Popen(cmd2, shell=True, stdin=p1.stdout, stdout=subprocess.PIPE)
    p1.stdout.close()
    out,err = p2.communicate()
    decoded = out.decode("utf-8")
    p2.wait()
    if p1.poll() is None:
        try:
            p1.terminate()
        except Exception:
            pass
    p1.wait()
    print(decoded, end='')
    return decoded