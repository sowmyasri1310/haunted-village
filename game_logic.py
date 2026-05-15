class Player:
    def __init__(self):
        self.health = 100
        self.score = 0
        self.inventory = []
        self.level = 1

    def add_item(self, item):
        """Add item to inventory."""
        if item not in self.inventory:
            self.inventory.append(item)

    def remove_item(self, item):
        """Remove item from inventory."""
        if item in self.inventory:
            self.inventory.remove(item)

    def has_item(self, item):
        """Check if player has item."""
        return item in self.inventory

    def take_damage(self, damage):
        """Reduce health."""
        self.health -= damage
        if self.health < 0:
            self.health = 0

    def add_score(self, points):
        """Add points to score."""
        self.score += points

    def next_level(self):
        """Advance to next level."""
        self.level += 1