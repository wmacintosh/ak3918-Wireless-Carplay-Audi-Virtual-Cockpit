import struct
d = open("extracted/sdDongle", "rb").read()
B = 0x10000
def dump_words(s, e, lbl):
    print(f"=== {lbl} ({s:#x}..{e:#x}) ===")
    for va in range(s, e, 4):
        w = struct.unpack_from("<I", d, va - B)[0]
        print(f"  {va:#08x}: {w:08x}")
dump_words(0x3b3c0, 0x3b458, "nostrip loop in airPlayGetPropertyFromNativeHU")
dump_words(0x3c2e0, 0x3c410, "enabledFeatures in airPlayGetProperty")
dump_words(0x6a600, 0x6a650, "around AirPlayReceiverSessionSetup")
dump_words(0x6ac00, 0x6ace0, "inside AirPlayReceiverSessionSetup (CFDict calls)")
dump_words(0x5f330, 0x5f420, "inside _HandleSetup (0x5d26c)")
for va in range(0x19100, 0xf09d0, 4):
    w = struct.unpack_from("<I", d, va - B)[0]
    if (w & 0x0f000000) == 0x0b000000:
        imm = w & 0xffffff
        if imm & 0x800000: imm -= 0x1000000
        t = (va + 8 + (imm << 2)) & 0xffffffff
        if 0x6a5f0 <= t <= 0x6a640:
            print(f"BL to {t:#x} from {va:#08x}: {w:08x}")
for sym in [b"ChaCha20_Poly1305", b"chacha20_poly1305", b"Poly1305"]:
    p = 0
    while (i := d.find(sym, p)) >= 0:
        print(f"sym str @{B+i:#x}: {d[i:i+40].split(b'\\x00')[0]}")
        p = i + 1
