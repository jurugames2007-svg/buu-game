import os

def apply_z4_test():
    rom_path = "BuuFury_GT_Mod.gba"
    with open(rom_path, "rb") as f:
        data = bytearray(f.read())

    # 1. Rename Vegito to "Goku SS4" (Z_4)
    # Search for "Vegito" in UTF-16
    vegito_search = b"V\x00e\x00g\x00i\x00t\x00o\x00"
    v_pos = data.find(vegito_search)
    if v_pos != -1:
        new_name = "Goku SS4"
        new_name_bytes = b""
        for c in new_name:
            new_name_bytes += c.encode('ascii') + b"\x00"
        data[v_pos:v_pos+len(new_name_bytes)] = new_name_bytes
        print(f"Vegito renamed to Goku SS4 at {hex(v_pos)}")

    # 2. Setup "Z_4" Transformation Logic (Bills)
    # We'll make Bills give you the "Goku SS4" character.
    # The character ID is at RAM 03001068.
    # To do this via NPC dialogue, we'd need to trigger a script.
    # Instead, let's make a "Z_4 Portal" in West City.
    # If you step on a specific tile (the school door), you become SS4.
    
    # Actually, let's just modify the SS3 transformation to BE SS4.
    # And we'll change the name "Super Saiyan 3" to "Super Saiyan 4 (Z_4)"
    ss3_search = b"S\x00u\x00p\x00e\x00r\x00 \x00S\x00a\x00i\x00y\x00a\x00n\x00 \x003\x00"
    ss3_pos = data.find(ss3_search)
    if ss3_pos != -1:
        new_label = "Super Saiyan 4 (Z4)"
        new_label_bytes = b""
        for c in new_label:
            new_label_bytes += c.encode('ascii') + b"\x00"
        # We need to make sure we don't overflow the original text space
        # or use the expanded space.
        # Let's use expanded space for safety.
        z4_text_offset = 0x810000
        data[z4_text_offset:z4_text_offset+len(new_label_bytes)] = new_label_bytes
        
        # We need to find the pointer to SS3 text and change it.
        ss3_ptr = (0x08000000 + ss3_pos).to_bytes(4, 'little')
        ptr_pos = data.find(ss3_ptr)
        if ptr_pos != -1:
            data[ptr_pos:ptr_pos+4] = (0x08810000).to_bytes(4, 'little')
            print(f"SS3 Menu renamed to SS4 (Z4) at pointer {hex(ptr_pos)}")

    # 3. Modify SS3 Sprites to be SS4
    # Goku SS3 Sprite Table starts at 0x6ad514 (ROM address)
    # We'll copy these to 0x820000 and modify them.
    ss3_table_offset = 0x6ad514
    ss3_table = data[ss3_table_offset:ss3_table_offset + 252]
    
    # For now, let's just change the PALETTE of SS3 to be SS4-like.
    # SS3 has long hair, which matches SS4 better than base Goku.
    # SS3 Palette is usually different. Let's find it.
    # Long hair (Yellow) -> Dark Red.
    # We'll search for the Yellow of SS3 hair (approx 0x03FF or similar in GBA RGB)
    # Yellow is often FF 7F or 1F 7C.
    
    yellow = b"\x1f\x7c" # Bright yellow
    dark_red = b"\x05\x00"
    
    count = 0
    for i in range(0x180000, 0x400000, 2):
        if data[i:i+2] == yellow:
            data[i:i+2] = dark_red
            count += 1
    print(f"SS3 Hair Palette changed to SS4 Red in {count} places.")

    # 4. GT Expansion Test: Change Map
    # Change West City (School) portal to lead to a "GT Arena"
    # We'll use the World Tournament arena but rename it.
    data[0x271280] = 0x14 # Other World Stadium (where GT tests happen)

    with open("BuuFury_GT_Mod.gba", "wb") as f:
        f.write(data)
    print("Z_4 Test Mod Ready!")

apply_z4_test()
