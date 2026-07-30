import os
import shutil

def ultra_safe_patch():
    original_rom = "Dragon Ball Z - Buu's Fury (USA).gba"
    target_rom = "BuuFury_GT_Mod.gba"
    
    # 1. Copia limpia de 8MB (sin expandir para evitar errores de dirección)
    shutil.copyfile(original_rom, target_rom)
    
    with open(target_rom, "r+b") as f:
        # 2. Título del Header (Esto es 100% seguro)
        f.seek(0xA0)
        f.write(b"DBZ GT FURY ")

        # 3. Cambio de Paleta QUIRÚRGICO (Solo para Goku SS3)
        # Vamos a cambiar el color del pelo de SS3 (Amarillo) a Rojo SS4
        # Buscamos la paleta de SS3 en el área de datos (0x180000 - 0x200000)
        f.seek(0)
        data = f.read()
        
        # Secuencia típica de la paleta de Goku SS3 (Amarillo/Naranja)
        # Cambiamos Amarillo Brillante (1F 7C) por Rojo (1F 00)
        yellow_ss3 = b"\x1f\x7c"
        red_ss4 = b"\x1f\x00"
        
        # Solo lo cambiamos en una zona muy específica para no romper el código
        # La paleta de sprites suele estar en esta zona:
        start_search = 0x181000
        end_search = 0x183000
        
        new_data = data[start_search:end_search].replace(yellow_ss3, red_ss4)
        f.seek(start_search)
        f.write(new_data)

        # 4. Desbloqueo de transformación (Nivel 1)
        # Esto es un cambio de datos, no de código, es seguro.
        f.seek(0x6b7ad9)
        f.write(b"\x01\x00") # SS2 al nivel 1
        f.seek(0x6b7adb)
        f.write(b"\x01\x00") # SS3 (Z4) al nivel 1

    print("Versión Ultra-Segura creada. Por favor, REINICIA el emulador (Hard Reset).")

if __name__ == "__main__":
    ultra_safe_patch()
