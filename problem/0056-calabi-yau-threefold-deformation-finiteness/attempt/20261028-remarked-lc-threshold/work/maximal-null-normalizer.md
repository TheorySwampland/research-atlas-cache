# The maximal actual Chern-null contraction and finite congruence tests

Date: 2026-10-31. Status: proved stabilizer criterion and finite tests for positive regular powers / virtual regularity of supplied actual groups.

Let (Y) be a smooth strict projective CY3, (Lambda=N^1(Y)_mathbb Z/mathrm{tors}), (C=overline{mathrm{Mov}}(Y)), and (c_0=c_2(Y)). Define
[
V_0=operatorname{span}_mathbb R{DinLambda: D	ext{ semiample and }c_0D=0}.
]
Choose finitely many basepoint-free Chern-null integral (D_i) spanning (V_0), take the product of their morphisms and Stein-factor:
[
f_{max}:Y	o B.
]
With (L=sum D_i=f_{max}^*A), (A) ample on (B), every actual (c_2)-contraction factors through (f_{max}), and
[
V_0=f_{max}^*N^1(B)_mathbb R,qquad
Ccap V_0=f_{max}^*operatorname{Nef}(B).
]
Only the span of **actual semiample** null classes is used; irrational or noneffective null directions are not included.

For an actual birational selfmap (g), (G=g^*), the following are equivalent:
[
c_0(GL)=0,qquad GV_0=V_0,qquad G(Ccap V_0)=Ccap V_0,
]
and
[
f_{max}circ g=ar gcirc f_{max}
]
for a regular base automorphism (ar g). The proof uses the semiample classes (nLpm D), movable Chern nonnegativity, null-nefness, effective-nef abundance and equality of complete section rings. Consequently
[
Gamma_0={ginoperatorname{Bir}(Y):c_0(g^*L)=0}
]
is a subgroup: exactly the stabilizer of the maximal actual null contraction.

If (dim V_0=ho(Y)-1), then (V_0=ker c_0). Preservation of this primitive integral hyperplane forces preservation of (c_0), and strict ample Chern comparison gives
[
Gamma_0=operatorname{Aut}(Y).
]

Put
[
t=operatorname{ord}(Gmod3)le|operatorname{GL}_ho(mathbb F_3)|.
]
Because the zero-return set for (Gamma_0) is a subgroup of (mathbb Z), 3-adic interpolation of (G^tequiv Ipmod3) gives
[
exists p>0: g^pinGamma_0
iff c_0(G^tL)=0.
]
The least positive return divides (t).

There is an analogous test without any null fibration. For every integral ample (H),
[
c_0(GH)ge c_0H,
]
with equality iff (g) is regular. Hence
[
oxed{exists p>0: g^pinoperatorname{Aut}(Y)
iff c_0(G^tH)=c_0H.}
]
If it holds, (g^t) is regular and the least regular-return exponent divides (t). If no positive regular power exists, bounded self-marking cost occurs only finitely often; by the inherited finite marked-sector count, the ample self-cost tends to infinity as (|n|	oinfty). This remains a repeated-marking phenomenon on the same ordinary model.

For a supplied finitely generated actual subgroup (Gammaleoperatorname{Bir}(Y)), enumerate its finite mod-3 image (Q) and compute actual Schreier words generating the congruence kernel (Gamma(3)). Then
[
[Gamma:Gammacapoperatorname{Aut}(Y)]<infty
]
iff every Schreier generator (h) satisfies
[
c_0(h^*H)=c_0H.
]
When true, the index is at most (|Q|le|operatorname{GL}_ho(mathbb F_3)|). In the maximal-null setting replace regularity by membership in (Gamma_0) and test (c_0(h^*L)=0).

For a K3 fibration, if actual lifts generating the **full relative numerical image** are supplied, the kernel of the relative numerical action is regular by Kawamata's relative ample criterion. Therefore the finite Schreier test decides the virtually regular hypothesis used in the earlier K3 collar. This does not construct the full generators from arbitrary equations, nor does passing the test cover every smooth model of the seed.
