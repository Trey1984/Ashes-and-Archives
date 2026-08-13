#ASHES AND ARCHIVES - A Terminal based relic manager game
import os

relics = []

def clearTerminal():
    os.system('clear')

def showmenu():
    menuRunning = True
    while menuRunning:
        print("--------------------------------")
        print("           RELIC MENU")
        print("--------------------------------")
        print("1. Catalog a relic")
        print("2. View the calalog")
        print("3. Exit archive")
        print("--------------------------------")
        menuChoice = input("Select an option (1-3:) ")
        if menuChoice not in ("1","2","3"):
            print("Not a valid menu option.  Please try again")
        elif menuChoice == "1":
            print("WIP")
            menuRunning = False
        elif menuChoice == "2":
            print("WIP")
            menuRunning = False
        elif menuChoice == "3":
            print("WIP")
            menuRunning = False

def main():
    relicCount = len(relics)
    print("ASHES & ARCHIVES")
    print("Way less fun than hookers & blow")
    curatorName = input("Name of the archive curator: ")
    print(f"Welcome {curatorName}")
    print("Archive status: UNCATALOGUED")
    print(f"Relics recovered: {relicCount}")
    showmenu()
    

clearTerminal()
main()
