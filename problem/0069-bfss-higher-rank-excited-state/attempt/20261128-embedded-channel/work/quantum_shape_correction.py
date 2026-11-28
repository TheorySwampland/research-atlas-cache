#!/usr/bin/env python3
"""Exact Sylvester certificate for the anisotropic quantum shape correction.

Only rational and algebraic arithmetic is used.  No spectral discretization,
floating-point evaluation, parameter sampling, or time integration occurs.
The physical complex scalar and the quaternionic transpose are distinguished.
"""
from pathlib import Path
import runpy
import sympy as s


def reduce_matrix(a):
    return a.applyfunc(s.expand)


def main():
    data = runpy.run_path(str(Path(__file__).with_name('shape_transport_jet.py')))
    M, Mq, R, Rq = data['M'], data['M1'] / s.sqrt(2), data['R'], data['R1'] / s.sqrt(2)
    Mq, Rq = reduce_matrix(Mq), reduce_matrix(Rq)
    small_j = s.Matrix([[0, 1], [-1, 0]])

    def sharp(a):
        # Quaternionic transpose, complex-linear in the physical scalar i.
        left = s.kronecker_product(s.eye(a.cols // 2), small_j)
        right = s.kronecker_product(s.eye(a.rows // 2), small_j)
        return reduce_matrix(-left * a.T * right)

    assert sharp(M) == -M and sharp(Mq) == -Mq
    assert sharp(R) * R == s.eye(2)
    K = reduce_matrix(Rq * sharp(R) - R * sharp(Rq))

    def ad(a):
        return reduce_matrix(M*a-a*M)

    def operator(a):
        return -ad(ad(a))

    def pairing(a,b):
        return s.expand(-s.trace(a*b) / 2)

    # Exact scalar Lanczos recurrence on the cyclic subspace of -ad_M^2.
    basis, norm, diagonal, subdiagonal = [], [], [], []
    previous, current = s.zeros(14), Mq
    old_norm = None
    for order in range(50):
        value = pairing(current,current)
        if value == 0:
            assert current == s.zeros(14)
            break
        assert value.is_Rational and value > 0
        basis.append(current)
        norm.append(value)
        op = operator(current)
        aa = s.cancel(pairing(current,op)/value)
        bb = s.S.Zero if old_norm is None else s.cancel(value/old_norm)
        diagonal.append(aa)
        subdiagonal.append(bb)
        following = reduce_matrix(op-aa*current-bb*previous)
        previous, current, old_norm = current, following, value
    else:
        raise AssertionError('cyclic recurrence did not terminate')
    dim=len(basis)
    tri=s.zeros(dim)
    for k in range(dim):
        tri[k,k]=diagonal[k]
        if k+1<dim:
            tri[k+1,k]=1
            tri[k,k+1]=subdiagonal[k+1]
    nu2=s.Rational(21,2)
    inverse_column=(nu2*s.eye(dim)-tri).inv()*s.eye(dim)[:,0]
    X=s.zeros(14)
    for coefficient,element in zip(inverse_column,basis):
        X+=coefficient*element
    X=reduce_matrix(X)
    assert reduce_matrix(nu2*X+ad(ad(X))-Mq)==s.zeros(14)
    nu=s.sqrt(42)/2
    J=reduce_matrix(ad(X)+s.I*nu*X)
    assert reduce_matrix(nu*J+s.I*ad(J)-s.I*Mq)==s.zeros(14)
    corrected=reduce_matrix(J+K)
    assert sharp(corrected)==-corrected
    D=reduce_matrix((s.eye(14)-R*sharp(R))*corrected*R)
    gram=reduce_matrix(sharp(D)*D)
    cyc=data['Cyc']
    Pcyc=reduce_matrix(cyc*(sharp(cyc)*cyc).inv()*sharp(cyc))
    D_external=reduce_matrix((s.eye(14)-Pcyc)*D)
    external_gram=reduce_matrix(sharp(D_external)*D_external)
    assert gram == -s.Rational(97257653,3273010832)*s.eye(2)
    assert external_gram == -s.Rational(675,7664)*s.eye(2)
    print('cyclic dimension',dim,flush=True)
    print('minimal polynomial',s.factor(tri.charpoly().as_expr()),flush=True)
    print('corrected off-residual bilinear Gram',gram,flush=True)
    print('corrected external bilinear Gram',external_gram,flush=True)
    # Export only exact expressions for independent finite-algebra audit.
    return {'M':M,'Mq':Mq,'R':R,'Rq':Rq,'K':K,'X':X,'J':J,'D':D,
            'gram':gram,'D_external':D_external,'external_gram':external_gram,
            'sharp':sharp,'nu':nu,'basis':basis,'tri':tri}


if __name__=='__main__':
    main()
