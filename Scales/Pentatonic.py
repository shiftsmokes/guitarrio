
shapes = {
    "Shape 1": """
e |-5----------8-|   A(R)   C(b3)
B |-5----------8-|   E(5)   G(b7)
G |-5------7-----|   C(b3)  D(4)
D |-5------7-----|   G(b7)  A(R)
A |-5------7-----|   D(4)   E(5)
E |-5----------8-|   A(R)   C(b3)
""",

    "Shape 2": """
e |-8----------10-|  C(b3)  D(4)
B |-8----------10-|  G(b7)  A(R)
G |-7------9------|  D(4)   E(5)
D |-7------10-----|  A(R)   C(b3)
A |-7------10-----|  E(5)   G(b7)
E |-8----------10-|  C(b3)  D(4)
""",

    "Shape 3": """
e |-10---------12-|  D(4)   E(5)
B |-10---------13-|  A(R)   C(b3)
G |-9------12-----|  E(5)   G(b7)
D |-10-----12-----|  C(b3)  D(4)
A |-10-----12-----|  G(b7)  A(R)
E |-10---------12-|  D(4)   E(5)
""",

    "Shape 4": """
e |-12---------15-|  E(5)   G(b7)
B |-13---------15-|  C(b3)  D(4)
G |-12-----14-----|  G(b7)  A(R)
D |-12-----14-----|  D(4)   E(5)
A |-12-----15-----|  A(R)   C(b3)
E |-12---------15-|  E(5)   G(b7)
""",

    "Shape 5": """
e |-15---------17-|  G(b7)  A(R)
B |-15---------17-|  D(4)   E(5)
G |-14-----17-----|  A(R)   C(b3)
D |-14-----17-----|  E(5)   G(b7)
A |-15-----17-----|  C(b3)  D(4)
E |-15---------17-|  G(b7)  A(R)
"""
}

def Minor_Pentatonic():

    while True:
        scaleINP = input("Select your pentatonic box (1-5), q to quit: ")
        
        if scaleINP == 'q':
            exit()
        elif scaleINP == 'b':
            break    

        if not scaleINP.isdigit():
            print("error")
            continue

        scaleINP = int(scaleINP)

        if scaleINP == 1:
            print(shapes['Shape 1'])

        elif scaleINP == 2:
            print(shapes['Shape 2'])

        elif scaleINP == 3:
            print(shapes['Shape 3'])

        elif scaleINP == 4:
            print(shapes['Shape 4'])

        elif scaleINP == 5:
            print(shapes['Shape 5'])

        else:
            print("error")

