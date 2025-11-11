import os

class AutoCompleter:
    def __init__(self,options):
        executables = []
        path_variable = os.getenv('PATH')
        split_paths = path_variable.split(os.pathsep)
        print(split_paths)
        for path in split_paths:
            for filename in os.listdir(path):
                full_path = os.path.join(path, filename)
                if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                    executables.append(filename)
        self.options = sorted(options) + sorted(executables)

    def completer(self,text,state):
        matches = [s for s in self.options if s and s.startswith(text)] + [None]
        return matches[state]+' ' if matches[state] else None