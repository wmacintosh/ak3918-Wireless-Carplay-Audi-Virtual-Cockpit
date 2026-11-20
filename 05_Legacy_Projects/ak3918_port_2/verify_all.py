import struct
d = open("extracted/sdDongle", "rb").read()
B = 0x10000
def u32(va): return struct.unpack_from("<I", d, va - B)[0]
print("=== ChaCha20 functions (0x999d0..0x9a200) ===")
for va in range(0x999d0, 0x9a200, 4):
    w = u32(va)
    if (w & 0xffff0000) in (0xe92d0000, 0xe52d0000):
        print(f"  fn @ {va:#08x}: {w:08x}")
    if (w & 0x0f000000) == 0x0b000000:
        imm = w & 0xffffff
        if imm & 0x800000: imm -= 0x1000000
        print(f"    bl @ {va:#08x} -> {(va+8+(imm<<2))&0xffffffff:#x}")
print("=== SetupScreen struct offsets (0x2f6b8..0x2fd00) ===")
for va in range(0x2f6b8, 0x2fd00, 4):
    w = u32(va)
    if (w & 0x0c000000) == 0x04000000 or (w & 0x0e000000) == 0x02000000 or (w & 0x0f000000) == 0x0b000000:
        print(f"  {va:#08x}: {w:08x}")
print("=== SetupScreen callback (0x30520..0x30800) ===")
for va in range(0x30520, 0x30800, 4):
    w = u32(va)
    print(f"  {va:#08x}: {w:08x}")
