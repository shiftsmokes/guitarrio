import random

notes = (
    "C", "C#/Db", "D", "D#/Eb", "E",
    "F", "F#/Gb", "G", "G#/Ab",
    "A", "A#/Bb", "B/Cb"
)

def note_gen():
    result = random.sample(notes, len(notes))
    print(" \n ".join(result))    

    while True:

        back = input('Enter to Regen|| Press b for back and q to quit: ').lower()
        if back == "b":
            break
        elif back == "q":
            exit()



        
