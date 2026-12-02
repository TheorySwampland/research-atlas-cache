"""Exact normalized bosonic composite Gram and contraction checks."""
import itertools
import json
from math import factorial
import sympy as s

check_name = []


def check(name, value):
    assert bool(value), name
    check_name.append(name)


def dim(m, degree):
    return s.binomial(m+degree-1, degree) if degree >= 0 else s.S.Zero


def occupation(m, degree):
    if degree < 0:
        return []
    return [tuple(t.count(i) for i in range(m))
            for t in itertools.combinations_with_replacement(range(m), degree)]


def weight(alpha):
    return s.Integer(s.prod(factorial(a) for a in alpha))


def metric(basis):
    return s.diag(*[weight(a)*weight(b) for a,b in basis])


def adjoint(matrix, input_metric, output_metric):
    return input_metric.inv()*matrix.T*output_metric


def partial_transpose(matrix, external, internal):
    # Operator matrix in unnormalized monomial coordinates. The factorial
    # ratio is the conjugation of ordinary PT by the product metric.
    n = len(internal)
    return s.Matrix(len(external)*n, len(external)*n,
        lambda i,j: s.Rational(weight(external[j//n]),weight(external[i//n]))
                    *matrix[(j//n)*n+i % n,(i//n)*n+j % n])


def contraction(m,p,k):
    source = list(itertools.product(occupation(m,p),occupation(m,k)))
    target = list(itertools.product(occupation(m,p-1),occupation(m,k-1)))
    lookup = {b:i for i,b in enumerate(target)}
    q = s.zeros(len(target),len(source))
    for col,(a,b) in enumerate(source):
        for i in range(m):
            if a[i] and b[i]:
                aa,bb=list(a),list(b)
                aa[i]-=1;bb[i]-=1
                q[lookup[(tuple(aa),tuple(bb))],col] += a[i]*b[i]
    return q,source,target


def schur_two_row_dim(m,a,b):
    return s.Rational((a-b+1)*factorial(a+m-1)*factorial(b+m-2),
                       factorial(a+1)*factorial(b)*factorial(m-1)*factorial(m-2))


def fixed_fixture(m,p,k):
    ext,inter=occupation(m,p),occupation(m,k)
    source=list(itertools.product(ext,inter))
    source_metric=metric(source)
    upper,lower=occupation(m,p+k),occupation(m,k-p)
    upper_metric=s.diag(*[weight(a) for a in upper])
    lower_metric=s.diag(*[weight(a) for a in lower])
    cp=s.zeros(len(upper),len(source));ap=s.zeros(len(lower),len(source))
    for col,(a,b) in enumerate(source):
        target=tuple(x+y for x,y in zip(a,b))
        cp[upper.index(target),col]=1
        if all(x<=y for x,y in zip(a,b)):
            target=tuple(y-x for x,y in zip(a,b))
            ap[lower.index(target),col]=weight(b)/weight(target)
    csharp=adjoint(cp,source_metric,upper_metric)
    gplus=csharp*cp
    check(f'{m},{p},{k}: creation target scalar',
          cp*csharp==s.binomial(p+k,p)*s.eye(len(upper)))
    if lower:
        asharp=adjoint(ap,source_metric,lower_metric)
        aminus=asharp*ap
        check(f'{m},{p},{k}: bare annihilation target scalar',
              ap*asharp==s.binomial(m+k-1,p)*s.eye(len(lower)))
    else:
        aminus=s.zeros(len(source))

    # Independently sum all proper Wick contractions in their native cut.
    native=s.zeros(len(source))
    qpower=s.eye(len(source));qfirst=None
    for degree in range(1,min(p,k)+1):
        step,_,target=contraction(m,p-degree+1,k-degree+1)
        if degree==1:
            qfirst=step
        qpower=step*qpower
        row=qpower/s.factorial(degree)
        native += adjoint(row,source_metric,metric(target))*row
    moved=partial_transpose(native,ext,inter)
    check(f'{m},{p},{k}: exact two-cut central identity',gplus-moved==s.eye(len(source)))
    check(f'{m},{p},{k}: positive native self-adjoint metric',
          source_metric*native==native.T*source_metric)
    check(f'{m},{p},{k}: native rank',native.rank()==dim(m,p-1)*dim(m,k-1))
    check(f'{m},{p},{k}: first contraction surjective',
          qfirst.rank()==dim(m,p-1)*dim(m,k-1))

    z=s.symbols('z')
    layer=[];spectrum=s.S.One
    for j in range(min(p,k)+1):
        multiplicity=dim(m,p-j)*dim(m,k-j)-dim(m,p-j-1)*dim(m,k-j-1)
        value=s.binomial(m+p+k-1,j)-1
        layer.append({'j':j,'eigenvalue':int(value),'multiplicity':int(multiplicity)})
        spectrum *= (z-value)**multiplicity
    check(f'{m},{p},{k}: aggregate crossed spectrum',
          s.expand(native.charpoly(z).as_expr()-spectrum)==0)
    check(f'{m},{p},{k}: total multiplicity',
          sum(item['multiplicity'] for item in layer)==len(source))
    check(f'{m},{p},{k}: Frobenius preservation',
          s.trace(native*native)==s.trace(moved*moved))
    check(f'{m},{p},{k}: Frobenius closed form',
          s.trace(native*native)==dim(m,p+k)*(s.binomial(p+k,p)-1)**2
                                +len(source)-dim(m,p+k))

    # Bare annihilation PT is covariant and has two-row Pieri eigenspaces.
    bare_pt=partial_transpose(aminus,ext,inter)
    expected=s.S.One;bare=[]
    for j in range(min(p,k)+1):
        multiplicity=schur_two_row_dim(m,p+k-j,j)
        value=(-1)**j*s.binomial(k-j,p-j)
        expected *= (z-value)**multiplicity
        bare.append({'j':j,'eigenvalue':int(value),'multiplicity':int(multiplicity)})
    check(f'{m},{p},{k}: bare annihilation PT spectrum',
          s.expand(bare_pt.charpoly(z).as_expr()-expected)==0)
    check(f'{m},{p},{k}: exact rank fraction',
          s.Rational(native.rank(),len(source))==s.Rational(p*k,(m+p-1)*(m+k-1)))
    return {'m':m,'p':p,'k':k,'central_dimension':len(source),
            'creation_rank':len(upper),'aggregate_crossed_rank':int(native.rank()),
            'aggregate_crossed_norm':int(s.binomial(m+p+k-1,min(p,k))-1),
            'aggregate_spectrum':layer,'bare_partial_transpose_spectrum':bare}


def highest_weight_check(p,k):
    x1,x2,y1,y2=s.symbols('x1 x2 y1 y2')
    for j in range(p+1):
        f=(x1*y2-x2*y1)**j*x1**(p-j)*y1**(k-j)
        swapped=f.subs({x1:y1,x2:y2,y1:x1,y2:x2}, simultaneous=True)
        for _ in range(k-p):
            swapped=s.expand(y1*s.diff(swapped,x1)+y2*s.diff(swapped,x2))
        check(f'highest weight {p},{k},{j}',
              s.expand(swapped/s.factorial(k-p)-(-1)**j*s.binomial(k-j,p-j)*f)==0)


def energy_basis(energies,cutoff,exact=False):
    return [a for a in itertools.product(*[range(cutoff//w+1) for w in energies])
            if (sum(x*w for x,w in zip(a,energies))==cutoff if exact
                else sum(x*w for x,w in zip(a,energies))<=cutoff)]


def antichain_kernel_fixture():
    # Ground mode of energy1 and a triplet of energy3; external exact3.
    energy=[1,3,3,3];ext=energy_basis(energy,3,True);inter=energy_basis(energy,4)
    source=list(itertools.product(ext,inter));source_metric=metric(source)
    q_rows={};f_rows={}
    for col,(a,b) in enumerate(source):
        for tau in itertools.product(*[range(min(x,y)+1) for x,y in zip(a,b)]):
            degree=sum(tau)
            if not degree: continue
            aa=tuple(x-t for x,t in zip(a,tau));bb=tuple(y-t for y,t in zip(b,tau))
            coefficient=weight(a)*weight(b)/(weight(aa)*weight(bb)*weight(tau))
            f_rows.setdefault((aa,bb),{})[col]=coefficient
            if degree==1:q_rows.setdefault((aa,bb),{})[col]=coefficient
    def rows_matrix(rows):
        keys=list(rows);matrix=s.zeros(len(keys),len(source))
        for i,key in enumerate(keys):
            for col,value in rows[key].items():matrix[i,col]=value
        return matrix,keys
    q,qkeys=rows_matrix(q_rows);f,fkeys=rows_matrix(f_rows)
    check('energy antichain: exp contraction and first contraction ranks',f.rank()==q.rank()==9)
    native=adjoint(f,source_metric,metric(fkeys))*f
    upper=energy_basis(energy,7);c=s.zeros(len(upper),len(source))
    for col,(a,b) in enumerate(source):c[upper.index(tuple(x+y for x,y in zip(a,b))),col]=1
    g=adjoint(c,source_metric,s.diag(*[weight(a) for a in upper]))*c
    check('energy antichain: exact central identity',
          g-partial_transpose(native,ext,inter)==s.eye(len(source)))
    central=len(source)
    # Coefficient extraction for Zx Zy (1-xy)(1-(xy)^3).
    def d(h):return len(energy_basis(energy,h,True)) if h>=0 else 0
    def cumulative(e):return len(energy_basis(energy,e)) if e>=0 else 0
    predicted_kernel=central-d(2)*cumulative(3)-d(0)*cumulative(1)
    check('energy antichain: bivariate harmonic character',
          central-q.rank()==predicted_kernel==35)
    return {'energy':[1,3,3,3],'external_exact_energy':3,
            'physical_energy_cutoff':4,'central_dimension':central,
            'crossed_rank':int(q.rank()),'joint_harmonic_kernel_dimension':35}


fixture=[fixed_fixture(*parameters) for parameters in
         [(2,1,1),(2,2,2),(2,2,3),(3,2,2),(4,2,2),(2,3,3),(3,3,2)]]
# Exact best spectral truncation in the 100-dimensional p=k=2 fixture.
positive_spectrum=[s.Integer(20)]+[s.Integer(6)]*15
best_error=lambda rank: sum(value**2 for value in positive_spectrum[rank:])
check('relative Frobenius rank obstruction: sharp finite threshold',
      best_error(14)==72 and best_error(13)==108 and best_error(15)==36
      and s.ceiling(16-s.Rational(100,36))==14 and 36>s.Rational(100,4))
highest_weight_check(2,4)
highest_weight_check(3,5)
energy=antichain_kernel_fixture()
print(json.dumps({'status':'pass','checks':len(check_name),'check_name':check_name,
                  'fixed_fixture':fixture,'energy_antichain':energy,
                  'scope':'Exact finite free oscillator polynomial model; no interacting CFT assumption.'},indent=2))
