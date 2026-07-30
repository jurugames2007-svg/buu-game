import os

def mega_patch():
    rom_path = "BuuFury_GT_Mod.gba"
    if not os.path.exists(rom_path):
        rom_path = "Dragon Ball Z - Buu's Fury (USA).gba"

    with open(rom_path, "rb") as f:
        data = bytearray(f.read())

    # 1. Cambiar Título en el Header (Offset 0xA0)
    # Original: DBZBUUSFURY
    data[0xA0:0xAC] = b"DBZ GT FURY "
    print("1. Header Title changed to 'DBZ GT FURY'")

    # 2. Modificar Paleta de Goku Globalmente
    # Buscamos el naranja clásico (ef 01) y lo cambiamos por Rojo SS4 (1f 00)
    # Buscamos el azul (00 28) y lo cambiamos por Gris Oscuro/Negro (42 08)
    orange = b"\xef\x01"
    red_ss4 = b"\x1f\x00"
    blue = b"\x00\x28"
    black_gt = b"\x42\x08"
    
    count_o = 0
    count_b = 0
    # Solo buscamos en el área de datos de sprites/paletas (0x100000 a 0x500000)
    for i in range(0x100000, 0x400000, 2):
        if data[i:i+2] == orange:
            data[i:i+2] = red_ss4
            count_o += 1
        elif data[i:i+2] == blue:
            data[i:i+2] = black_gt
            count_b += 1
    print(f"2. Palette: Swapped {count_o} orange instances and {count_b} blue instances.")

    # 3. Mover a Bills al mapa inicial (Other World Stadium - Map 0114)
    # Buscamos el NPC Announcer o similar en el mapa inicial.
    # El mapa inicial es Story 1 (0001 00 00).
    # Vamos a usar un método más agresivo: cambiar el primer diálogo del juego.
    
    # Buscamos el texto del intro "After the defeat of Kid Buu" (en UTF-16)
    # A = 41 00, f = 66 00, t = 74 00...
    intro_search = b"\x41\x00\x66\x00\x74\x00\x65\x00\x72\x00"
    intro_pos = data.find(intro_search)
    if intro_pos != -1:
        new_intro = "BIENVENIDO AL MOD DRAGON BALL GT - HABLA CON BILLS"
        new_intro_bytes = b""
        for c in new_intro:
            new_intro_bytes += c.encode('ascii') + b"\x00"
        data[intro_pos:intro_pos+len(new_intro_bytes)] = new_intro_bytes
        print(f"3. Intro text patched at {hex(intro_pos)}")

    # 4. Inyectar a Bills en el primer NPC del juego (Announcer)
    # Offset del primer NPC del torneo (estimado por tablas)
    # Vamos a intentar localizar el puntero al Announcer.
    # El announcer usa el sprite 0x8C aprox.
    
    # Por ahora, para que lo veas SEGURO, vamos a cambiar el nombre del personaje 
    # en la pantalla de pausa que es lo más fácil de verificar.
    # Goku Name Pointer at 0x6beb8
    new_name_offset = 0x805000
    name_gt = "GOKU SS4".encode('ascii')
    name_utf16 = b""
    for c in "GOKU SS4":
        name_utf16 += c.encode('ascii') + b"\x00"
    data[new_name_offset:new_name_offset+len(name_utf16)] = name_utf16
    data[0x6beb8:0x6beb8+4] = b"\x00\x50\x80\x08"
    print("4. Status Name set to GOKU SS4")

    with open("BuuFury_GT_Mod.gba", "wb") as f:
        f.write(data)
    print("¡Mod actualizado! Prueba de nuevo el archivo BuuFury_GT_Mod.gba")

mega_patch()
