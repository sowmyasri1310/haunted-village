class VocabularyNotebook:
    def __init__(self):
        self.words = {}  # dict of spanish: english

    def add_word(self, spanish, english):
        """Add a new word to the notebook."""
        if spanish not in self.words:
            self.words[spanish] = english

    def get_words(self):
        """Return list of learned words."""
        return list(self.words.items())

    def has_word(self, spanish):
        """Check if word is learned."""
        return spanish in self.words