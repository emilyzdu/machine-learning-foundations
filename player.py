class Player:
    def __init__(self, name, score):
        self.name=name
        self.score=score

    def win (self, amount):
        self.score += amount
        return self.score

    def lose(self, amount):
        self.score -= amount
        return self.score
    
    def get_chips(self):
        return self.score

class AIPlayer(Player):
    def __init__(self, name, score, level):
        super().__init__(name, score)
        self.level=level
        

    def decide (self):
        if self.score >=1000:
            return "Raise"
        else:
            return "Fold"

bot = AIPlayer("Emily", 1000, "Hard")

bot.win(500)
bot.lose(800)

print(bot.get_chips())
print(bot.decide())
print(bot.level)