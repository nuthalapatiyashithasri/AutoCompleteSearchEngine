from trie import Trie

class SearchEngine:

    def __init__(self):
        self.trie = Trie()

    def load_words(self, file_path):

        with open(file_path, encoding="utf-8") as f:
            words = f.read().splitlines()

        for word in words:
            self.trie.insert(word.lower())


    def get_suggestions(self, prefix):
        return self.trie.search_prefix(prefix.lower())


    def record_search(self, word):
        self.trie.increase_frequency(word.lower())