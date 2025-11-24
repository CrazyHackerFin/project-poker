import random
import copy

class Card:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value

    def getsuit(self):
        return self.suit

    def getvalue(self):
        if self.value == "J":
            return 11
        elif self.value == "Q":
            return 12
        elif self.value == "K":
            return 13
        elif self.value == "A":
            return 14
        else:
            return self.value

    def getfacecard(self):
        return self.value

class Deck:
    def __init__(self):
        self.cardsdeck = []
        self.flopcards = []

    def createdeck(self):
        suits = ["H", "C", "D", "S"]
        ranks = list(range(2, 11)) + ["J", "Q", "K", "A"]
        self.cardsdeck = [Card(suit, rank) for suit in suits for rank in ranks]

    def shufflecards(self):
        random.shuffle(self.cardsdeck)

    def dealplayers(self, players):
        for player in players:
            player.cards.append(self.cardsdeck.pop())
            player.cards.append(self.cardsdeck.pop())

    def bigflop(self):
        for i in range(3):
            self.flopcards.append(self.cardsdeck.pop())

    def smallflop(self):
        self.flopcards.append(self.cardsdeck.pop())

    def displaydeck(self):
        return self.cardsdeck

    def displayflop(self):
        communalcards = []
        for i in self.flopcards:
            communalcards.append(f"{i.getfacecard()}{i.getsuit()}")
        return communalcards

    def resetcards(self):
        self.cardsdeck = []
        self.flopcards = []


