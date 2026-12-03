import struct
import os

SOURCE = "/storage/emulated/0/Mods/Extracted/models/adboards/player/heads/generic_sym/built/head/xyrm/head1_xyrm.ftc"

data = open(SOURCE, "rb").read()

print("FTC5:", data[:4])
print("File size:", len(data))
print("Raw size:", struct.unpack_from("<I", data, 4)[0])
print("Metadata:", data[8:20].hex(" "))
print("ZSTD signature:", data[20:24].hex(" "))

assert data[:4] == b"FTC5"
assert data[20:24] == bytes.fromhex("28 b5 2f fd")

print("Header validation: PASSED")
