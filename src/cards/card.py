class Card: 

    Valid_Ranks = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "Ace", "King", "Queen", "Jack")
    Valid_Suits = ("Hearts", "Spades", "Clubs", "Diamonds")

    def __init__(self, rank, suit ):
        if rank not in self.Valid_Ranks:
            raise ValueError(f"Invalid rank: {rank}")

        if suit not in self.Valid_Suits:
            raise ValueError(f"Invalid suit: {suit}")
        self.rank = rank
        self.suit = suit
    
    def __str__(self):
        return f"{self.rank} of {self.suit}"


ace = Card("Ace", "Spades")
print(ace) 

#ace = Card("Ace", "Spades")
#print (ace.rank) 
#print (ace.suit)