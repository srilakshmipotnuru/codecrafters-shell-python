import os

class AutoCompleter:
    def __init__(self,options):
        executables = []
        path_variable = os.getenv('PATH')
        split_paths = path_variable.split(os.pathsep)
        for path in split_paths:
            if not os.path.isdir(path):
                continue
            for filename in os.listdir(path):
                full_path = os.path.join(path, filename)
                if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                    executables.append(filename)
        self.options = sorted(options) + sorted(executables)
        self.options = sorted(list(dict.fromkeys(sorted(options) + sorted(executables))))

    def completer(self,text,state):
        matches = [s for s in self.options if s and s.startswith(text)]
        if len(matches) == 1:
            return matches[0] + ' ' if state == 0 else None
        if state < len(matches):
            return matches[state]
        return None