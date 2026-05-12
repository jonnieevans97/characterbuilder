from die import Die
from player import Player

def main():
    player = Player()
    player.create_stats()
    player.assign_scores()
    print(f"Strength: {player.str}")
    print(f"Dexterity: {player.dex}")
    print(f"Constitution: {player.con}")
    print(f"Intelligence: {player.int}")
    print(f"Wisdom: {player.wis}")
    print(f"Charisma: {player.cha}")




main()