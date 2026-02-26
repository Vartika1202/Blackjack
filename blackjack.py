import random


class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.rank['rank']} of {self.suit}"


class Deck:
    def __init__(self):
        self.cards = []
        suits = ["spades", "hearts", "diamonds", "clubs"]
        ranks = [
            {"rank": "A", "value": 11},
            {"rank": "2", "value": 2},
            {"rank": "3", "value": 3},
            {"rank": "4", "value": 4},
            {"rank": "5", "value": 5},
            {"rank": "6", "value": 6},
            {"rank": "7", "value": 7},
            {"rank": "8", "value": 8},
            {"rank": "9", "value": 9},
            {"rank": "10", "value": 10},
            {"rank": "J", "value": 10},
            {"rank": "Q", "value": 10},
            {"rank": "K", "value": 10},
        ]

        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle_cards(self):
        if len(self.cards) > 1:
            random.shuffle(self.cards)

    def deal(self, num):
        cards_dealt = []
        for _ in range(num):
            if len(self.cards) > 0:
                cards_dealt.append(self.cards.pop())
        return cards_dealt


class Hand:
    def __init__(self, dealer=False):
        self.cards = []
        self.value = 0
        self.dealer = dealer

    def add_card(self, card_list):
        self.cards.extend(card_list)

    def calculate_value(self):
        self.value = 0
        ace_count = 0

        for card in self.cards:
            self.value += card.rank["value"]
            if card.rank["rank"] == "A":
                ace_count += 1
        # if has_ace and self.value > 21:
        #     self.value -= 10
        while self.value > 21 and ace_count > 0:
            self.value -= 10
            ace_count -= 1

    def get_value(self):
        self.calculate_value()
        return self.value

    def is_blackjack(self):
        return len(self.cards) == 2 and self.get_value() == 21

    def display(self, show_all_dealer_cards=False):
        print(f'''{"Dealer's" if self.dealer else "Your"} hand:''')
        for index, card in enumerate(self.cards):
            if index == 0 and self.dealer and not show_all_dealer_cards \
                    and not self.is_blackjack():  #"\" represent that lines continues on the next line.
                print("hidden")
            else:
                print(card)

        if not self.dealer:
            print("Value:", self.get_value())
        
        if self.dealer and show_all_dealer_cards:
            print("Value:", self.get_value())
        print()


class Game:        #Declares a Game class that encapsulates the full gameplay loop.
    def play(self):        #Starts the main method where the game logic lives.
        game_number = 0         #tracks which game the player is currently on.
        games_to_play = 0         #stores the number of games the player wants to play.

        while games_to_play <= 0:
            try:
                games_to_play = int(input("how many games do you want to play? "))
            except ValueError:
                print("you must enter a number.")
#Keeps prompting the player for input until a valid number of games is entered. Uses try/except to catch non-integer inputs.

        while game_number < games_to_play:
            game_number += 1
#This loop will run games_to_play times, and Each iteration represents a new game.

            deck = Deck()
            deck.shuffle_cards()
#Creates and shuffles a fresh deck before each game.

            player_hand = Hand()
            dealer_hand = Hand(dealer=True)
#Initializes player and dealer hands.
#Dealer is flagged with dealer=True for special behavior like hiding the first card.

            for _ in range(2):
                player_hand.add_card(deck.deal(1))
                dealer_hand.add_card(deck.deal(1))
#Deals two cards each to the player and dealer, one at a time.

            print()
            print("*" * 30)
            print(f"Game {game_number} of {games_to_play}")
            print("*" * 30)
            print()
#Outputs game number nicely formatted.

            player_hand.display()
            dealer_hand.display()
#Shows the hands:
#For player: both cards + value.
#For dealer: only second card if no blackjack (hidden logic is in Hand.display()).

            if self.check_winner(player_hand, dealer_hand):
                continue
#Checks immediate winners: e.g., blackjack or busts before any player input.

            choice = ""
            while player_hand.get_value() < 21 and choice not in ["s", "stand"]:
                choice = input("choice Hit or Stand?(h/s): ").lower()
                print()
#Player’s turn:
#Asks for "hit" or "stand" repeatedly.
#Loop breaks if value hits 21 or player stands.

                while choice not in ["h", "hit", "s", "stand"]:
                    choice = input("choice Hit or Stand?(h/s): ").lower()
                    print()
#Validates the input.

                if choice in ["h", "hit"]:
                    player_hand.add_card(deck.deal(1))
                    player_hand.display()
#If player hits, deals a new card and displays the hand again.

            if self.check_winner(player_hand, dealer_hand):
                continue
#Rechecks win/loss/bust conditions after player finishes turn.

            player_hand_value = player_hand.get_value()
            dealer_hand_value = dealer_hand.get_value()
#Stores final values before dealer’s turn.

            while dealer_hand_value < 17:
                dealer_hand.add_card(deck.deal(1))
                dealer_hand_value = dealer_hand.get_value()
#Dealer keeps drawing cards until value is at least 17 (Blackjack rule).

            dealer_hand.display(show_all_dealer_cards=True)
#Reveals the dealer’s full hand.

            if self.check_winner(player_hand, dealer_hand):
                continue
#Final check after dealer's turn before showing result.

            print("final results")
            print("your hand: ", player_hand_value)
            print("dealer's hand: ", dealer_hand_value)
#Displays final values of both hands.

            self.check_winner(player_hand, dealer_hand, True)
#Determines the final winner if no one busted.

        print("\nThanks for playing\n")
#End message.

    def check_winner(self, player_hand, dealer_hand, game_over=False):
#Optional flag game_over lets it handle both in-game and final outcome.
        if not game_over:
            if player_hand.get_value() > 21:
                print("You are busted, dealer wins.")
                return True

            elif dealer_hand.get_value() > 21:
                print("Dealer busted, you win.")
                return True

            elif dealer_hand.is_blackjack() and player_hand.is_blackjack():
                print("Both player have blackjack, tie.")
                return True

            elif player_hand.is_blackjack():
                print("You have a blackjack, you win.")
                return True

            elif dealer_hand.is_blackjack():
                print("Dealer have a blackjack, dealer win.")
                return True

        else:
            if player_hand.get_value() > dealer_hand.get_value():
                print("you win.")
            elif player_hand.get_value() == dealer_hand.get_value():
                print("tie.")
            else:
                print("dealer won.")
            return True

        return False


g = Game()
g.play()
