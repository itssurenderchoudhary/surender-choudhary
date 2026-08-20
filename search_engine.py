import re
from collections import defaultdict

from trie import Trie
from ranking import rank_results
from spellcheck import SpellChecker


class SearchEngine:

    def __init__(self):
        self.documents = {}
        self.index = defaultdict(set)
        self.trie = Trie()
        self.spell = SpellChecker()

    def clear(self):
        """Clear all indexed data."""
        self.documents.clear()
        self.index.clear()
        self.trie = Trie()
        self.spell = SpellChecker()

    def tokenize(self, text):
        """Convert text into lowercase words."""
        return re.findall(r"[a-zA-Z0-9]+", text.lower())

    def add_document(self, filename, text):
        """Add a document to the search engine."""

        self.documents[filename] = text

        words = self.tokenize(text)

        for word in words:
            self.index[word].add(filename)
            self.trie.insert(word)
            self.spell.add_word(word)

    def search(self, query):
        """Search documents and rank them."""

        query_words = self.tokenize(query)

        if not query_words:
            return []

        scores = defaultdict(int)

        for word in query_words:

            if word not in self.index:

                suggestion = self.spell.correct(word)

                if suggestion:
                    word = suggestion

            for filename in self.index.get(word, []):
                scores[filename] += 1

        ranked = rank_results(scores)

        results = []

        for filename, score in ranked:

            content = self.documents[filename]

            preview = content[:250]

            if len(content) > 250:
                preview += "..."

            results.append({
                "filename": filename,
                "score": score,
                "preview": preview
            })

        return results

    def autocomplete(self, prefix):
        """Return autocomplete suggestions."""
        return self.trie.starts_with(prefix.lower())

    def suggest(self, word):
        """Return corrected spelling."""
        return self.spell.correct(word)

    def total_documents(self):
        return len(self.documents)

    def total_words(self):
        return len(self.index)