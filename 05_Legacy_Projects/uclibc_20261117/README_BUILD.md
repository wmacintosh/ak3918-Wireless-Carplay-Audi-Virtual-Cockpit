# AK3918 ARM/uClibc source-only build kit

The firmware uses ARM926EJ-S ARMv5TEJ, 32-bit EABI **soft-float**, `/lib/ld-uClibc.so.0` and `libc.so.0`. Zig's `arm-linux-musleabi` default is **not compatible by assumption** and has been removed.

## Requirements

You must supply a real ARMv5TE/uClibc cross-compiler and matching headers, libraries, and sysroot for this particular dongle. A Linux/glibc cross-compiler and Apple's macOS toolchain are not substitutes. Building the hook without an actual target uClibc sysroot is not considered a successful port.

Set `AK_UCLIBC_CC` to the cross-compiler command. Example (replace with your actual toolchain):

```sh
export AK_UCLIBC_CC=/path/to/arm-uclibc-linux-gcc
python3 build_hook.py
python3 check_repaired.py
```

The build **fails closed** if the compiler is missing, or if the hook has a different C runtime SONAME, ARM machine, soft-float ABI, constructor or shim symbol. It does not copy prebuilt musl `libSdH.so` into the new archive.

## Known limitations

- Static validation cannot show that libc symbols or threading ABI resolve correctly on the actual firmware.
- The ARM function offsets/struct sizes in `altscreen.c` need runtime validation.
- A constructor writing the hook slot does not guarantee safe use of the slot.
- The ELF string-table repair needs dynamic-loader testing in a recoverable environment.
- This kit deliberately **does not contain a flashable firmware TAR**. Never install a test build without backup and verified recovery procedure.