class Player:
    def __init__(self):
        self.money = 1000
        self.cards = []
        self.playing = True
        self.currentbet = 0
        self.raised = False
        self.finalrank = 1
        self.secondaryrank = 0
        self.won = False
        self.acted = False

    def playerchoice(self):
        choice = input("c/r/f: ")
        if choice == "c":
            self.callcheck()
        elif choice == "r":
            self.raises()
        elif choice == "f":
            self.fold()

    def callcheck(self):
        betdiff = game.maxbet - self.currentbet
        if betdiff <= self.money:
            self.money -= betdiff
            self.currentbet = game.maxbet
            game.pot += betdiff
        else:
            self.currentbet += self.money
            game.pot += self.money
            self.money = 0


    def raises(self):
        error = True
        while error:
            betraise = int(input(f"raise your bet of {self.currentbet} by: "))

            if betraise < 0:
                print("cannot go below current bet")
            elif betraise > self.money:
                print("not enough money")
            else:
                self.money -= betraise
                self.currentbet += betraise
                game.pot += betraise
                game.maxbet = self.currentbet
                error = False
                self.raised = True

    def fold(self):
        self.playing = False

    def handrank(self):
        defaultcards = []
        for i in self.cards:
            defaultcards.append(i)

        for i in deck.flopcards:
            defaultcards.append(i)

        # pairs
        valuescounter = {}
        for i in defaultcards:
            cardval = i.getvalue()
            if cardval not in valuescounter:
                valuescounter[cardval] = 0
            valuescounter[cardval] += 1

        pairs = 0
        threes = False
        fours = False
        for i in valuescounter.values():
            if i == 2:
                pairs += 1
            if i == 3:
                threes = True
            if i == 4:
                fours = True

        # straights
        cardnumslist = []
        for i in defaultcards:
            cardval = i.getvalue()
            if cardval != 14:
                cardnumslist.append(cardval)
            else:
                cardnumslist.append(1)
                cardnumslist.append(14)

        cardnumslistcopy = []
        for i in cardnumslist:
            cardnumslistcopy.append(i)

        cardnumslist = set(cardnumslist)
        cardnumslist = sorted(cardnumslist)

        # finding best card

        pairbestcard = 0
        straightbestcard = 0
        flushbestcard = 0

        straight = False
        royal = False
        for i in range(len(cardnumslist)):
            try:
                if cardnumslist[i] + 1 == cardnumslist[i + 1]:
                    if cardnumslist[i + 1] + 1 == cardnumslist[i + 2]:
                        if cardnumslist[i + 2] + 1 == cardnumslist[i + 3]:
                            if cardnumslist[i + 3] + 1 == cardnumslist[i + 4]:
                                straight = True
                                if cardnumslist[i] == 10:
                                    royal = True
                                straightbestcard = cardnumslist[i + 4]
            except:
                pass

        cardnumslist = []
        for i in cardnumslistcopy:
            cardnumslist.append(i)

        # high card
        for i in cardnumslist:
            if i >= pairbestcard:
                pairbestcard = i

        highestpaircounter = {}
        for i in cardnumslist:
            if i not in highestpaircounter:
                highestpaircounter[i] = 0
            highestpaircounter[i] += 1

        # pair/2pair - bestcard
        for k, v in highestpaircounter.items():
            if v == 2:
                pairbestcard = k

        # 3 of a kind - bestcard
        for k, v in highestpaircounter.items():
            if v == 3:
                pairbestcard = k

        # 4 of a kind - bestcard
        for k, v in highestpaircounter.items():
            if v == 4:
                pairbestcard = k

        # flush
        suitscounter = {}
        for i in defaultcards:
            cardsuit = i.getsuit()
            if cardsuit not in suitscounter:
                suitscounter[cardsuit] = 0
            suitscounter[cardsuit] += 1

        flushsuit = ""
        flush = False
        for k, v in suitscounter.items():
            if v >= 5:
                flush = True
                flushsuit = k

        for i in defaultcards:
            if i.getsuit() == flushsuit:
                cardval = i.getvalue()
                if cardval >= flushbestcard:
                    flushbestcard = cardval

        # assigning values to each hand rank
        # high card

        # pair
        if pairs == 1:
            self.finalrank = 2
            self.secondaryrank = pairbestcard
        # two pair
        if pairs == 2:
            self.finalrank = 3
            self.secondaryrank = pairbestcard
        # 3 of a kind
        if threes == True:
            self.finalrank = 4
            self.secondaryrank = pairbestcard
        # straight
        if straight == True:
            self.finalrank = 5
            self.secondaryrank = straightbestcard
        # flush
        if flush == True:
            self.finalrank = 6
            self.secondaryrank = flushbestcard
        # full house
        if threes == True and pairs >= 1:
            self.finalrank = 7
            self.secondaryrank = pairbestcard
        # 4 of a kind
        if fours == True:
            self.finalrank = 8
            self.secondaryrank = pairbestcard
        # straight flush
        if straight == True and flush == True:
            self.finalrank = 9
            self.secondaryrank = straightbestcard
        # royal flush
        if royal == True and flush == True:
            self.finalrank = 10
            self.secondaryrank = straightbestcard

    def resetplayer(self):
        self.cards = []
        self.playing = True
        self.currentbet = 0
        self.finalrank = 1
        self.secondaryrank = 0
        self.won = False

    def checkbankruptcy(self):
        if self.money == 0:
            return True

    def getplayingstate(self):
        return self.playing

    def __str__(self):
        playercards = []
        for i in self.cards:
            playercards.append(f"{i.getfacecard()}{i.getsuit()}")
        return f"money: {self.money}, cards: {playercards}, playing: {self.playing}, bet: {self.currentbet}, finalrank: {self.finalrank}, secondaryrank: {self.secondaryrank}"


class ComputerOpponent(Player):
    def playerchoice(self):
        choice = self.decisionmaker()
        if choice == "c":
            self.callcheck()
        elif choice == "r":
            self.raises()
        elif choice == "f":
            self.fold()

    def decisionmaker(self):
        return "fsa"

