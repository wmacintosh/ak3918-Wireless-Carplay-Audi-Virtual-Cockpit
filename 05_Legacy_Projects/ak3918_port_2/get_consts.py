import struct
d = open("extracted/sdDongle", "rb").read()
B = 0x10000
def u32(va): return struct.unpack_from("<I", d, va - B)[0]
print("=== SetupScreen response cb (0x2ec80..0x2ee20) ===")
for va in range(0x2ec80, 0x2ee20, 4):
    print(f"  {va:#08x}: {u32(va):08x}")
print("=== Literal pool for SetupScreen (0x30200..0x30380) ===")
for va in range(0x30200, 0x30380, 4):
    print(f"  {va:#08x}: {u32(va):08x}")
print("=== Session offsets in Setup/Sink (0x654c0..0x65530 & 0x6ac00..0x6ac40) ===")
for va in list(range(0x654c0, 0x65530, 4)) + list(range(0x6c420, 0x6c4b0, 4)):
    print(f"  {va:#08x}: {u32(va):08x}")
