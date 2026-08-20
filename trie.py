class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):

        node = self.root

        for ch in word:

            if ch not in node.children:
                node.children[ch] = TrieNode()

            node = node.children[ch]

        node.is_end = True

    def search(self, word):

        node = self.root

        for ch in word:

            if ch not in node.children:
                return False

            node = node.children[ch]

        return node.is_end

    def starts_with(self, prefix):

        node = self.root

        for ch in prefix:

            if ch not in node.children:
                return []

            node = node.children[ch]

        words = []

        self._dfs(node, prefix, words)

        return words

    def _dfs(self, node, prefix, words):

        if len(words) >= 10:
            return

        if node.is_end:
            words.append(prefix)

        for ch in sorted(node.children.keys()):
            self._dfs(node.children[ch], prefix + ch, words)