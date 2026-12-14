import csv, time, os

def win_match(p1, p2):
    """Returns 'win', 'loss', or 'tie' based off of p1's result"""
    op = "rps"
    if op[op.find(p1)-1] == p2:
        return "win"
    elif p1 == p2:
        return "tie"
    else:
        return "loss"

class InvalidResultError(Exception):
    pass

class Player:
    def __init__(self, name, p1, p2, p3, p4, p5):
        self.plays = [play.replace(" ","") for play in[p1, p2, p3, p4, p5]]
        self.name = name
        self.series_wins = 0
        self.series_losses = 0
        self.series_ties = 0
        self.round_wins = 0
        self.round_losses = 0
        self.round_ties = 0

    def get_play(self, round_num):
        return self.plays[round_num-1]

    def record_round(self, result):
        if result.strip().lower() == "win":
            self.round_wins += 1
        elif result.strip().lower() == "loss":
            self.round_losses += 1
        elif result.strip().lower() == "tie":
            self.round_ties += 1
        else:
            raise InvalidResultError("Must pass in 'win', 'loss', or 'tie'.")

    def record_series(self, result):
        if result.strip().lower() == "win":
            self.series_wins += 1
        elif result.strip().lower() == "loss":
            self.series_losses += 1
        elif result.strip().lower() == "tie":
            self.series_ties += 1
        else:
            raise InvalidResultError("Must pass in 'win', 'loss', or 'tie'.")

    def __str__(self):
        return f"{self.name}{" "*(12-len(self.name))}|{self.series_wins}{" "*(11-len(str(self.series_wins)))}|{self.series_losses}{" "*(13-len(str(self.series_losses)))}|{self.series_ties}{" "*(11-len(str(self.series_ties)))}|{self.round_wins}{" "*(10-len(str(self.round_wins)))}|{self.round_losses}{" "*(12-len(str(self.round_losses)))}|{self.round_ties}"

def cool_print(string, speed):
    """Prints a string in a cool way."""
    for char in string:
        print(char, end="", flush = True)
        time.sleep(speed)
    print()

def main():
    """The main program"""
    try:
        with open("players.csv", "r", newline="") as file:
            players = [(Player(*line) if len(line) == 6 and "".join(line[1:]).replace("r","").replace("p","").replace("s","").replace(" ","") == "" and len("".join(line[1:]).replace(" ","")) == 5 else None) for line in csv.reader(file)][1:]
    except FileNotFoundError:
        players = []
        print("players.csv not found")
    for ind, val in enumerate(players):
        if val == None:
            print(f"Line {ind+2} skipped because of error")
    while None in players:
        players.remove(None)
    if len(players) > 1:
        prev_series = 0
        series = 0
        for ind, player1 in enumerate(players):
            for series, player2 in enumerate([player for ind2, player in enumerate(players) if ind2 > ind]):
                print(f"Series {series+1+prev_series}: {player1.name} vs. {player2.name}\n")
                wins, losses, ties = 0, 0, 0
                for match in range(1,6):
                    player1.record_round(win_match(player1.get_play(match),player2.get_play(match)))
                    player2.record_round(win_match(player2.get_play(match),player1.get_play(match)))
                    print(f"Match {match}: {player1.name} ({player1.get_play(match)}) vs. {player2.name} ({player2.get_play(match)}) - {player1.name + " wins" if win_match(player1.get_play(match),player2.get_play(match)) == "win" else (player2.name + " wins" if win_match(player1.get_play(match),player2.get_play(match)) == "loss" else "Tie")}!")
                    time.sleep(0.5)
                    wins, losses, ties = [val+(1 if "wlt".find(win_match(player1.get_play(match),player2.get_play(match))[0]) == index else 0) for index, val in enumerate([wins, losses, ties])]
                print(f"Series result: {player1.name} {"beats" if wins > losses else ("loses to" if wins < losses else "ties")} {player2.name} ({wins}-{losses}-{ties})\n\n")
                player1.record_series("win" if wins > losses else ("loss" if wins < losses else "tie"))
                player2.record_series("win" if wins < losses else ("loss" if wins > losses else "tie"))
                time.sleep(1)
            prev_series += series+1
        players.sort(key = lambda x: x.series_wins - x.series_losses*0.3, reverse = True)
        for ind, player in enumerate(players):
            cool_print(("" if ind > 0 else"Player      |Series Wins|Series Losses|Series Ties|Round Wins|Round Losses|Round Ties\n"+"-"*85+"\n")+str(player)+"\n"+"-"*85, 0.01)
        cool_print("...",1)
        print(f"Champion: {players[0].name}\nTotal Series Played: {sum([i for i in range(1,len(players))])}\nTotal Matches Played: {sum([i for i in range(1,len(players))])*5}")
    else:
        print("Not enough Players")

if __name__ == "__main__":
    main()