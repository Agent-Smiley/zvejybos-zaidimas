playing = True

class Fisherman:
    def __init__(self, rod = None):
        self.caught_fish = []
        self.money = 0
        self.rod = rod

    def catch_fish(self, location):
        caught_fish = location.get_fish(self.rod)
        if caught_fish != None:
            self.caught_fish.append(caught_fish)
        else:
            print("bad Rod")

    def sell_all_fish(self, store):
        for i in range(len(self.caught_fish)):
            self.money += store.buy_fish(self.caught_fish.pop(0))

    def __str__(self):
        if not self.caught_fish:
            return "Žvejas kol kas neturi pagautų žuvų."
       
        # Lentelės stulpelių plotai ir antraštė
        antraste = f"{'Name':<15} | {'Type':<12} | {'Weight (kg)':<12} | {'Price (€)':<10}"
        linija = "-" * len(antraste)
       
        eilutes = [antraste, linija]
       
        # Pridedame kiekvieną žuvį kaip lentelės eilutę
        for zuvis in self.caught_fish:
            eilute = f"{zuvis.name:<15} | {zuvis.type:<12} | {zuvis.weight:<12} | {zuvis.price:<10}"
            eilutes.append(eilute)
           
        return "\n".join(eilutes)
        

fish_types = ["SHALOWS", "RIVER", "URBAN", "SEA", "OCEAN", "DEEP_SEA", "LEVIATHAN"]

class Fish:
    def __init__(self, name = "", sell_price = 0, fish_type = fish_types[0], weight = 0):
        self.name = name
        self.price = sell_price
        self.type = fish_type
        self.weight = weight

    def __str__(self):
        return f"{self.name} | {self.price} | {self.weight}kg"

location_types = ["RIVER", "URBAN", "SEA", "OCEAN"]

class Location:
    def __init__(self, name = "", possible_fish = [fish_types[0], fish_types[1]]):
        self.name = name
        self.possible_fish = possible_fish
        self.fish = []

    def add_fish(self, fish):
        self.fish.append(fish)

    def get_fish(self, rod):
        for fish in self.fish:
            if fish.type in rod.possible_fish:
                self.fish.remove(fish)
                return fish

class Rod:
    def __init__(self, name = "", possible_fish = [fish_types[0], fish_types[1]], price = 0):
        self.name = name
        self.possible_fish = possible_fish
        self.price = price


class Store:
    def __init__(self, name = ""):
        self.sold_rods = []
        self.bought_fish = []

    def add_sold_rod(self, rod):
        self.sold_rods.append(rod)

    def buy_fish(self, fish):
        self.bought_fish.append(fish)
        return fish.price


player = Fisherman(Rod("Stick", [fish_types[0], fish_types[1]], 0))
better_rod = Rod("Better Rod", [fish_types[0], fish_types[1], fish_types[2], fish_types[3], fish_types[4]], 5)
starting_area = Location("Safe shallows")
further = Location("Danger zone")
void = Location("The void")

starting_area.add_fish(Fish("Peeper", 2, fish_types[0], 0.5))
starting_area.add_fish(Fish("Bladderfish", 4, fish_types[0], 0.4))
starting_area.add_fish(Fish("Gasopod", 10, fish_types[2], 5))
starting_area.add_fish(Fish("Crashfish", 1, fish_types[1], 0.25))


further.add_fish(Fish("Sand Shark", 20, fish_types[3], 5))
further.add_fish(Fish("Reaper Leviathan", 200, fish_types[6], 70))
further.add_fish(Fish("Ghost Leviathan", 250, fish_types[6], 90))
further.add_fish(Fish("Bone Shark", 25, fish_types[3], 7))



void.add_fish(Fish("Ghost Leviathan", 200, fish_types[6], 70))
void.add_fish(Fish("Ghost Leviathan", 250, fish_types[6], 90))
void.add_fish(Fish("Ghost Leviathan", 300, fish_types[6], 100))
void.add_fish(Fish("Ghost Leviathan", 350, fish_types[6], 110))
void.add_fish(Fish("Ghost Leviathan", 400, fish_types[6], 140))
void.add_fish(Fish("Ghost Leviathan", 450, fish_types[6], 160))
void.add_fish(Fish("Ghost Leviathan", 500, fish_types[6], 180))
void.add_fish(Fish("Ghost Leviathan", 550, fish_types[6], 200))
void.add_fish(Fish("Ghost Leviathan", 600, fish_types[6], 220))
void.add_fish(Fish("Baby empreror Leviathan", 2000, fish_types[6], 500))
void.add_fish(Fish("Emperor Leviathan", 10000, fish_types[6], 1000))




store = Store("Tvikses zuvys")


while playing == True:
    choice = int(input("\n\nWhat do you want to do? \n1. Go fishing \n2. Go to store \n3. Look at fish bucket \n4. Change rod \n5. See balance \n9. Exit game \n----> "))

    match choice:
        case 1:
            player.catch_fish(starting_area)
            print(player)
        case 2:
            choice = int(input("\n==================\nWhat you want? \n1. Sell fish \n2. Buy rod\n=================\n----->"))
            match choice:
                case 1:
                    player.sell_all_fish(store)
                case 2:
                    pass
                case _:
                    print("no comprendre")
        case 3:
            print(player)
        case 4:
            pass
        case 5:
            print(f"You have: {player.money} Eur")
        case 9:
            sure = input("Are you sure? write yes")
            if sure == "yes":
                print("ok bye :)")
                # playing = False
                break
            else:
                print("ok")
        case _:
            print("no.")