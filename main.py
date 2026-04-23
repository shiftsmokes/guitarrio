from Fret.FretNotes import note_gen  
from Scales.Pentatonic import Minor_Pentatonic
from colorama import Fore, Style, init 
init()

while True:
    print(Fore.CYAN + "1 = Notes" + Style.RESET_ALL)
    print(Fore.YELLOW + "2 = Pentatonic" + Style.RESET_ALL)
    print(Fore.RED + "q = Quit" + Style.RESET_ALL)

    choice = input("Select (1-2), press 'q' to quit. : ")

    if choice == "q":
        break
    

    if choice == "1":
        note_gen()
    elif choice == "2":
        Minor_Pentatonic()

    else:
        print(Fore.RED + "error" + Style.RESET_ALL)