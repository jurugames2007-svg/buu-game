with open("Dragon Ball Z - Buu's Fury (USA).gba", "rb") as f:
    header = f.read(192)
    print(header)
