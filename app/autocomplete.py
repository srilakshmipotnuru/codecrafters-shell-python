

class AutoCompleter:
    def __init__(self,options):
        self.options = sorted(options)

    def completer(self,text,state):
        matches = [s for s in self.options if s and s.startswith(text)] + [None]
        return matches[state]+' ' if matches[state] else None