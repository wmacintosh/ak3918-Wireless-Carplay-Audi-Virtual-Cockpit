#!/usr/bin/env python3
"""Static assertions for experimental AK3918 firmware (not an on-device test)."""
import struct, subprocess, pathlib, tarfile
base=pathlib.Path(__file__).resolve().parent
exe=base/'modified/sdDongle'; hook=base/'modified/libSdH.so'; archive=base/'ak_hook.tar'
readelf='readelf'
def out(*opts):return subprocess.check_output([readelf,*opts,str(exe)],text=True)
dyn=out('-d'); ph=out('-l')
assert 'Shared library: [libSdH.so]' in dyn
assert 'Library runpath: [$ORIGIN]' in dyn
assert '0x123434' in dyn
assert '0x00133fec' in ph
assert '0x00010000' in ph
assert 'ELF32' in out('-h') and 'ARM' in out('-h')
assert 'libc.so' in subprocess.check_output([readelf,'-d',str(hook)],text=True)
with tarfile.open(archive) as tf:
 names=tf.getnames()
 assert names==['libSdAuto.so','libSdCommon.so','libSdSampleRate.so','libSdUtils.so','sdDongle','libSdH.so']
 assert tf.extractfile('sdDongle').read()==exe.read_bytes()
 assert tf.extractfile('libSdH.so').read()==hook.read_bytes()
print('PASS: static ELF structure, dependency strings, and TAR contents')
print('NOT VERIFIED: uClibc compatibility, constructor runtime, RTSP, CarPlay, recovery')
