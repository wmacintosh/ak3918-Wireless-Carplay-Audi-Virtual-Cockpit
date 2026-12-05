import struct
d = open("extracted/sdDongle", "rb").read()
B = 0x10000
def u32(va): return struct.unpack_from("<I", d, va - B)[0]
for va in [0x6ac08, 0x6ac28, 0x6ac38, 0x6c0a4, 0x6c434, 0x6c470, 0x6c488, 0x6d4d4, 0x2ecb0, 0x2ecf4, 0x2ecfc, 0x2ed4c, 0x2ed68, 0x2ed78, 0x2eda0, 0x2edb4, 0x2edc4]:
    w = u32(va); imm = w & 0xffffff
    if imm & 0x800000: imm -= 0x1000000
    print(f"BL @ {va:#08x} -> {(va+8+(imm<<2))&0xffffffff:#x}")
for va in [0x2f7c4, 0x2f7c8, 0x2f7cc, 0x2f864, 0x2f878, 0x2f88c, 0x2fa08, 0x2fa18, 0x2fb40, 0x2fb84, 0x2fb94]:
    w = u32(va); lva = (va + 8 + (w & 0xfff))
    print(f"insn @ {va:#08x} lit@{lva:#x} = {u32(lva):#010x}")
for va in range(0x2f948, 0x2f9e4, 4):
    print(f"uuid_block @ {va:#08x}: {u32(va):08x}")
