playing = True

class Fisherman:
    def __init__(self, rod = None):
        self.caught_fish = []
        self.pinigai = 0
        self.rod = rod

    def catch_fish(self, location):
        self.caught_fish.append(location.fish.pop(0))

    def __str__(self):
        if not self.pagautos_zuvys:
            return "Žvejas kol kas neturi pagautų žuvų."
       
        # Lentelės stulpelių plotai ir antraštė
        antraste = f"{'Pavadinimas':<15} | {'Tipas':<12} | {'Svoris (kg)':<12} | {'Kaina (€)':<10}"
        linija = "-" * len(antraste)
       
        eilutes = [antraste, linija]
       
        # Pridedame kiekvieną žuvį kaip lentelės eilutę
        for zuvis in self.pagautos_zuvys:
            eilute = f"{zuvis.pavadinimas:<15} | {zuvis.tipas:<12} | {zuvis.svoris:<12} | {zuvis.kaina:<10}"
            eilutes.append(eilute)
           
        return "\n".join(eilutes)
        

fish_types = ["SHALOWS", "RIVER", "URBAN", "SEA", "OCEAN", "DEEP_SEA"]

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

        def add_fish(self, fish):
            self.fish.append(fish)

class Rod:
    def __init__(self, name = "", possible_fish = [fish_types[0], fish_types[1]], price = 0):
        self.name = name
        self.possible_fish = possible_fish
        self.price = price


class Store:
    def __init__(self):
        self.sold_rods = []
        self.bought_fish = []

    def add_sold_rod(self, rod):
        self.sold_rods.append(rod)

    def buy_fish(self, fish):
        self.bought_fish.append(fish)


player = Fisherman(Rod("Stick", [fish_types[0], fish_types[1]], 0))
starting_area = Location("Safe shallows")

starting_area.add_fish(Fish("Peeper", 2, fish_types[0], 0.5))
starting_area.add_fish(Fish("Bladderfish", 4, fish_types[0], 0.4))
starting_area.add_fish(Fish("Gasopod", 10, fish_types[2], 5))
starting_area.add_fish(Fish("Crashfish", 1, fish_types[1], 0.25))




while playing == True:
    choice = int(input("\n\nWhat do you want to do? \n1. Go fishing \n2. Go to store \n3. Look at fish bucket \n4. Change rod \n5. See balance \n9. Exit game \n----> "))

    match choice:
        case 1:
            player.catch_fish
        case 2:
            pass
        case 3:
            pass
        case 4:
            pass
        case 5:
            pass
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