"""Symbolically check the detector coefficients in level.md."""
import sympy as sp

n, z, h, q, x, y, offset = sp.symbols("n z h q x y J")

# H[i] denotes H_{n+i}(z), q denotes z H'_n(z).
H = [h, z*h-q/z]
for i in range(1, 8):
    H.append(sp.expand(z*H[-1]-(n+i)*H[-2]))
P = [sp.hermite_prob(i, z) for i in range(10)]


def first(m):
    return sp.expand(H[m]-z*P[m-2]*H[1]-h*(P[m-2]-(m-2)*z*P[m-3]))


z1 = z*P[2]
z12 = z*(z1**2-2*P[3]*z1+P[6])
r1 = P[2]-2*z*P[1]
r12 = z*P[7]+P[6]-2*z*z1*P[4]+z1**2*P[2]-z*z12
mixed = sp.expand(H[8]-2*z1*H[5]+z1**2*H[2]-z12*H[1]-r12*h-2*r1*first(4))

# The case with height zero.
J = (3*n+4)/(2*n+4)
for m in (4, 6):
    A = first(m).subs(z**2, x)
    slope = sp.factor((A-A.subs({x: 0, q: 0})).subs(q, h*J*x)/h)
    expected = 0 if m == 4 else x*(3*n**2+15*n+12+(2*n+4)*x)/2
    assert sp.simplify(slope-expected) == 0

# The two positive heights with h=0.
assert sp.expand(first(4).subs(h, 0)-2*(n+2)*q) == 0
assert sp.expand(first(6).subs(h, 0)-q*((4*n+8)*z**2-3*n**2-21*n-30)) == 0


def difference(B):
    F = B.subs(z**2, x).subs(q, h*(offset+J*x))
    return sp.factor((F-F.subs(x, y))/((x-y)*h))


# The two positive heights with h != 0.
assert difference(first(4)) == 0
delta6 = difference(first(6))
delta44 = difference(mixed)
assert sp.expand(2*delta6-(8*(n+2)*offset+2*(n+2)*(x+y)+3*n**2+15*n+12)) == 0
assert sp.expand(delta44+(8*n**2+68*n+104)*offset+(3*n**2+16*n+24)*(x+y)
                 +4*n**3+38*n**2+114*n+80) == 0
residual = delta44.subs(offset, sp.solve(delta6, offset)[0])
assert sp.simplify(residual+(n+1)*((2*n-4)*(x+y)+2*n**2+5*n+4)/2) == 0
print("All Hermite coefficient identities verified.")
