import struct
d = open("extracted/sdDongle", "rb").read()
B = 0x10000
def dump_bl(start, end, label):
    print(f"=== {label} ({start:#x}..{end:#x}) ===")
    for va in range(start, end, 4):
        w = struct.unpack_from("<I", d, va - B)[0]
        if (w & 0x0f000000) in (0x0b000000, 0x0a000000):
            imm = w & 0xffffff
            if imm & 0x800000: imm -= 0x1000000
            t = (va + 8 + (imm << 2)) & 0xffffffff
            kind = "BL" if (w & 0x01000000) else "B "
            print(f"  {va:#08x}: {w:08x}  {kind} {t:#x} (cond={w>>28:x})")
dump_bl(0x3b210, 0x3b8a8, "airPlayGetPropertyFromNativeHU (nostrip)")
dump_bl(0x3c2e0, 0x3c688, "airPlayGetProperty (enabledFeatures)")
dump_bl(0x2f6b8, 0x30520, "AirplayClientSendCmdSetupScreen (helpers)")
for va in range(0x19100, 0xf09d0, 4):
    w = struct.unpack_from("<I", d, va - B)[0]
    if (w & 0x0f000000) == 0x0b000000:
        imm = w & 0xffffff
        if imm & 0x800000: imm -= 0x1000000
        if (va + 8 + (imm << 2)) == 0x6a610:
            print(f"CALLER of Setup(0x6a610) at {va:#08x}: {w:08x}")
dump_bl(0x3b210, 0x3b8a8, "airPlayGetPropertyFromNativeHU (nostrip)")
dump_bl(0x3c2e0, 0x3c688, "airPlayGetProperty (enabledFeatures)")
dump_bl(0x2f6b8, 0x30520, "AirplayClientSendCmdSetupScreen (helpers)")
for va in range(0x19100, 0xf09d0, 4):
    w = struct.unpack_from("<I", d, va - B)[0]
    if (w & 0x0f000000) == 0x0b000000:
        imm = w & 0xffffff
        if imm & 0x800000: imm -= 0x1000000
        if (va + 8 + (imm << 2)) == 0x6a610:
            print(f"CALLER of Setup(0x6a610) at {va:#08x}: {w:08x}")
