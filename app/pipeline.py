# import subprocess
# from app.utils import manualSplit

# def pipeline(cmd):
#     if '|' not in cmd:
#         return 
#     commands = cmd.split('|')
#     cmd1, cmd2 = commands[0].strip(), commands[1].strip()
    
#     args1 = manualSplit(cmd1)
#     args2 = manualSplit(cmd2)
    
#     p1 = subprocess.Popen(args1, stdout=subprocess.PIPE)
#     p2 = subprocess.Popen(args2, stdin=p1.stdout, stdout=subprocess.PIPE)
#     p1.stdout.close()
    
#     out, _ = p2.communicate()
#     decoded = out.decode("utf-8")
#     p1.wait()
    
#     print(decoded, end='')
#     return decoded
import subprocess
import os
import signal

def pipeline_fixed(cmd):
    if '|' not in cmd:
        # Handle single command case if needed
        return 
        
    commands = cmd.split('|')
    
    # Function to split a command string into a list of arguments
    # Handles spaces correctly, but for this specific challenge, simple split() might be enough
    def split_cmd(command_string):
        return command_string.strip().split()

    # Get the command and arguments for the left side
    cmd1_args = split_cmd(commands[0])
    # Get the command and arguments for the right side
    cmd2_args = split_cmd(commands[1])
    
    # 1. Execute the first command (p1) without shell=True
    p1 = subprocess.Popen(cmd1_args, stdout=subprocess.PIPE)
    
    # 2. Execute the second command (p2), reading from p1's stdout, without shell=True
    p2 = subprocess.Popen(
        cmd2_args, 
        stdin=p1.stdout, 
        stdout=subprocess.PIPE
    )
    
    # Crucial: Close p1's stdout in the parent process immediately 
    p1.stdout.close() 

    # --- Pipeline Management ---
    
    # 3. Read all output from the final command (p2)
    # Using communicate() here is safer, but let's stick to explicit read/wait
    out = p2.stdout.read()
    decoded = out.decode("utf-8")
    
    # 4. Wait for p2 to finish (head -n 5 exits)
    p2.wait() 
    
    # 5. Terminate the upstream process (tail -f)
    # Since we are not using shell=True, p1 is the actual tail process.
    if p1.poll() is None: # Check if p1 is still running
        try:
            # Send a SIGKILL or SIGTERM. SIGTERM is generally more graceful.
            os.kill(p1.pid, signal.SIGKILL) 
        except ProcessLookupError:
            # Process may have just finished and been reaped
            pass
            
    # 6. Wait for p1 to finish before returning
    p1.wait()
    
    # --- Output ---
    print(decoded, end='')
    return decoded