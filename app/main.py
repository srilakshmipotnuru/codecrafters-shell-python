import sys


def main():
    sys.stdout.write("$ ")
    userInput = input()
    print(userInput, ": command not found")
    pass


if __name__ == "__main__":
    main()
