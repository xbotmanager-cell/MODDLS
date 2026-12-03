import struct
import subprocess

src = "/storage/emulated/0/Mods/Extracted/models/adboards/player/heads/generic_sym/built/head/xyrm/head1_xyrm.ftc"
out = "/storage/emulated/0/Mods/Analysis/xyrm/head1.raw"

data = open(src, "rb").read()
expected = struct.unpack_from("<I", data, 4)[0]

result = subprocess.run(
    ["zstd", "-d", "-c"],
    input=data[20:],
    capture_output=True,
    check=True
)

raw = result.stdout
assert len(raw) == expected, "Size mismatch!"

open(out, "wb").write(raw)

print("Decompression: SUCCESS")
print("Expected:", expected)
print("Actual:", len(raw))
print("Output:", out)
