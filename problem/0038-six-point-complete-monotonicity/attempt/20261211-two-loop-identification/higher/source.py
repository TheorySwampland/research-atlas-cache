"""Rational matrices in the published cosmic alphabet."""

from exact import *
from array import array


DIGEST = [
    "",
    "5b5f15aadb7b2b0c55bf533ad7496812a7fce640428268c4c9677fe262b0996d",
    "f390b45e419b26ba8f8fa912fb218087bb6a4748793a819b4e27daec0004813c",
    "cbf9868b364b55b0a0ba3cd8ef1a4b48abc40a946743c73036516444f1b3a286",
    "27826de5d4c41845e3038250aa72279477df309fdca5996db4ddf5a241a551c5",
    "902428b6095f4f8c369d31fdfc65106d3ace8be4deee3c006bdf296133036a26",
    "767a7c81630e8e7753a63758b4277afb74665121b91eae76dc36576672d05f92",
    "d93c2a1781d81f9b734616d512329dcbd60b6cb431ca114539c3bb687d9bd489",
    "3592f2da8a7a65d752444f5623ac84eb3780e7572b2283dcb76fce85e19e0589",
    "160ee4074c2a6fea21d882bf64cda3529bb373ddbe1bf4342f1a3a7c57dd97a8",
    "e7ade617303d5002ff9c7f76d4d4fa3d7d55b9408b7f5a0ed02aca8b6b3ad1b3",
    "8a4c98e9bb11af7c6d71d99ba08e81826173491bda89085641cc491117315779",
]

LETTERS = ("a", "b", "c", "mu", "mv", "mw", "yu", "yv", "yw")
NE = [1, 3, 6, 12, 25, 48, 92, 170, 313, 559, 991, 1718]
NO = [0, 0, 0, 1, 2, 6, 13, 30, 59, 120, 223, 418]
DIM = [a + b for a, b in zip(NE, NO)]
OPS = {
    "0": {"mu": 1, "mv": 1, "mw": 1},
    "1": {"a": -1, "b": 1, "c": 1, "mu": 1, "yu": 1},
    "L": {"mv": 1, "yu": -1, "yw": 1},
    "B": {"a": 1, "b": -1, "c": 1, "mv": 1, "yv": -1},
    "G": {"yu": -2, "yv": 2},
}


@lru_cache(None)
def tables():
    return Tables(read(COSMIC, DATA))


def index(k, j):
    assert -NO[k] <= j <= NE[k] and j
    return j - 1 if j > 0 else NE[k] - j - 1


def corner(k):
    if not k:
        return {0: {(): Q(1)}}
    a = split(expression(tables()[f"YE111{k}"]), "g")
    assert all(1 <= int(j) <= NE[k] for j in a)
    return {int(j) - 1: v for j, v in a.items()}


def pack(k):
    t = tables()
    a = array("q")
    for z, l in enumerate(LETTERS):
        for p in ("E", "O") if NO[k] else ("E",):
            for n, d, i, j in parse(t[f"MY{p}{k}[{l}]"], k - 1):
                if not n:
                    continue
                assert i and (j or k == 1)
                l1 = index(k, i if p == "E" else -i)
                l2 = index(k - 1, j if j else 1)
                assert (l.startswith("y")) == ((l1 >= NE[k]) != (l2 >= NE[k - 1]))
                a.extend((z, l1, l2, n, d))
    return a


def packed(k):
    b = array("q")
    content = (DATA / f"M{k}.int").read_bytes()
    assert sys.byteorder == "little" and b.itemsize == 8
    assert hashlib.sha256(content).hexdigest() == DIGEST[k]
    b.frombytes(content)
    return b


def unpack(a):
    return zip(*[iter(a)] * 5)


if __name__ == "__main__":
    for k in range(1, 12):
        b = corner(k)
        a = pack(k)
        rid, cid = [1] * DIM[k], [1] * DIM[k - 1]
        for l, i, j, n, d in unpack(a):
            rid[i] = math.lcm(rid[i], d)
            cid[j] = math.lcm(cid[j], d)
        assert a.itemsize == 8 and sys.byteorder == "little"
        out = DATA / f"M{k}.int"
        assert hashlib.sha256(a.tobytes()).hexdigest() == DIGEST[k]
        if out.exists():
            assert out.read_bytes() == a.tobytes()
        else:
            out.write_bytes(a.tobytes())
        print(
            k,
            len(b),
            len(a) // 5,
            max(rid).bit_length(),
            max(cid).bit_length(),
            math.lcm(*rid).bit_length(),
            hashlib.sha256(a.tobytes()).hexdigest(),
            flush=True,
        )
