offset = 0x6b6ccc
with open("Dragon Ball Z - Buu's Fury (USA).gba", "rb") as f:
    f.seek(offset)
    data = f.read(16)
    print(data.hex())
