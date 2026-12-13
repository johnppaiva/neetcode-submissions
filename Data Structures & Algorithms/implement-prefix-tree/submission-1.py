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
            for i in range(len(word)):
                if word[i] != prefix[0]:
                    break
                else:
                    if len(prefix) == 1:
                        return True
                    if word[i+1] == prefix[1]:
                        return True
                    else:
                        break
        return False
        