# Chirality-resolved fixed-type weight support

This note corrects the factorization convention in the earlier support estimate. Under Spin(7), the two chiral factors have the same restriction, but under Spin(8) they are different representations and must not be merged when computing exact multiplicities.

## Actual factors

Let (G_0=mathrm{Spin}(8)) fix the collinear axis. The one-oriented-root one-quantum factor is
[
U_pm=V_8oplus S_pm,
]
not (V_8oplus S_+oplus S_-). The physical Cartan Clifford fiber contributes two (U_+) and two (U_-) factors. With the orientation convention in the principal collinear oscillator frame:

- long pair: one positive and one negative oriented root, hence (3 U_+) and (3 U_-);
- one triangle circulation: roots (12,23,31) have signs (-,-,+), hence (3 U_+) and (4 U_-); the opposite circulation has (4 U_+) and (3 U_-);
- double-short pair: two roots of each orientation, hence (4 U_+) and (4 U_-).

The complete fibers are therefore
[
egin{aligned}
mathcal F_P&=U_+^{widehatotimes3}widehatotimes U_-^{widehatotimes3},\
mathcal F_{T_+}&=U_+^{widehatotimes3}widehatotimes U_-^{widehatotimes4},\
mathcal F_{T_-}&=U_+^{widehatotimes4}widehatotimes U_-^{widehatotimes3},\
mathcal F_D&=U_+^{widehatotimes4}widehatotimes U_-^{widehatotimes4}.
end{aligned}
	ag{1}
]
The graded tensor convention and physical parity projection remain in force. Restricting either (U_pm) to the Spin(7) stabilizer gives the same (1oplus7oplus8), which explains why the earlier Spin(7) dimension bookkeeping was unaffected. The Spin(8) character, however, is chirality-sensitive.

## Support functions

Use dominant orthogonal coordinates (v=(1,b,c,d)), (1ge bge cge dge0). The vector representation has support 1. The two half-spinor supports are
[
h_{S_+}(v)=rac{1+b+c+d}{2},qquad
h_{S_-}(v)=rac{1+b+c-d}{2}.
]
Thus
[
h_pm(v)=maxleft{1,h_{S_pm}(v)ight}.
	ag{2}
]
For a parent Spin(8) branch (mu_r=(9,9,r,0)), occurrence in (mathcal Fotimesmathcal H_l) requires
[
lge9+9b+rc-n_+h_+(v)-n_-h_-(v),
	ag{3}
]
where (mathcal H_l=V_{(l,0,0,0)}).

Optimizing (3) gives the following necessary bounds (integer ceilings understood):
[
egin{array}{c|c}
P (3,3)&lge12+max(0,r-3),\
T_+ (3,4)&lge11+max(0,r-3),\
T_- (4,3)&lgeleftlceil11+max(0,r-	frac72)ightceil,\
D (4,4)&lge10+max(0,r-4).
end{array}
	ag{4}
]
For example, (h_++h_-ge1+b+c), while
(3h_++4h_-ge[7(1+b+c)-d]/2) and (4h_++3h_-ge7(1+b+c)/2). Using (dle c), then optimizing over (0le cle ble1), yields (4). The two triangle circulations must both be retained; the weaker of their bounds is the previous chirality-blind bound.

At the highest parent branch (r=9), both triangle orientations give (lge17), while (P,T,D) give respectively
[
l_Pge18,qquad l_Tge17,qquad l_Dge15.
	ag{5}
]
The corresponding radial coefficients (((l+3)^2-	frac14)/2) are at least
[
1763/8,qquad1599/8,qquad1295/8.
]

## Consequence and limitation

The earlier support inequality remains valid: it used the larger reducible representation (V_8oplus S_+oplus S_-) as a common overestimate. Its numerical lower bounds are therefore not invalidated. What is invalid is using that merged (24)-dimensional factor to compute exact Spin(8) tensor-product multiplicities. Those must use (1), then impose the physical fermion-parity and Weyl projections.

The next exact representation task is now well specified: compute the Spin(8) multiplicities in
[
V_{(9,9,r,0)}subset
mathcal F_jotimes V_{(l,0,0,0)}
]
with the four chirality-resolved fibers (1), and only afterwards compress the actual Yukawa and bend maps. The support bounds alone do not establish occurrence, a dark vector, radiation injectivity, or any spectral conclusion.
