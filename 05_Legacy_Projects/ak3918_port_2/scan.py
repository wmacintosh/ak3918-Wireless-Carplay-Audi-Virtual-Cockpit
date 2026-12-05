import struct
d = open("extracted/sdDongle", "rb").read()
B = 0x10000
R = lambda v, r: ((v >> r) | (v << (32 - r))) & 0xffffffff
regs = [0]*16
fn = 0
for va in range(0x19100, 0xf09d0, 4):
    w = struct.unpack_from("<I", d, va - B)[0]
    if (w & 0xffff4000) == 0xe92d4000 or (w & 0xffff0000) == 0xe52de000:
        fn = va; regs = [0]*16
    elif (w & 0x0f7f0000) == 0x051f0000:
        rd, up, imm = (w >> 12) & 0xf, (w >> 23) & 1, w & 0xfff
        lva = (va + 8 + imm) if up else (va + 8 - imm)
        if 0x19100 <= lva < 0xf09d0:
            regs[rd] = struct.unpack_from("<I", d, lva - B)[0]
    elif (w & 0x0fef0ff0) == 0x008f0000:
        rd, rm = (w >> 12) & 0xf, w & 0xf
        regs[rd] = (va + 8 + regs[rm]) & 0xffffffff
    elif (w & 0x0fe00fff) == 0x0080000f:
        rd, rn = (w >> 12) & 0xf, (w >> 16) & 0xf
        regs[rd] = (va + 8 + regs[rn]) & 0xffffffff
    elif (w & 0x0fe00000) in (0x02800000, 0x02400000):
        add = (w & 0x0fe00000) == 0x02800000
        rn, rd, imm = (w >> 16) & 0xf, (w >> 12) & 0xf, R(w & 0xff, ((w >> 8) & 0xf) * 2)
        regs[rd] = (regs[rn] + (imm if add else -imm)) & 0xffffffff
    for r in regs:
        if 0xf09e0 <= r < 0x122d68:
            s = d[r-B:r-B+40].split(b"\x00")[0]
            if any(k in s for k in [b"wlcp", b"nativeDict", b"DataStream", b"AirPlayStreamKey", b"mainScreen", b"ServerSocketOpen", b"SendCommand", b"SessionSetup", b"DeriveAES", b"GetStreamSec", b"AddResponse", b"\x56\x07\x01"]):
                print(f"fn={fn:#x} va={va:#x} target={r:#x} {s[:32]}")
                regs[regs.index(r)] = 0
