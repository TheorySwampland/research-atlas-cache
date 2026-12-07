"""Exact spin transfer on the homogeneous free ladder, and local prefix/suffix audit."""
from fractions import Fraction as F
from itertools import product

SPINS = list(product((-1, 1), repeat=2))
RHO = F(1, 41)
Q = 2*RHO - RHO*RHO


def bond(a, b):
    # e^J=5/4, all pair Boltzmann weights multiplied by 20.
    return 25 if a == b else 16


RUNG = [bond(*s) for s in SPINS]
TRANS = [[bond(s[0], t[0])*bond(s[1], t[1]) for t in SPINS] for s in SPINS]


def magnetic_messages(length, label):
    msg = [(s[0] if label & 1 else 1)*(s[1] if label & 2 else 1)
           for s in SPINS]
    out = [msg]
    for _ in range(length):
        msg = [sum(msg[i]*RUNG[i]*TRANS[i][j] for i in range(4)) for j in range(4)]
        out.append(msg)
    return out


def ladder(length):
    msg = [magnetic_messages(length, mask) for mask in range(4)]

    def joined(j, left, right, local=0):
        return sum(RUNG[i]*msg[left][j][i]*msg[right][length-j][i]
                   *(s[0] if local & 1 else 1)*(s[1] if local & 2 else 1)
                   for i, s in enumerate(SPINS))

    z = joined(0, 0, 0)
    g = lambda j, l, r, m=0: F(joined(j, l, r, m), z)
    p = g(0, 1, 1)**2
    u = p + g(0, 1, 2)**2 + g(0, 3, 0)**2 - g(0, 3, 3)
    first, end = (length+3)//4, 3*length//4
    k = end-first+1
    unnormalized = sum(2*joined(j, 1, 0, 1)*joined(j, 2, 0, 1)
                       *joined(j, 0, 1, 1)*joined(j, 0, 2, 1)
                       for j in range(first, end+1))
    t = F(unnormalized, z**4)
    c = u/(2*p)
    average = t/p
    u0 = F(5, 4)**(length+1)
    assert 1-c == (2/(u0+1/u0))**2
    assert 1-(1-Q)**k <= c <= 1
    assert k*Q <= average <= 2*k
    assert (1-(1-Q)**k)/k <= u/t <= 2/(k*Q)
    return k, float(1-c), float(k*u/t), float(average/k)


def corridor(length):
    # Disjoint categories by the first closed red edge. Check against all two-color states.
    count = 0
    for a in range(1 << length):
        for b in range(1 << length):
            if any((a & ((1 << cut)-1)) == (1 << cut)-1
                   and (b | ((1 << cut)-1)) == (1 << length)-1
                   for cut in range(length+1)):
                used = a.bit_count()+b.bit_count()
                count += 40**(2*length-used)
    assert F(count, 41**(2*length)) == (1+length*(1-RHO))*RHO**length


if __name__ == '__main__':
    for n in range(8):
        corridor(n)
    print('# prefix/suffix meeting price checked exactly for lengths 0 through 7')
    print('# horizontal_length slices missed_true_connection slices_times_u_over_T mean_N_per_slice')
    for length in (4, 8, 16, 32, 64, 128, 256):
        print(length, *[f'{v:.12g}' for v in ladder(length)])

    sinh_j = F(9,40)
    cosh_2j = (F(5,4)**2 + F(4,5)**2)/2
    h = float(sinh_j*cosh_2j)
    v2 = (1+h/(1+h*h)**0.5)/2
    print(f'# analytic limits k*u/T={1/v2**2:.12g} E[N]/k={2*v2**2:.12g}')
