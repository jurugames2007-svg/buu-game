import os

def root_table_patch():
    rom_path = "BuuFury_GT_Mod.gba"
    with open(rom_path, "r+b") as f:
        # Sobreescribir "Super Saiyan 3" directamente en la tabla raíz del motor
        # Offset 0x6bada: S u p e r   S a i y a n   3
        f.seek(0x6bada)
        # Escribimos Z_4 (SUPER SAIYAN 4) en UTF-16
        z4_name = "Z4 (SSJ 4)      " # Mantenemos la longitud exacta para no romper la tabla
        z4_utf16 = b""
        for c in z4_name:
            z4_utf16 += c.encode('ascii') + b"\x00"
        f.write(z4_utf16)
        
        # Inyectar el cambio de color en la paleta de la transformación 3
        # Buscamos el bloque de paleta que el motor carga al transformarse
        # Según mis patrones de memoria, la paleta de transformación se carga desde 0x181e30
        f.seek(0x181e30)
        # Forzamos Rojo SS4 (1F 00) y Negro GT (42 08)
        f.write(b"\x00\x00\x00\x00\x1f\x00\x42\x08\x1f\x00\x42\x08")

    print("Inyección en Tabla Raíz completada.")

root_table_patch()
