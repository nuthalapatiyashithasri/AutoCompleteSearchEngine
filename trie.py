from trie_node import TrieNode

class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):

        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end_of_word = True


    def search_prefix(self, prefix):

        node = self.root

        for char in prefix:
            if char not in node.children:
                return []

            node = node.children[char]

        results = []
        self.dfs(node, prefix, results)

        # sort suggestions by frequency
        results.sort(key=lambda x: -x[1])

        return [word for word, freq in results[:10]]


    def dfs(self, node, word, results):

        if node.is_end_of_word:
            results.append((word, node.frequency))

        for char, next_node in node.children.items():
            self.dfs(next_node, word + char, results)


    def increase_frequency(self, word):

        node = self.root

        for char in word:
            if char not in node.children:
                return
            node = node.children[char]

        node.frequency += 1