class WordDictionary:

    def __init__(self):
        self.children = {}
        self.endOfWord = False

    def addWord(self, word: str) -> None:
        for c in word:
            if c not in self.children:
                self.children[c] = word
        self.endOfWord = True


    def search(self, word: str) -> bool:
        for c in word:
            if c not in self.children and c != ".":
                return False
        return True
            
