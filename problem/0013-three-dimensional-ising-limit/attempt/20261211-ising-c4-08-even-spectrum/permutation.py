"""Verify the one-mass rational kernel before integration."""
import sympy as s

p,q,t,m=s.symbols("p q t m",real=True)
z=s.symbols("z")
v=p-t

def G(p,q,t):
    return m*m*t*t*(m*m+p*q-t*(p-q))/(4*(m*m+p*p)*(m*m+q*q)*(m*m+t*t))

def proj(z):
    return v*z*q/((v-z)**2*(t-z)*(p-z)*(q+z))

def F(a):
    return a*(a*(v*v-m*m)-2*m*m*v)/((a*a+m*m)*(v*v+m*m)**2)

def zero(expr):
    assert s.expand(s.together(expr).as_numer_denom()[0])==0

if __name__=="__main__":
    zero(G(p,0,t)/t**2-G(-t,0,-p)/p**2)
    zero(s.diff(G(p,q,t),q).subs(q,v)+t*t/(4*v)*(F(-p)-F(-t)))
    a=((v-q)/(v+q))**2
    c=-4*v*q/(v+q)
    zero((v-z)**2*q/((v+z)**2*(q-z))-a*q/(q-z)
         -(1-a)*v/(v+z)-c*z/(v+z)**2)
    d=s.symbols("d")
    zero(G(p,q,t)/t**2-a*G(-t,-q,-p)/p**2
         -(1-a)*G(-t,v,-p)/p**2-c*s.diff(G(-t,d,-p),d).subs(d,v)/p**2
         +(proj(s.I*m)+proj(-s.I*m))/2)
    print("4 rational identities checked")
