"""Exact finite bosonic crossing, energy shift, and metric audit."""
import itertools
import json
import sympy as s

checks = 0


def check(condition):
    global checks
    assert condition
    checks += 1


def occupation(m, k):
    return [a for a in itertools.product(range(k+1), repeat=m) if sum(a) == k]


def partial_transpose(matrix, m, n):
    return s.Matrix(m*n, m*n, lambda i,j: matrix[(j//n)*n+i%n, (i//n)*n+j%n])


def maps(basis, higher, lower, selected, weights):
    hi, lo = {v:i for i,v in enumerate(higher)}, {v:i for i,v in enumerate(lower)}
    n = len(basis)
    bp, bm = s.zeros(len(higher), len(selected)*n), s.zeros(len(lower), len(selected)*n)
    for a, (mode,w) in enumerate(zip(selected, weights)):
        for j, state in enumerate(basis):
            target = list(state)
            target[mode] += 1
            bp[hi[tuple(target)], a*n+j] = w*s.sqrt(state[mode]+1)
            if state[mode]:
                target[mode] -= 2
                bm[lo[tuple(target)], a*n+j] = w*s.sqrt(state[mode])
    return bp,bm


def fixed_sector(m, k, weights):
    basis, higher, lower = occupation(m,k), occupation(m,k+1), occupation(m,k-1)
    n, d = len(basis), m*len(basis)
    bp,bm = maps(basis,higher,lower,list(range(m)),weights)
    gp,gm = bp.T*bp,bm.T*bm
    pt = partial_transpose(gm,m,n)
    central = s.kronecker_product(s.diag(*[w*w for w in weights]),s.eye(n))
    check(gp-pt == central)
    check(bp.rank() == len(higher))
    check(bm.rank() == len(lower))
    item = {"m":m,"k":k,"weights":list(map(str,weights)),"central_rank":d,
            "creation_rank":len(higher),"annihilation_rank":len(lower),"identity_exact":True}
    if all(w == 1 for w in weights):
        check(bp*bp.T == (k+1)*s.eye(len(higher)))
        check(bm*bm.T == (m+k-1)*s.eye(len(lower)))
        check(gp*gp == (k+1)*gp)
        check(pt*pt+(1-k)*pt-k*s.eye(d) == s.zeros(d))
        check(s.trace(pt) == k*len(higher)-(d-len(higher)))
        check(s.trace(gm*gm) == (m+k-1)**2*len(lower))
        check((m+k-1)**2*len(lower) == k*k*len(higher)+d-len(higher))
        item.update({"partial_transpose_eigenvalue":{str(k):len(higher),"-1":d-len(higher)},
                     "negative_squared_frobenius":d-len(higher),
                     "annihilation_squared_frobenius":(m+k-1)**2*len(lower)})
    return item


def energy_basis(energies, cutoff):
    if cutoff < 0:
        return []
    return [a for a in itertools.product(*[range(cutoff//h+1) for h in energies])
            if sum(n*h for n,h in zip(a,energies)) <= cutoff]


def shifted_energy():
    # Energy units are 1/2: one ell=0 spectator and the three ell=1 modes.
    energies, selected, h, cutoff = [1,3,3,3], [1,2,3], 3, 6
    m = len(selected)
    basis = energy_basis(energies,cutoff)
    higher,lower = energy_basis(energies,cutoff+h),energy_basis(energies,cutoff-h)
    bp,bm = maps(basis,higher,lower,selected,[s.S.One]*m)
    gp,gm = bp.T*bp,bm.T*bm
    check(gp-partial_transpose(gm,m,len(basis)) == s.eye(m*len(basis)))
    nhp = [sum(a[i] for i in selected) for a in higher]
    nhm = [sum(a[i] for i in selected) for a in lower]
    check(bp*bp.T == s.diag(*nhp))
    check(bm*bm.T == s.diag(*[x+m for x in nhm]))
    check(max(nhp) == cutoff//h+1)
    check(max(x+m for x in nhm) == m+cutoff//h-1)
    plus_rank = sum(x>0 for x in nhp)
    check(bp.rank() == plus_rank)
    check(bm.rank() == len(lower))
    check((len(basis),len(higher),len(lower),plus_rank)==(25,65,7,55))
    return {"energy_unit":"1/2","shell_energy": "3/2","external_energy_cutoff":3,
            "shell_dimension":m,"external_fock_dimension":len(basis),
            "central_rank":m*len(basis),"plus_energy_cutoff":"9/2","minus_energy_cutoff":"3/2",
            "creation_rank":plus_rank,"annihilation_rank":len(lower),
            "creation_squared_norm":max(nhp),"annihilation_squared_norm":max(x+m for x in nhm),
            "identity_exact":True}


def compressed_boundary():
    k = 2
    a = s.zeros(k+1)
    for i in range(1,k+1):
        a[i-1,i] = s.sqrt(i)
    comm = a*a.T-a.T*a
    correction = s.zeros(k+1)
    correction[k,k] = k+1
    check(comm == s.eye(k+1)-correction)
    check(comm != s.eye(k+1))
    return {"occupation_cutoff":k,"compressed_commutator_diagonal":[str(comm[i,i]) for i in range(k+1)]}


fixed = [fixed_sector(2,1,[s.S.One]*2),fixed_sector(3,2,[s.S.One]*3),
         fixed_sector(4,2,[s.S.One]*4),
         fixed_sector(3,2,[s.S.One,s.Rational(1,2),s.Rational(1,3)])]
shifted = shifted_energy()
boundary = compressed_boundary()
print(json.dumps({"status":"pass","checks":checks,"fixed_sector":fixed,"shifted_energy":shifted,
                  "compressed_boundary":boundary,
                  "scope":"exact finite free oscillator algebra; no interacting CFT assumption"},indent=2))
