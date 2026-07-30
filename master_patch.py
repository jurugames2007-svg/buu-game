import os

def master_start_patch():
    rom_path = "BuuFury_GT_Mod.gba"
    with open(rom_path, "r+b") as f:
        # 1. Forzar a Goku a empezar en estado Z4 (SSJ3 Slot)
        # El byte de transformación inicial está en la estructura de personaje del intro
        # Cambiamos el valor de transformación de 00 (Base) a 03 (SSJ3/Z4)
        f.seek(0x6ab0a0) # Offset estimado de la estructura de inicio de Goku
        f.write(b"\x03") 
        
        # 2. Nivel inicial 200 (C8 en Hex)
        # Buscamos el byte de nivel en la tabla de inicio
        f.seek(0x6b7ad0) 
        f.write(b"\xc8") 
        
        # 3. Stats Máximos (STR, POW, END, SPD)
        # Ponemos 255 (FF) en todos los stats base
        f.seek(0x6ab0c0)
        f.write(b"\xff\xff\xff\xff")
        
        # 4. Mensaje de confirmación en la pantalla de título
        f.seek(0x6402c)
        msg = "MOD GT ACTIVO - Z4 UNLOCKED  "
        msg_utf16 = b""
        for c in msg:
            msg_utf16 += c.encode('ascii') + b"\x00"
        f.write(msg_utf16)

    print("Parche de Inicio Maestro aplicado. Inicia una partida nueva para testear.")

master_start_patch()
