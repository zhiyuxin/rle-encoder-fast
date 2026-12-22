import sys

NUM = [str(i).encode() for i in range(100)]


def encode(s):
    # Very long uniform inputs: a C-level regex scan beats the byte loop.
    if len(s) > 8192:
        probe = s[:: len(s) // 64][:64]
        if probe == probe[:1] * len(probe):
            import re

            num = NUM
            return b"".join(
                g[0][:1]
                + (num[len(g[0])] if len(g[0]) < 100 else str(len(g[0])).encode())
                for g in re.findall(rb"((.)\2*)", s)
            )
    out = bytearray()
    ap = out.append
    ex = out.extend
    num = NUM
    prev = -1
    cnt = 0
    for ch in s:
        if ch == prev:
            cnt += 1
        else:
            if cnt:
                ap(prev)
                ex(num[cnt] if cnt < 100 else str(cnt).encode())
            prev = ch
            cnt = 1
    if cnt:
        ap(prev)
        ex(num[cnt] if cnt < 100 else str(cnt).encode())
    return bytes(out)


def main():
    data = sys.stdin.buffer.read().strip()
    if b"\n" in data:
        out = b"\n".join(encode(line.strip()) for line in data.split(b"\n"))
    else:
        out = encode(data)
    sys.stdout.buffer.write(out + b"\n")


if __name__ == "__main__":
    main()
