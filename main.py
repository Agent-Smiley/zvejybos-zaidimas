playing = True

class Player:
    def __init__(self, rod = None):
        self.fish_caught = []
        self.pinigai = 0
        self.rod = rod

fish_types = ["SHALOWS", "RIVER", "URBAN", "SEA", "OCEAN", "DEEP_SEA"]

class Fish:
    def __init__(self, name = "", sell_price = 0, fish_type = fish_types[0], weight = 0):
        self.name = name
        self.price = sell_price
        self.type = fish_type
        self.weight = weight

location_types = ["RIVER", "URBAN", "SEA", "OCEAN"]

class Location:
    def __init__(self, name = "", possible_fish = [fish_types[0], fish_types[1]], price = 0):
        self.name = name
        self.possible_fish = possible_fish
        self.price = price

        def add_fish(self, fish):
            self.fish.append(fish)


class Store:
    def __init__(self):
        self.sold_rods = []
        self.bought_fish = []

    def add_sold_rod(self, rod):
        self.sold_rods.append(rod)

    def buy_fish(self, fish):
        self.bought_fish.append(fish)



while playing == True:
    choice = int(input("\n\nWhat do you want to do? \n1. Go fishing \n2. Go to store \n3. Look at fish bucket \n4. Change rod \n5. See balance \n9. Exit game \n----> "))

    match choice:
        case 1:
            pass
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