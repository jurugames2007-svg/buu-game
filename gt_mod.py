import os

def patch_rom():
    rom_in = "Dragon Ball Z - Buu's Fury (USA).gba"
    rom_out = "BuuFury_GT_Mod.gba"
    
    # 1. Expand to 16MB first
    with open(rom_in, "rb") as f:
        data = bytearray(f.read())
    
    if len(data) < 16 * 1024 * 1024:
        data += b'\xff' * (16 * 1024 * 1024 - len(data))
    
    # 2. Goku SS4 Palette
    # Target palette at 0x181e38 (approx)
    # Orange (ef 01) -> Red (1f 00)
    # Blue (00 28) -> Dark Blue/Red (05 00)
    palette_offset = 0x181e38
    # We'll just search for the specific 10-byte sequence to be safe
    target_seq = b"\x00\x28\x4d\x19\xef\x01"
    pos = data.find(target_seq)
    if pos != -1:
        data[pos+4:pos+6] = b"\x1f\x00" # Orange to Red
        data[pos:pos+2] = b"\x05\x00"   # Blue to Darker
        print(f"Goku Palette patched at {hex(pos)}")

    # 3. Goku Name Change
    # Original name "Goku" at 0x583dc
    # Pointer to name at 0x6beb8 (dc 83 05 08)
    new_name_offset = 0x801000
    new_name = "Goku SS4".encode('ascii')
    # Convert to UTF-16 style (char + 00)
    new_name_utf16 = b""
    for c in "Goku SS4":
        new_name_utf16 += c.encode('ascii') + b"\x00"
    new_name_utf16 += b"\x00\x00"
    
    data[new_name_offset:new_name_offset+len(new_name_utf16)] = new_name_utf16
    
    # Update pointer at 0x6beb8 to point to 0x08801000
    # Pointer: 00 10 80 08
    data[0x6beb8:0x6beb8+4] = b"\x00\x10\x80\x08"
    print("Goku Name patched to 'Goku SS4'")

    # 4. Bills NPC & Dialogue
    # Use NPC at 0x74338 (Welcome NPC)
    dialogue_offset = 0x802000
    bills_dialogue = "Bills: I have unlocked your GT Power! Go to the school to fight Buu!"
    dialogue_data = b"\x00" * 16 + b"\x03\x00"
    for c in bills_dialogue:
        dialogue_data += c.encode('ascii') + b"\x00"
    dialogue_data += b"\x00\x00"
    
    data[dialogue_offset:dialogue_offset+len(dialogue_data)] = dialogue_data
    
    # NPC Hijack
    npc_offset = 0x74338
    data[npc_offset+12:npc_offset+16] = b"\x00\x20\x80\x08" # Dialogue Pointer
    data[npc_offset+16] = 0x12 # Sprite ID (Supreme Kai / Bills)
    print("Bills NPC added to West City")

    # 5. GT Warp (School -> Final Battle)
    # Warp at 0x271280 (Orange Star High School)
    # Target Map: 0x000F (Bossfight Majin Buu vs Gotenks)
    # Original: 00030a00...
    data[0x271280] = 0x0F
    print("GT Warp active: School now leads to Majin Buu Final Battle!")

    with open(rom_out, "wb") as f:
        f.write(data)
    print(f"Mod successfully created: {rom_out}")

if __name__ == "__main__":
    patch_rom()
