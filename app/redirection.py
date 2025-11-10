from app.utils import manualSplit
import os

def redirection(string):
    splitInput = manualSplit(string)
    operators = ['>', '1>', '2>', '>>']

    # Find the first redirection operator in splitInput
    redir_index = next((i for i, tok in enumerate(splitInput) if tok in operators), None)
    if redir_index is None:
        return  # no redirection

    cmd = splitInput[:redir_index]
    outfile = splitInput[redir_index + 1]
    redir_op = splitInput[redir_index]

    pid = os.fork()
    if pid == 0:
        if redir_op == '>>':
            fd = os.open(outfile, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
        else:
            fd = os.open(outfile, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        if redir_op == '2>':
            os.dup2(fd, 2)  # redirect stderr
        else:
            os.dup2(fd, 1)  # redirect stdout
        os.close(fd)
        os.execvp(cmd[0], cmd)
    else:
        os.waitpid(pid, 0)
    return