# Fixed branch contacts do not bound a fixed polarization degree

Date: 2026-10-31. Status: explicit projective Kummer test showing the limitation of branch localization; all targets are isomorphic after re-marking.

Let (E=mathbb C/(mathbb Z+mathbb Zomega)), (omega^3=1
eomega), (A=E^3), and let (mu_3) act diagonally by (omega). Its fixed set is (P=ker(1-omega)^3), of cardinality 27. Blow up (P),
[
b:M=operatorname{Bl}_P(A)	o A,
]
and divide by the lifted scalar action:
[
q:M	o X=M/mu_3.
]
In a blowup chart the action is ((t,u,v)mapsto(omega t,u,v)), so the quotient coordinates are ((t^3,u,v)). Thus (X) is smooth, each exceptional plane (F_p) maps to a branch plane (B_psimeqmathbb P^2) with (q^*B_p=3F_p), and the invariant volume form descends. Taking invariants in (H^1,H^2) gives (h^1(mathcal O_X)=h^2(mathcal O_X)=0). Hence (X) is a smooth strict projective CY3, the standard scalar Kummer (X_3).

The coordinate maps descend to actual abelian surface pencils (f_i:X	omathbb P^1). For any two coordinate pencils, the common vertical primes are exactly the 27 branch planes.

Let (K=ker(1-omega)subset E), put (L_i=operatorname{pr}_i^*mathcal O_E(K)), (L=L_1otimes L_2otimes L_3), and let (s_i) cut out (K) in the (i)-th factor. The ideal of (P) is locally ((s_1,s_2,s_3)). The three blocks
[
s_i,H^0(L_j)H^0(L_k),qquad{i,j,k}={1,2,3},
]
generate (mathcal I_Potimes L). Therefore
[
N=b^*L-sum_{pin P}F_p
]
is globally generated. It has degree zero exactly on the 27 strict transforms of coordinate elliptic curves with the other two coordinates in (K), and (N|_{F_p}simeqmathcal O_{mathbb P^2}(1)). Also (N^3=135>0). A suitable invariant multiple descends to a globally generated big line bundle on (X), whose Stein factorization is a projective small contraction of the 27 disjoint quotient curves.

Each covering elliptic curve meets three fixed points. Blowing them up changes its trivial rank-two normal bundle to (mathcal O_E(-p_1-p_2-p_3)^{oplus2}). The degree-three quotient to (mathbb P^1), with normal coordinates unchanged, gives quotient normal bundle
[
mathcal O_{mathbb P^1}(-1)^{oplus2}.
]
Hence the simultaneous small contraction has a smooth projective Atiyah flop. Projectivity may be checked after blowing up the 27 curves: for an ample (H_0) and (d_i=H_0C_i), the divisor
[
R=-r^*H_0-sum_i d_iG_i
]
is relatively nef and (R-K_{widehat X}) relatively ample, so relative basepoint-free contracts the opposite rulings.

Now use the actual shears
[
g_n=egin{pmatrix}1&n&0\0&1&0\0&0&1end{pmatrix}inmathrm{GL}_3(mathbb Z[omega]).
]
They commute with the scalar action, preserve (P), and descend to regular automorphisms of (X). Let (C_n=g_n(C_0)). For (n=3k), (g_{3k}) fixes every point of (P), hence every branch plane individually. The curve (C_{3k}) meets the same three labelled branch planes transversely once each; its covering curve always has genus one and degree three. Thus the entire labelled contact vector and ramification data are constant.

For any fixed ample integral (H) on (X), write
[
q^*H=b^*D-sum_{pin P}m_pF_p.
]
On the elliptic slope (E_n={(nt,t,0)}), (DE_n) is a quadratic polynomial in (n) with strictly positive leading coefficient. For (n=3k) the exceptional subtraction is constant. Hence
[
HC_{3k}=ak^2+bk+c,qquad a>0.
]
So fixed branch support, inertia, covering genus and even complete labelled contacts do **not** bound arbitrary-marking wall degree.

Conjugating the projective contraction and flop by (g_{3k}) gives flop targets all isomorphic to the same (X^+). The inverse shear re-marks every target to one fixed marking. Thus the growing degrees are repeated markings of one ordinary target, not a sequence of distinct smooth models. This is exactly why branch incidence cannot replace the allowed optimization over markings.
