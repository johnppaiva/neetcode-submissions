import re
class PrefixTree:

    def __init__(self):
        self.tree = set()

    def insert(self, word: str) -> None:
        self.tree.add(word)

    def search(self, word: str) -> bool:
        if word in self.tree:
            return True
        else:
            return False

    def startsWith(self, prefix: str) -> bool:
        for word in self.tree:
            res = re.match(word[0:1],prefix[0:1])
            if res:
               return True 
        return False
        