class Game:
    def __init__(self):
        self.playercount = int(input("how many players?: "))
        self.pot = 15
        self.bbplayer = self.playercount - 3
        self.sbplayer = self.playercount - 2
        self.startingplayer = self.playercount - 2
        self.maxbet = 10
        self.gameover = False
        self.israiseround = False

    def displaypot(self):
        print(f"pot: {self.pot}")

    def getplayercount(self):
        return self.playercount

    def getstartingplayer(self):
        return self.startingplayer

    def determinewinners(self):
        winningrank = 0
        secondarywinningrank = 0
        for i in player_list:
            if i.finalrank > winningrank:
                winningrank = i.finalrank
        for i in player_list:
            if i.finalrank == winningrank:
                if i.secondaryrank > secondarywinningrank:
                    secondarywinningrank = i.secondaryrank
        for i in player_list:
            if i.finalrank == winningrank and i.secondaryrank == secondarywinningrank:
                i.won = True

    def splitpot(self):
        sumofbets = 0
        for i in player_list:
            if i.won == True:
                sumofbets += i.currentbet
        for i in player_list:
            if i.won == True:
                i.money += (i.currentbet / sumofbets * self.pot)
                i.won = False

    def setbigblind(self):
        for i in player_list:
            if player_list.index(i) == self.bbplayer:
                i.currentbet = 10
                i.money -= 10

        if self.bbplayer < len(player_list) - 1:
            self.bbplayer += 1
        else:
            self.bbplayer = 0

    def setlittleblind(self):
        for i in player_list:
            if player_list.index(i) == self.sbplayer:
                i.currentbet = 5
                i.money -= 5

        if self.sbplayer < len(player_list) - 1:
            self.sbplayer += 1
        else:
            self.sbplayer = 0

    def setstartingplayer(self):
        if self.startingplayer < len(player_list) - 1:
            self.startingplayer += 1
        else:
            self.startingplayer = 0

    def startbetting(self, starting_index):
        # Get list of players who are still in the hand
        active_players = [i for i in player_list if i.playing]
        if len(active_players) <= 1:
            return

        # Determine starting position
        current_index = starting_index
        round_completed = False
        self.israiseround = False

        # Reset "acted" flags
        for i in player_list:
            i.acted = False

        while not round_completed:
            player = player_list[current_index]

            if player.playing:
                player.playerchoice()

                if player.raised:
                    for i in player_list:
                        i.acted = False
                    player.raised = False

                player.acted = True

                round_completed = True
                for i in player_list:
                    if i.playing and not i.acted:
                        round_completed = False

            # Advance turn clockwise
            current_index = (current_index + 1) % len(player_list)

    def resetmoney(self):
        self.pot = 15
        self.maxbet = 10

    def isgameover(self):
        if len(player_list) == 1:
            self.gameover = True




# game initialisation

game = Game()
player_list = [Player() for _ in range(game.getplayercount())]
deck = Deck()

# new round
while game.gameover == False:

    for i in player_list:
        i.resetplayer()

    player_listcopy = []
    for i in player_list:
        player_listcopy.append(i)
    for i in player_listcopy:
        if i.checkbankruptcy() == True:
            player_list.remove(i)

    game.isgameover()
    if game.gameover == True:
        break

    game.resetmoney()
    deck.resetcards()
    game.setbigblind()
    game.setlittleblind()
    deck.createdeck()
    deck.shufflecards()
    deck.dealplayers(player_list)
    game.setstartingplayer()

    print("--------pre flop bets--------")

    game.displaypot()
    for i in player_list:
        print(i)
    game.startbetting(game.getstartingplayer())

    print("--------big flop betting--------")

    game.displaypot()
    deck.bigflop()
    print(deck.displayflop())
    for i in player_list:
        print(i)
    game.startbetting(game.getstartingplayer())

    print("--------small flop 1 bets--------")

    game.displaypot()
    deck.smallflop()
    print(deck.displayflop())
    for i in player_list:
        print(i)
    game.startbetting(game.getstartingplayer())

    print("--------small flop 2 bets--------")
    game.displaypot()
    deck.smallflop()
    print(deck.displayflop())
    for i in player_list:
        print(i)
    game.startbetting(game.getstartingplayer())

    for i in player_list:
        i.handrank()

    game.determinewinners()
    game.splitpot()

    for i in player_list:
        print(i)

    print("--------round over--------")
