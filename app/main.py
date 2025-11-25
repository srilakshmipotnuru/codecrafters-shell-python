from app.functions import repl
import os
from app.utils import history


def main():
    if os.environ['HISTFILE']:
        histfile = os.environ['HISTFILE']
        try:
            with open(histfile, 'r') as f:
                for line in f:
                    history.append(line.strip())
        except Exception as e:
            pass
    while True:
        repl() 
    
if __name__ == "__main__":
    main()
