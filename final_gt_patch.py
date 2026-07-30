import os

def final_gt_test_patch():
    rom_path = "BuuFury_GT_Mod.gba"
    with open(rom_path, "r+b") as f:
        # 1. Unlock SS4 (Z4) at Level 1
        # Reemplazamos el requisito de nivel 150 (96 00) por nivel 1 (01 00)
        # El offset que encontramos fue 0x6b7adb
        f.seek(0x6b7adb)
        f.write(b"\x01\x00")
        
        # También bajamos el nivel de SS2 (8C 00 -> 01 00)
        f.seek(0x6b7ad9)
        f.write(b"\x01\x00")
        print("Transformations unlocked at Level 1.")

        # 2. Cambiar el nombre del ataque Kamehameha a "10x Kamehameha" (GT style)
        k_search = b"K\x00a\x00m\x00e\x00h\x00a\x00m\x00e\x00h\x00a\x00"
        f.seek(0)
        data = f.read()
        k_pos = data.find(k_search)
        if k_pos != -1:
            new_k = "10x Kamehameha"
            new_k_bytes = b""
            for c in new_k:
                new_k_bytes += c.encode('ascii') + b"\x00"
            f.seek(k_pos)
            f.write(new_k_bytes)
            print("Kamehameha renamed to 10x Kamehameha")

    print("GT expansion test patch complete.")

final_gt_test_patch()
