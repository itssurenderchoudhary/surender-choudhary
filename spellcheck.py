class SpellChecker:

    def __init__(self):
        self.dictionary = set()

    def add_word(self, word):
        self.dictionary.add(word.lower())

    def add_words(self, words):
        for word in words:
            self.add_word(word)

    def edit_distance(self, s1, s2):

        rows = len(s1) + 1
        cols = len(s2) + 1

        dp = [[0] * cols for _ in range(rows)]

        for i in range(rows):
            dp[i][0] = i

        for j in range(cols):
            dp[0][j] = j

        for i in range(1, rows):

            for j in range(1, cols):

                if s1[i - 1] == s2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]

                else:
                    dp[i][j] = 1 + min(
                        dp[i - 1][j],      # Delete
                        dp[i][j - 1],      # Insert
                        dp[i - 1][j - 1]   # Replace
                    )

        return dp[-1][-1]

    def suggest(self, word):

        word = word.lower()

        if word in self.dictionary:
            return word

        best_word = None
        best_distance = float("inf")

        for candidate in self.dictionary:

            distance = self.edit_distance(word, candidate)

            if distance < best_distance:
                best_distance = distance
                best_word = candidate

        if best_distance <= 2:
            return best_word

        return None

    # Added for compatibility with search_engine.py
    def correct(self, word):
        return self.suggest(word)