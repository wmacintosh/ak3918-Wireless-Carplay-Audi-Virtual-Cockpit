import struct
d = open("extracted/sdDongle", "rb").read()
B = 0x10000
def u32(va): return struct.unpack_from("<I", d, va - B)[0]
for va in [0x3c340, 0x3c39c, 0x3c3c8, 0x3c3f4]:
    w = u32(va); imm = w & 0xfff; up = (w >> 23) & 1
    lva = (va + 8 + imm) if up else (va + 8 - imm)
    lw = u32(lva)
    print(f"insn@{va:#x} lit@{lva:#x}={lw:#x} base={(va+12+lw)&0xffffffff:#x}")
for s in [b"chacha20_poly1305_init", b"chacha20_poly1305_add_aad", b"chacha20_poly1305_decrypt", b"chacha20_poly1305_verify", b"DataStream-Salt"]:
    i = d.find(s)
    print(f"str {s.decode()} @ {B+i:#x}")
for va in range(0x19100, 0xf09d0, 4):
    w = u32(va)
    if (w & 0xffff4000) == 0xe92d4000 or (w & 0xffff0000) == 0xe52de000: fn = va
    if (w & 0x0f7f0000) == 0x051f0000:
        lva = (va + 8 + (w & 0xfff)) if ((w >> 23) & 1) else (va + 8 - (w & 0xfff))
        if 0x19100 <= lva < 0xf09d0:
            lw = u32(lva)
            if 0x107b00 <= (va + 12 + lw) <= 0x107c60 or 0x107b00 <= (va + 16 + lw) <= 0x107c60:
                print(f"chacha ref in fn={fn:#x} at {va:#x}")
for fn_va in [0x7ca74, 0x83568, 0xa11d8, 0x99000, 0x99800]:
    print(f"--- around {fn_va:#x} ---")
    for a in range(fn_va, fn_va + 0x180, 4):
        w = u32(a)
        if (w & 0xffff4000) == 0xe92d4000 or (w & 0xffff0000) == 0xe52de000:
            print(f"  fn start @ {a:#x}: {w:08x}")
