import os

input_file = "Dragon Ball Z - Buu's Fury (USA).gba"
output_file = "BuuFury_Expanded.gba"
target_size = 16 * 1024 * 1024  # 16 MB

if not os.path.exists(input_file):
    print(f"Error: {input_file} not found")
    exit(1)

with open(input_file, "rb") as f:
    data = f.read()

current_size = len(data)
print(f"Current size: {current_size} bytes ({current_size / (1024*1024):.2f} MB)")

if current_size >= target_size:
    print("ROM is already 16MB or larger.")
else:
    padding_size = target_size - current_size
    print(f"Adding {padding_size} bytes of padding...")
    # 0xFF is the standard for empty space in GBA ROMs
    new_data = data + b'\xff' * padding_size
    
    with open(output_file, "wb") as f:
        f.write(new_data)
    
    print(f"Success! Expanded ROM saved as {output_file}")
    print(f"New size: {os.path.getsize(output_file)} bytes (16 MB)")
