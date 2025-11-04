from app.functions import repl


def main():
    while True:
        val= repl()
        if val is not None:
            if val != -1:
                return val
            return 
    
if __name__ == "__main__":
    main()
