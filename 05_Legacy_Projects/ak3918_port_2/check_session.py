import struct
d = open("extracted/sdDongle", "rb").read()
B = 0x10000
for va in range(0x6a610, 0x6dd00, 4):
    w = struct.unpack_from("<I", d, va - B)[0]
    if (w & 0x0f000000) == 0x0b000000:
        imm = w & 0xffffff
        if imm & 0x800000: imm -= 0x1000000
        t = (va + 8 + (imm << 2)) & 0xffffffff
        if t in (0xb709c, 0x654c0, 0x73e84, 0x652d4):
            print(f"Call to {t:#x} at {va:#08x}:")
            for a in range(va - 32, va + 16, 4):
                print(f"  {a:#08x}: {struct.unpack_from('<I', d, a - B)[0]:08x}")
