"""Formal rational identities and exact two- and three-loop boundary tensors."""
from collections import defaultdict
from fractions import Fraction
import sys

sys.dont_write_bytecode = True
import sympy as s
from check_second import two_loop, three_loop, check, shuffle


def rational():
    a, q, x, c, l, z = s.symbols("A q X C L x")
    tc, tx, tl, t = s.symbols("tc tx tl tau")
    h = 2+a+1/a
    j = h-2
    u = 1/(1+a)
    b = 1-u
    delta = u-b
    den = (a+z)*(1/a+z)
    k = 1/z-1/(z+a)-1/(z+1/a)
    phi9 = (-z/2+2*z**2/5-z**3/10)/den
    psi = 2*(z+1/z)/den
    gluon = -(z**2+1/z**2)/den
    i3 = 4*(z**3+1/z**3)/den
    p = -5*phi9/2-5*psi/16-gluon/2-i3/32
    r = (z**2+1/z**2)/16-(j+4)*(z+1/z)/8
    f = -h**2/8
    assert s.cancel(p-f*k-r.diff(z)) == 0
    assert s.cancel(r.subs(z, 1)+(2*j+7)/8) == 0
    m = (3*j**2+8*j-2)/16
    assert all(s.cancel(r.subs(z, arg)-m) == 0 for arg in [-a, -1/a])
    assert s.cancel(s.residue((r-m)*k, z, 0)) == 0

    def d(expr):
        return a*expr.diff(a)

    y = t+q*c
    v = 2*q*l*y-tl
    h2 = delta*h**2
    dvu = -2*q*l*(y-q*x)
    dvw = -2*q*l*(y+q*x)
    duw = -y**2+q**2*x**2
    dww = -tx+duw+tc+dvw+tl
    dvv = 2*tl+2*tc+dvu+dvw
    ev = dvu-dvw
    ew = -2*tc-dvw-tl
    c2 = ((-h2*tl+dvv-h2*dvw-ev/b**2)/4
          + (dvv-2*h*dvw+h**2*dww-ev/b+h*ew/b)/2)
    w1 = 2*tc+j*v
    w2 = -(2*j+7)*tc/8-m*v
    slope = tx+delta*tc
    b2 = (w1/2-(1+1/a)*(d(w1)+h*slope)+(tl+2*q*x*y)*h
          + d(d(w2))+f*d(delta)*tc+2*d(f)*slope
          - 4*q*x*d(f)*y-(h*y+q*(d(h)+2)*x)**2/2)
    contact = q**2*x*((a+1)*(3*a+1)*(a**2+1)*l
                      - 2*(a**4+4*a**3+4*a**2+1)*x)/(2*a**2)
    assert s.cancel(h/2-(1+1/a)*d(h)+d(d(f))-h2/2) == 0
    assert s.cancel(b2-c2-contact) == 0
    print("kernel, leading, second modulo contact: OK")


def add(*terms):
    out = defaultdict(Fraction)
    for scale, term in terms:
        for word, coeff in term.items():
            out[word] += scale*coeff
    return {w: c for w, c in out.items() if c}


def mul(f, g):
    out = defaultdict(Fraction)
    for x, a in f.items():
        for y, b in g.items():
            for w, n in shuffle(x, y).items():
                out[w] += n*a*b
    return {w: c for w, c in out.items() if c}


def boundary(data):
    # Normal words are in the U,B,L alphabet. Tail indices 0,1,2 denote
    # d_u,d_v,d_w and 3,4,5 denote a_u,a_v,a_w.
    normal = {0: 0, 1: 2, 2: 1, 3: 1, 5: 0}
    image = []
    for i in range(6):
        term = {3+j: Fraction(-1, 2) for j in range(3) if i % 3 != j}
        if i >= 3:
            term[i-3] = 1
        image.append(term)
    out = defaultdict(lambda: defaultdict(Fraction))
    for w, coeff in data.items():
        if 4 in w[:-2]:
            continue
        rest = tuple(normal[i] for i in w[:-2])
        for i, z in image[w[-1]].items():
            for j, y in image[w[-2]].items():
                out[i, j][rest] += coeff*z*y
    return {k: v for k, f in out.items() if (v := add((1, f)))}


def tails(loop, data, prev):
    t = check(loop, data, prev)
    raw = boundary(data)
    du, db, tl = [{w[:-1]: v for w, v in t.items() if w[-1] == i}
                  for i in range(3)]
    half = Fraction(1, 2)
    tc = add((half, du), (half, db))
    tx = add((-half, du), (half, db))
    u, b, l = [{(i,): 2} for i in range(3)]
    dv = mul(l, u if loop == 2 else prev)
    dw = mul(l, b if loop == 2 else prev)
    uw = mul(u, b) if loop == 2 else add((1, mul(u, prev)), (1, mul(b, prev)))
    dv, dw, uw = (add((-1, f)) for f in (dv, dw, uw))
    vv = add((2, tl), (2, tc), (1, dv), (1, dw))
    e = add((1, dv), (-1, dw))
    ans = {
        (0, 1): dv, (1, 0): dv, (1, 2): dw, (2, 1): dw,
        (0, 2): uw, (2, 0): uw, (1, 1): vv,
        (0, 0): add((1, tx), (1, uw), (1, tc), (1, dv), (1, tl)),
        (2, 2): add((-1, tx), (1, uw), (1, tc), (1, dw), (1, tl)),
        (1, 3): add((-half, vv), (half, e)),
        (1, 5): add((-half, vv), (-half, e)),
        (0, 4): add((-1, tc)), (2, 4): add((-1, tc)),
        (0, 5): add((-1, tc), (-1, dv), (-1, tl)),
        (2, 3): add((-1, tc), (-1, dw), (-1, tl)),
    }
    ans = {k: f for k, f in ans.items() if f}
    assert raw == ans, [k for k in raw.keys() | ans.keys()
                        if raw.get(k) != ans.get(k)]
    print(f"L={loop}  nonempty pairs={len(ans)}  boundary tensor residual=0")
    return t


if __name__ == "__main__":
    rational()
    tails(3, three_loop(), tails(2, two_loop(), {}))
