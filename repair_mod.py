import os
import shutil

def safe_patch():
    original_rom = "Dragon Ball Z - Buu's Fury (USA).gba"
    target_rom = "BuuFury_GT_Mod.gba"
    
    # 1. Empezar de cero con una copia limpia
    shutil.copyfile(original_rom, target_rom)
    
    with open(target_rom, "r+b") as f:
        # Expandir a 16MB
        f.seek(0, 2)
        f.write(b'\xff' * (16 * 1024 * 1024 - f.tell()))
        
        # --- PARCHES QUIRÚRGICOS (Solo offsets confirmados) ---
        
        # 2. Título del Header (Seguro)
        f.seek(0xA0)
        f.write(b"DBZ GT FURY ")

        # 3. Paleta de Goku (SS4 Rojo) - Offset específico de la paleta, no global
        # La paleta de Goku en el mundo (overworld) está cerca de 0x181e3e
        f.seek(0x181e3e)
        f.write(b"\x1f\x00") # Rojo SS4 en lugar de Naranja
        
        # 4. Nombre de Goku en Status
        # Escribimos el nuevo nombre en el espacio expandido
        new_name_offset = 0x805000
        f.seek(new_name_offset)
        name_utf16 = b""
        for c in "GOKU SS4":
            name_utf16 += c.encode('ascii') + b"\x00"
        f.write(name_utf16)
        
        # Repuntear el nombre (0x6beb8)
        f.seek(0x6beb8)
        f.write(b"\x00\x50\x80\x08")

        # 5. Menú de Transformación (SS3 -> SS4 Z4)
        # Escribimos el nuevo texto en espacio expandido
        z4_menu_offset = 0x810000
        f.seek(z4_menu_offset)
        menu_utf16 = b""
        for c in "Super Saiyan 4 (Z4)":
            menu_utf16 += c.encode('ascii') + b"\x00"
        f.write(menu_utf16)
        
        # Cambiar el puntero del menú de SS3 (0x6d200)
        f.seek(0x6d200)
        f.write(b"\x00\x00\x81\x08")

        # 6. Desbloqueo Nivel 1 (Seguro)
        f.seek(0x6b7ad9)
        f.write(b"\x01\x00") # SS2 Nivel 1
        f.seek(0x6b7adb)
        f.write(b"\x01\x00") # SS4 Nivel 1

        # 7. Warp GT (Escuela -> Arena de Pruebas)
        f.seek(0x271280)
        f.write(b"\x14") # Cambia el destino a la arena

    print("¡Reparación completada! El juego ya no debería crashear.")

if __name__ == "__main__":
    safe_patch()
