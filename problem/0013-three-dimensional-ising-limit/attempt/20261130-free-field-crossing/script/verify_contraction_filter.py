"""Exact independent attenuation, central-filter and rank-cost checks."""
from itertools import combinations_with_replacement, product
import json
import sympy as s

checks=[]


def check(name, condition):
    assert bool(condition), name
    checks.append(name)


def equal(name, lhs, rhs):
    check(name, s.simplify(lhs-rhs)==0)


def occupation(m,k):
    if k<0:
        return []
    return [tuple(c.count(i) for i in range(m))
            for c in combinations_with_replacement(range(m),k)]


def partial_transpose(a,m,n):
    return s.Matrix(m*n,m*n,
        lambda i,j:a[(j//n)*n+i%n,(i//n)*n+j%n])


def gram_polynomial(m,p,k):
    external=occupation(m,p)
    physical=occupation(m,k)
    d=len(external)*len(physical)
    t=s.symbols('t')
    gram=s.zeros(d)
    branch_by_degree={r:s.zeros(d) for r in range(p+1)}
    for r in range(p+1):
        out=occupation(m,k+p-r)
        lookup={x:i for i,x in enumerate(out)}
        for ancilla in occupation(m,r):
            c=s.zeros(len(out),d)
            for ia,alpha in enumerate(external):
                if any(ancilla[i]>alpha[i] for i in range(m)):
                    continue
                remaining=tuple(alpha[i]-ancilla[i] for i in range(m))
                for j,nu in enumerate(physical):
                    target=tuple(nu[i]+remaining[i] for i in range(m))
                    coefficient=s.sqrt(s.prod(
                        s.binomial(alpha[i],ancilla[i])
                        *s.binomial(nu[i]+remaining[i],remaining[i])
                        for i in range(m)))
                    c[lookup[target],ia*len(physical)+j]=coefficient
            branch_by_degree[r]+=c.T*c
    for r,matrix in branch_by_degree.items():
        gram+=t**(p-r)*(1-t)**r*matrix
    gram=gram.applyfunc(s.expand)
    lower=occupation(m,k-p)
    lookup={x:i for i,x in enumerate(lower)}
    annihilation=s.zeros(len(lower),d)
    for ia,alpha in enumerate(external):
        for j,nu in enumerate(physical):
            if any(nu[i]<alpha[i] for i in range(m)):
                continue
            target=tuple(nu[i]-alpha[i] for i in range(m))
            coefficient=s.sqrt(s.prod(s.binomial(nu[i],alpha[i]) for i in range(m)))
            annihilation[lookup[target],ia*len(physical)+j]=coefficient
    minus=annihilation.T*annihilation
    moved=partial_transpose(minus,len(external),len(physical))
    label=f'm={m},p={p},k={k}'
    check(label+': all-ancilla branch identity',branch_by_degree[p]==s.eye(d))
    check(label+': constant identity',gram.subs(t,0)==s.eye(d))
    high=gram.applyfunc(lambda x:s.Poly(x,t).coeff_monomial(t**p))
    check(label+': uncontracted coefficient',high==moved)
    comm=gram-t**p*moved
    check(label+': commutator degree p-1',all(s.degree(x,t)<=p-1 for x in comm if x!=0))
    at_quarter=gram.subs(t,s.Rational(1,4))
    check(label+': attenuation full rank',at_quarter.rank()==d)
    remaining=s.zeros(d)
    for r in range(p):
        remaining+=s.Rational(1,4)**(p-r)*s.Rational(3,4)**r*branch_by_degree[r]
    check(label+': exact PSD lower-bound decomposition',
          at_quarter-s.Rational(3,4)**p*s.eye(d)==remaining)
    # Exact minimal-node filter at distinct positive rational nodes.
    nodes=[s.Rational(1,4)+s.Rational(3*i,4*(p-1)) for i in range(p)]
    weights=[s.prod(-nodes[j]/(nodes[i]-nodes[j])
                    for j in range(p) if i!=j) for i in range(p)]
    filtered=s.zeros(d)
    for node,w in zip(nodes,weights):
        filtered+=w*comm.subs(t,node)
    check(label+': full signed central extraction',filtered==s.eye(d))
    gamma=sum(w*node**p for node,w in zip(nodes,weights))
    equal(label+': signed residual coefficient',gamma,(-1)**(p+1)*s.prod(nodes))
    regrouped=s.zeros(d)
    for node,w in zip(nodes,weights):
        regrouped+=w*gram.subs(t,node)
    check(label+': exact two-cut regrouping',regrouped==s.eye(d)+gamma*moved)
    return {'m':m,'p':p,'k':k,'central_dimension':d,
            'physical_creation_dimension':len(occupation(m,k+p)),
            'native_annihilation_rank':annihilation.rank(),
            'attenuated_rank':at_quarter.rank(),
            'filter_nodes':list(map(str,nodes)),'filter_weights':list(map(str,weights)),
            'gamma':str(gamma)},moved


fixtures=[]
for args in [(2,2,3),(2,3,4),(3,2,3)]:
    item,moved=gram_polynomial(*args)
    fixtures.append(item)
    if args==(3,2,3):
        d=moved.rows
        check('p2 three-mode minimal polynomial',
              (moved-3*s.eye(d))*(moved+2*s.eye(d))*(moved-s.eye(d))==s.zeros(d))
        equal('p2 three-mode trace',s.trace(moved),21*3+24*(-2)+15)
        equal('p2 three-mode trace square',s.trace(moved*moved),21*9+24*4+15)
        check('p2 gamma=-1/3 rank', (s.eye(d)-moved/3).rank()==39)
        check('p2 gamma=1/2 minimum rank',(s.eye(d)+moved/2).rank()==36)


def two_row_dimension(m,a,b):
    return ((a-b+1)*s.factorial(a+m-1)*s.factorial(b+m-2)
            /(s.factorial(a+1)*s.factorial(b)*s.factorial(m-1)*s.factorial(m-2)))


rank_fixture=[]
for p in range(4,16):
    dimensions=[two_row_dimension(p,3*p-j,j) for j in range(p+1)]
    central=s.binomial(2*p-1,p)*s.binomial(3*p-1,2*p)
    check(f'p={p}: Pieri dimension sum',sum(dimensions)==central)
    for j in range(p):
        ratio=s.Rational(3*p-2*j-1,3*p-2*j+1)*s.Rational(j+p-1,j+1)*s.Rational(3*p-j+1,4*p-j-1)
        equal(f'p={p},j={j}: neighboring ratio',dimensions[j+1]/dimensions[j],ratio)
        check(f'p={p},j={j}: ratio bound',s.Rational(2,5)<=ratio<=p-1)
    check(f'p={p}: universal surviving rank',central-max(dimensions)>=central/(p*p-1))
    check(f'p={p}: cumulative physical target',s.binomial(4*p,3*p)==4*s.binomial(4*p-1,3*p))
    if p>=6:
        check(f'p={p}: largest irrep is last',max(dimensions)==dimensions[-1])
        equal(f'p={p}: exact last-irrep fraction',dimensions[-1]/central,
              s.Rational(p*p-1,4*p*p-1))
        equal(f'p={p}: exact minimum rank',central-max(dimensions),
              s.Rational(3*p*p,4*p*p-1)*central)
        equal(f'p={p}: positive-filter removed dimension',dimensions[1],
              s.Rational((p-1)*(3*p-1),4*p-1)*s.binomial(4*p-1,3*p))
    for j in range(p-1):
        a0=s.binomial(p+j,j);a2=s.binomial(p+j+2,j+2)
        check(f'p={p},s={j}: stable same-parity spectral gap',a2>4*a0)
    rank_fixture.append({'p':p,'central':str(central),'exact_minimum_rank':str(central-max(dimensions)),
        'rank_lower_bound':str(central/(p*p-1)),'physical_creation_dimension':str(s.binomial(4*p-1,3*p))})


filter_fixture=[]
# Mixed external and internal degree: the fixed-degree ancilla lower
# bound does not extend to W_E. Columns are (external,physical)=(0,0),
# (0,1),(1,0),(1,1); rows are physical/ancilla occupation pairs.
mixed_creation=s.Matrix([
    [1,0,0,0],
    [0,1,s.Rational(1,2),0],
    [0,0,s.sqrt(3)/2,0],
    [0,0,0,s.sqrt(2)/2],
    [0,0,0,s.sqrt(3)/2],
])
mixed_block=(mixed_creation.T*mixed_creation).extract([1,2],[1,2])
check('mixed degree: ancilla lower-bound counterexample',
      mixed_block==s.Matrix([[1,s.Rational(1,2)],[s.Rational(1,2),1]])
      and min(mixed_block.eigenvals())==s.Rational(1,2)<s.Rational(3,4))
q=s.symbols('q',nonnegative=True)
equal('endpoint ratio polynomial positivity',
      (q+6)**3-5*(q+6)**2-4*(q+6)-4,q**3+13*q**2+44*q+8)
a=s.Rational(1,4)
for p in range(2,6):
    n=p-1
    nodes=[s.simplify((1+a)/2+(1-a)*s.cos(s.pi*j/n)/2) for j in range(n+1)]
    weights=[s.simplify(s.prod(-nodes[j]/(nodes[i]-nodes[j])
                              for j in range(p) if i!=j)) for i in range(p)]
    for degree in range(p):
        equal(f'p={p}: Chebyshev moment {degree}',sum(w*t**degree for w,t in zip(weights,nodes)),int(degree==0))
    for j,w in enumerate(weights):
        check(f'p={p},j={j}: Lagrange sign',s.simplify((-1)**(n-j)*w)>0)
    variation=s.simplify(sum((-1)**(n-j)*w for j,w in enumerate(weights)))
    equal(f'p={p}: optimal variation',variation,s.chebyshevt(n,s.Rational(5,3)))
    equal(f'p={p}: variation closed form',variation,(s.Integer(3)**n+s.Rational(1,3)**n)/2)
    product_nodes=s.simplify(s.prod(nodes))
    equal(f'p={p}: optimal node product',product_nodes,
          (s.Rational(9,16)**n-s.Rational(1,16)**n)/2)
    filter_fixture.append({'p':p,'nodes':list(map(str,nodes)),'weights':list(map(str,weights)),
        'total_variation':str(variation),'abs_gamma':str(product_nodes)})

print(json.dumps({'status':'pass','checks':len(checks),'check_name':checks,
    'scope':'Exact Gaussian attenuation/normal-order coefficient filter. Signed regrouping is retained; no no-go theorem for other composite constructions is asserted.',
    'attenuation_fixture':fixtures,'rank_fixture':rank_fixture,
    'optimal_filter_fixture':filter_fixture,
    'asymptotic_auxiliary_base':'729/256','optimal_a_1_4_noise_base':'3',
    'optimal_a_1_4_operator_norm_base':'9/4'},indent=2))
