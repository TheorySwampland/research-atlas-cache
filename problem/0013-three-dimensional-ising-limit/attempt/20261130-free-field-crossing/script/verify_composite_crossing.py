"""Exact occupation checks for the composite energy-shell central identity."""
import itertools
import json
import sympy as s

check_name=[]


def check(name, condition):
    assert bool(condition), name
    check_name.append(name)


def equal(name, a, b):
    check(name, s.simplify(a-b)==0)


def energy(occupation, weights):
    return sum(a*w for a,w in zip(occupation,weights))


def occupations(weights, cutoff, exact=False):
    if cutoff<0:
        return []
    return [a for a in itertools.product(*[range(cutoff//w+1) for w in weights])
            if (energy(a,weights)==cutoff if exact else energy(a,weights)<=cutoff)]


def binom_multi(a,b):
    return s.prod(s.binomial(x,y) for x,y in zip(a,b))


def partial_transpose(matrix, external_dimension, internal_dimension):
    n=internal_dimension
    return s.Matrix(external_dimension*n,external_dimension*n,
                    lambda i,j:matrix[(j//n)*n+i%n,(i//n)*n+j%n])


def creation_map(weights, family, physical):
    output=sorted({tuple(x+y for x,y in zip(a,b)) for a in family for b in physical})
    index={a:i for i,a in enumerate(output)}
    result=s.zeros(len(output),len(family)*len(physical))
    for ia,a in enumerate(family):
        for ib,b in enumerate(physical):
            target=tuple(x+y for x,y in zip(a,b))
            result[index[target],ia*len(physical)+ib]=s.sqrt(binom_multi(target,a))
    return result,output


def proper_map(family,physical):
    entries=[];target_set=set()
    for ia,a in enumerate(family):
        for ib,b in enumerate(physical):
            for contraction in itertools.product(*[range(min(x,y)+1) for x,y in zip(a,b)]):
                if not any(contraction):
                    continue
                ext=tuple(x-y for x,y in zip(a,contraction))
                internal=tuple(x-y for x,y in zip(b,contraction))
                target=(ext,internal);target_set.add(target)
                coefficient=s.sqrt(binom_multi(a,contraction)*binom_multi(b,contraction))
                entries.append((target,ia*len(physical)+ib,coefficient,sum(contraction)))
    output=sorted(target_set);index={a:i for i,a in enumerate(output)}
    result=s.zeros(len(output),len(family)*len(physical))
    q=s.zeros(len(output),len(family)*len(physical))
    for target,column,coefficient,degree in entries:
        result[index[target],column]+=coefficient
        if degree==1:
            q[index[target],column]+=coefficient
    return result,q,output


def shell_fixture(weights,h,e):
    family=occupations(weights,h,True);physical=occupations(weights,e)
    c,out_c=creation_map(weights,family,physical)
    r,q,out_r=proper_map(family,physical)
    dim=len(family)*len(physical)
    gc=c.T*c;gr=r.T*r
    label=f'w{weights}:h{h}:E{e}'
    check(label+': two-cut identity',
          s.simplify(gc-partial_transpose(gr,len(family),len(physical))-s.eye(dim))==s.zeros(dim))
    check(label+': creation energy',all(energy(a,weights)<=h+e for a in out_c))
    check(label+': retained residual energy',all(
        energy(a,weights)<h and energy(b,weights)<=e-h+energy(a,weights) for a,b in out_r))
    rank_r=r.rank();rank_q=q.rank()
    check(label+': exponential/Q kernel rank',rank_r==rank_q)
    lower=len(occupations(weights,h-1,True))*len(occupations(weights,e-1))
    check(label+': ground-mode rank lower bound',rank_r>=lower)
    product=c*c.T
    check(label+': creation target diagonal',product.is_diagonal())
    bound=s.binomial(h+e,h)
    check(label+': sharp creation norm',max(product[i,i] for i in range(product.rows))==bound)
    ground_a=(h,)+(0,)*(len(weights)-1)
    ground_b=(e,)+(0,)*(len(weights)-1)
    ground_index=family.index(ground_a)*len(physical)+physical.index(ground_b)
    equal(label+': crossed ground Rayleigh',gr[ground_index,ground_index],bound-1)
    return {'mode_integer_energy':weights,'external_integer_energy':h,'internal_integer_cutoff':e,
            'external_dimension':len(family),'internal_dimension':len(physical),'central_rank':dim,
            'creation_rank':c.rank(),'crossed_rank':rank_r,'ground_rank_lower':lower,
            'creation_squared_norm':str(bound),'crossed_ground_squared_norm':str(bound-1)}


def nested_failure():
    family=[(1,),(2,)];physical=[(0,),(1,)]
    c,_=creation_map([1],family,physical)
    remainder=partial_transpose(c.T*c,2,2)-s.eye(4)
    block=remainder.extract([0,3],[0,3])
    check('nested family: exact indefinite block',block==s.Matrix([[0,s.sqrt(2)],[s.sqrt(2),2]]))
    equal('nested family: negative determinant',block.det(),-2)
    return {'principal_block':str(block),'determinant':str(block.det())}


def tagged_fixture():
    weights=[1,3];hmax=3;e=3
    all_family=occupations(weights,hmax);physical=occupations(weights,e)
    n=len(physical);dim=len(all_family)*n
    gc=s.zeros(dim);gr=s.zeros(dim)
    for h in range(hmax+1):
        family=occupations(weights,h,True)
        if not family: continue
        c,_=creation_map(weights,family,physical)
        r,_,_=proper_map(family,physical)
        ind=[all_family.index(a)*n+j for a in family for j in range(n)]
        for ii,i in enumerate(ind):
            for jj,j in enumerate(ind):
                gc[i,j]=(c.T*c)[ii,jj]
                gr[i,j]=(r.T*r)[ii,jj]
    check('tagged cumulative family: central identity',
          gc-partial_transpose(gr,len(all_family),n)==s.eye(dim))
    raw,_=creation_map(weights,all_family,physical)
    check('tagged cumulative family: explicitly pinched',gc!=raw.T*raw)
    return {'external_dimension':len(all_family),'internal_dimension':n,'central_rank':dim,
            'creation_rank':gc.rank(),'crossed_rank':gr.rank()}


def invariant_block(n,g):
    weights=[1]+[3]*g
    low=(3,)+(0,)*g
    high=[tuple(int(j==i) for j in range(g+1)) for i in range(1,g+1)]
    family=high+[low]
    # The charge block contains one physical vector for each external vector.
    physical=[tuple(a[i]+(n if i==0 else 0) for i in range(g+1)) for a in family]
    r,_,_=proper_map(family,physical)
    ind=[i*len(physical)+i for i in range(len(family))]
    gr=(r.T*r).extract(ind,ind)
    b=s.sqrt(s.binomial(n+3,3));c=s.Rational(3,2)*(n+3)*(n+4)
    expected=s.ones(g).row_join(s.ones(g,1)*b).col_join(
        (s.ones(1,g)*b).row_join(s.Matrix([[b*b+c]])))
    check(f'charge n{n},g{g}: exact full block',gr==expected)
    z=s.symbols('z')
    equal(f'charge n{n},g{g}: exact spectrum',gr.charpoly(z).as_expr(),
          z**(g-1)*(z*z-(g+b*b+c)*z+g*c))
    check(f'charge n{n},g{g}: positive rank two',gr.rank()==2)
    return {'n':n,'high_mode_multiplicity':g,'b_squared':str(b*b),'c':str(c),
            'nonzero_spectrum_polynomial':str(z*z-(g+b*b+c)*z+g*c)}


fixtures=[shell_fixture([1,3],3,3),shell_fixture([1,3,3,3],3,3),
          shell_fixture([1,3,3,3],4,4),shell_fixture([1,3,3,3],6,3)]
failure=nested_failure();tagged=tagged_fixture()
blocks=[invariant_block(n,g) for n,g in ((0,1),(4,1),(0,3),(4,3),(20,3))]
n=s.symbols('n',positive=True)
g=s.symbols('g',positive=True)
b2=(n+3)*(n+2)*(n+1)/6
c=s.Rational(3,2)*(n+3)*(n+4)
t=g+b2+c
smaller=2*g*c/(t+s.sqrt(t*t-4*g*c))
equal('small positive eigenvalue: exact asymptotic coefficient',s.limit(n*smaller,n,s.oo),9*g)
equal('cancellation trial quotient coefficient',g*c/b2,9*g*(n+4)/((n+1)*(n+2)))
check('tail majorant positive difference',s.factor(18*g/(n+1)-g*c/b2)==9*g*n/((n+1)*(n+2)))

print(json.dumps({'status':'pass','checks':len(check_name),'check_name':check_name,
                  'shell_fixture':fixtures,'nested_failure':failure,'tagged_fixture':tagged,
                  'small_eigenvalue_block':blocks,
                  'small_eigenvalue_asymptotic':'9*g/n; g=3 for full three-dimensional h=3/2 shell',
                  'scope':'Exact free oscillator model in its Fock metric; exact rank entropy does not rule out approximate rank compression.'},indent=2))
