import random

class Die:
    def __init__(self):
        self._value = None

    @property
    def value(self):
        return self._value

    def roll(self):
        new_value = random.randint(1, 6)
        self._value = new_value
        return new_value

class Player:
    def __init__(self,die,is_computer=False):
        self._die = die
        self._is_computer = is_computer
        self._counter = 10

    @property
    def die(self):
        return self._die

    @property
    def is_computer(self):
        return self._is_computer

    @property
    def counter(self):
        return self._counter

    def increment_counter(self):
        self._counter += 1

    def decrement_counter(self):
        self._counter -= 1

    def roll_die(self):
        return self._die.roll()

class DiceGame:
    def __init__(self,player,computer):
        self._player = player
        self._computer = computer

    def play(self):
        print("============================")
        print("🎲 Welcome to Roll the Dice!")
        print("============================")
        while True:
            self.play_round()
            #TODO: implement game over

    def play_round(self):
        # WELCOME THE USER
        print("------NEW ROUND------")
        input("🎲Press any key to roll the dice🎲")

        # ROLL THE DICE
        player_value = self._player.roll_die()
        computer_value = self._computer.roll_die()

        # SHOW THE VALUES
        print(f"Your die: {player_value}, computer: {computer_value}")

        # DETERMINE WINNER AND LOSER
        if player_value > computer_value:
            print("YOU WON THE ROUND!")
            self._player.decrement_counter()   # WINNER
            self._computer.increment_counter() # LOSER
        elif computer_value > player_value:
            print("THE COMPUTER WON THIS ROUND! TRY AGAIN")
            self._computer.decrement_counter()   # WINNER
            self._player.increment_counter() # LOSER
        else:
            print("IT'S A TIE!")


        # SHOW COUNTERS
        print(f"YOUR COUNTER: {self._player.counter}")
        print(f"Computer Counter: {self._computer.counter}")


# CREATE INSTANCES

player_die = Die()
computer_die = Die()

my_player = Player(player_die,is_computer=False)
computer_player = Player(computer_die,is_computer=True)

game = DiceGame(my_player,computer_player)

# START THE GAME
game.play()
